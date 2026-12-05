"""Counts each candidate's mistakes in one or more segments, with Claude as
the judge, the way we did for the Cohere Transcribe 2 test.

Each segment is a JSON file with two reference transcripts and any number of
candidates, keyed by model name:

    {
      "references": ["text from reference model 1", "text from reference model 2"],
      "candidates": {"cohere_transcribe_2": "...", "whisper_large_v3": "..."}
    }

    pip install anthropic
    export ANTHROPIC_API_KEY=...
    python3 judge.py segments/*.json > judgments.csv

Every segment gets its own request, so no judge sees more than one segment.
Candidates are shown as A, B, C... in an order seeded by the file name, so the
judge never sees model names and a rerun gets the same letters.
"""
import csv
import json
import random
import re
import sys
from pathlib import Path

import anthropic

MODEL = "claude-opus-5-5"
PROMPT = (Path(__file__).parent / "prompts/reference_judge.md").read_text()


def build_prompt(segment, seed):
    names = sorted(segment["candidates"])
    random.Random(seed).shuffle(names)
    letters = {chr(ord("A") + i): name for i, name in enumerate(names)}
    candidates = "\n\n".join(f"### {letter}\n\n{segment['candidates'][name]}" for letter, name in letters.items())
    reference_1, reference_2 = segment["references"]
    prompt = (PROMPT.replace("{{reference_1}}", reference_1)
                    .replace("{{reference_2}}", reference_2)
                    .replace("{{candidates}}", candidates))
    return prompt, letters


# The answer ends with "A: 3" lines, or "UNCLEAR" when the references disagree
# on most of the text. Returns {model name: errors}, or None for UNCLEAR.
def parse_counts(answer, letters):
    tail = "\n".join(answer.strip().splitlines()[-10:])
    if re.search(r"^\W*UNCLEAR\W*$", tail, re.M):
        return None
    counts = {}
    for letter, name in letters.items():
        match = re.search(rf"^\W*{letter}\W*:\s*(\d+)", tail, re.M)
        if not match:
            raise ValueError(f"No count for candidate {letter} in the answer")
        counts[name] = int(match.group(1))
    return counts


def judge(client, path):
    segment = json.loads(path.read_text())
    prompt, letters = build_prompt(segment, seed=path.stem)
    response = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        output_config={"effort": "high"},
        messages=[{"role": "user", "content": prompt}],
    )
    if response.stop_reason == "refusal":
        raise RuntimeError("The judge declined this segment")
    answer = "".join(block.text for block in response.content if block.type == "text")
    words = len(segment["references"][0].split())
    return words, parse_counts(answer, letters)


def main(paths):
    client = anthropic.Anthropic()
    out = csv.writer(sys.stdout)
    header_written = False
    for path in map(Path, paths):
        try:
            words, counts = judge(client, path)
        except (anthropic.APIError, RuntimeError, ValueError) as error:
            print(f"{path.name}: {error}", file=sys.stderr)
            continue
        if not header_written:
            names = sorted(json.loads(path.read_text())["candidates"])
            out.writerow(["segment", "words", "unclear", *names])
            header_written = True
        out.writerow([path.stem, words, counts is None, *(counts[n] if counts else "" for n in names)])


if __name__ == "__main__":
    main(sys.argv[1:])
