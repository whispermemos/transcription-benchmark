# Transcription benchmark

How [Whisper Memos](https://whispermemos.com) compares speech-to-text models on real voice memos,
and the results of our December 2026 test of Cohere Transcribe 2.

## Results

Mistakes per 100 words. Lower is better.

| Language   | Segments | Cohere Transcribe 2 | Cohere Transcribe 1 | Nemotron | Whisper |
|------------|---------:|--------------------:|--------------------:|---------:|--------:|
| English    |       97 |             **0.7** |                 1.6 |      2.0 |     2.3 |
| French     |       99 |             **0.6** |                 1.6 |      1.9 |     2.1 |
| German     |       97 |             **0.7** |                 2.3 |      2.1 |     3.3 |
| Spanish    |       97 |             **0.8** |                 2.5 |      2.8 |     3.9 |
| Italian    |       99 |             **0.5** |                 1.6 |      1.1 |     2.2 |
| Dutch      |       96 |             **0.5** |                 2.0 |      2.1 |     2.2 |
| Portuguese |       30 |             **1.1** |                 3.5 |      3.5 |     3.5 |
| Polish     |       40 |             **1.4** |                 4.4 |      4.5 |     3.7 |
| Japanese   |      100 |             **1.7** |                 4.5 |      4.4 |     4.8 |
| Chinese    |       36 |             **4.2** |                14.0 |     13.9 |     9.8 |
| **All**    |  **791** |             **0.9** |                 2.8 |      2.8 |     3.2 |

The numbers come from [`results/segments.csv`](results/segments.csv). Run `python3 score.py` to add
them up yourself.

## How we tested

**Audio.** Short pieces of memos recorded in Whisper Memos, about a minute each, up to 100 per
language.

**Models.** Every piece went to six models, each told the language that was actually spoken:

| Model | Kind | Settings |
|---|---|---|
| Microsoft MAI Transcribe 2 | closed, reference | verbatim |
| ElevenLabs Scribe v3 | closed, reference | verbatim |
| Cohere Transcribe 2 (`transcribe-2.0`) | open | `transcript_mode=clean` |
| Cohere Transcribe 1 (`cohere-transcribe-03-2026`) | open | |
| NVIDIA Nemotron Transcribe 3.5 | open | [instruction](prompts/nemotron_instruction.md) |
| OpenAI Whisper Large v3 | open | |

**Why not word error rate?** Classic word error rate needs a perfect transcript written by a
person. We don't have those for private memos, and we don't read them. So the two strongest
closed models are the reference instead, and an AI judge compares the others against both.

**The judge.** Claude Opus 5.5 by Anthropic, with the prompt in
[`prompts/reference_judge.md`](prompts/reference_judge.md). In short:

- Where both references agree, that's what was said.
- Where they disagree, either reading is fine.
- The references can be wrong too. A candidate with the right word isn't punished.
- It counts wrong, missing and made-up words. Long made-up stretches count 1 per 10 words.
- It ignores punctuation, capitals, numbers vs words, spelling variants, fillers, and the
  spelling of names.
- If the references disagree on most of the text, the piece is "unclear" and isn't scored
  (5 of 796).

**Blind.** The judge sees candidates as A, B, C and D, in a different random order for every
piece. It never sees model names.

**One judge per piece.** Each piece is a separate request with fresh context. A judge reading
many pieces in a row gets sloppy.

**Loops.** Speech models sometimes repeat a phrase many times. Before judging, any text repeated
7 or more times in a row is cut down to one copy, the same cleanup Whisper Memos does before
showing a transcript. So a loop the user never sees doesn't count.

**Mistakes per 100 words.** All mistakes added up, divided by all words, times 100. Words are
counted in the transcript the user got. Japanese and Chinese have no spaces, so 2.5 characters
count as one word.

## What isn't here

- **The audio and the transcripts.** They are people's private recordings, so you can't rerun our
  exact test. `results/segments.csv` has only the language, word count and error counts, with
  made-up segment numbers.
- **A score for MAI and ElevenLabs.** They were the answer key, so they can't be scored against it.
- **Greek, Arabic, Vietnamese and Korean.** Cohere supports them, but we didn't have enough memos.

## Run the judge on your own audio

Transcribe your audio with two strong models and the models you want to test. Put each piece in a
JSON file like [`examples/segment.json`](examples/segment.json), then:

```bash
pip install anthropic
export ANTHROPIC_API_KEY=...
python3 judge.py examples/*.json > judgments.csv
```

`judge.py` sends one request per file, with candidates shuffled and labeled A, B, C, and writes
each candidate's mistake count. It counts words in the first reference.

## Files

| File | What it is |
|---|---|
| `prompts/reference_judge.md` | The judge prompt, word for word |
| `prompts/nemotron_instruction.md` | The instruction Nemotron got, word for word |
| `judge.py` | Runs the judge on your own segments |
| `score.py` | Adds up `results/segments.csv` into `results/by_language.csv` |
| `results/segments.csv` | One row per segment: language, words, errors per model |
| `results/by_language.csv` | Mistakes per 100 words for each language and model |
