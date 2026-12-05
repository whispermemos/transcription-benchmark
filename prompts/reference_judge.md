## Task

Below are transcriptions of the same short voice recording. Two of them are references, made by the strongest speech-to-text models we have. The others are candidates, labeled A, B, C and so on, in random order.

Find the errors in each candidate: wrong words, missing words or phrases, and made-up words.

- Where both references agree, take that as what was said.
- Where the references disagree, either reading is fine. Count an error only if the candidate matches neither reference and its reading doesn't make sense.
- Where only one reference covers a stretch (often the start or end, which the other cut off), take that one as what was said. Text no reference has is made up, unless most candidates have it too: then the references likely dropped real speech, so don't count it.
- The references can be wrong too. Don't count it when a candidate has the right reading and the references don't: when their reading makes no sense and the candidate's does, or when the candidate has the real term the references misheard (`Sassy` in the references, `SaaS` in the candidate, in a talk about software).
- If the references disagree on most of the text (unclear or noisy audio), don't score the candidates. Answer only `UNCLEAR`.

## Counting

- A wrong, missing or made-up word or short phrase is 1 error.
- A longer wrong, missing or made-up stretch is 1 error per 10 words in it, rounded up. A made-up tail of 45 words is 5 errors, not 1.
- Count a word swap only if it changes what was said. `I'm using` vs `we're using` counts. `traveling for the holidays` vs `traveling during the holidays` doesn't.
- The same mistake made twice is 2 errors.

## Differences to ignore

Don't count these as errors:

| Difference | Examples |
|---|---|
| Formatting: punctuation, capitals, line breaks | • `Okay, so` vs `okay so` |
| Numbers | • `3` vs `three`<br>• `50%` vs `fifty percent` |
| Spelling variants | • `don't` vs `do not`<br>• `color` vs `colour`<br>• `email` vs `e-mail` |
| Casual speech and grammar | • `gonna` vs `going to`<br>• `wanna` vs `want to`<br>• `kinda` vs `kind of`<br>• `'cause` vs `because`<br>• `yeah` vs `yes`<br>• `there's two` vs `there are two` |
| Speech noise: fillers, stutters, false starts | • `um`, `uh`<br>• `I I think`<br>• `we sh- we should` |
| Repeats: a word or phrase said twice, kept by one version and dropped by another | • `we should, we should call him` vs `we should call him` |
| Spellings of names: people, companies, products, places. Count a name only when the candidate turns it into a common word that changes the meaning. | • `Kowalski` vs `Kovalsky`<br>• `Qualys` vs `Quadus`<br>• `Q-Genda` vs `Q Agenda`<br>• but `Qualys` vs `quality` counts |
| Segment edges: a first or last word cut off where the segment splits | • `...ething I wanted` vs `I wanted` |
| Short replies from another person, up to 3 words. A longer one dropped is missing speech and counts. | • `Okay.`, `Yeah, sure.`, `Oh.`, `Mm-hmm.` kept by one version and dropped by another |
| Articles | • `a throne` vs `the throne` |

## Answer

For each candidate, list its errors, each as: what the references say → what the candidate wrote. Then give the count.

End with one line per candidate: `A: <errors>`. If you answered `UNCLEAR`, end with that instead.

## References

### Reference 1

{{reference_1}}

### Reference 2

{{reference_2}}

## Candidates

{{candidates}}
* 