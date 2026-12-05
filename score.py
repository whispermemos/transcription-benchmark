"""Adds up results/segments.csv into mistakes per 100 words for each language
and model, and writes results/by_language.csv.

    python3 score.py
"""
import csv
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
MODELS = ["cohere_transcribe_2", "cohere_transcribe_1", "nemotron_transcribe_3_5", "whisper_large_v3"]
LANGUAGES = {"en": "English", "fr": "French", "de": "German", "es": "Spanish", "it": "Italian",
             "nl": "Dutch", "pt": "Portuguese", "pl": "Polish", "ja": "Japanese", "zh": "Chinese"}


def main():
    rows = list(csv.DictReader(open(HERE / "results/segments.csv")))
    scored = [row for row in rows if row["unclear"] == "false"]

    words = defaultdict(int)
    errors = defaultdict(lambda: defaultdict(int))
    segments = defaultdict(int)
    for row in scored:
        for group in (row["language"], "all"):
            segments[group] += 1
            words[group] += int(row["words"])
            for model in MODELS:
                errors[group][model] += int(row[model])

    with open(HERE / "results/by_language.csv", "w", newline="") as file:
        out = csv.writer(file)
        out.writerow(["language", "segments", "words", *MODELS])
        print(f"{'language':<11}{'segments':>9}" + "".join(f"{m:>26}" for m in MODELS))
        for group in [*LANGUAGES, "all"]:
            rates = [round(100 * errors[group][m] / words[group], 2) for m in MODELS]
            out.writerow([group, segments[group], words[group], *rates])
            name = LANGUAGES.get(group, "All")
            print(f"{name:<11}{segments[group]:>9}" + "".join(f"{r:>26}" for r in rates))

    print(f"\n{len(scored)} segments scored, {len(rows) - len(scored)} too unclear to score")


if __name__ == "__main__":
    main()
