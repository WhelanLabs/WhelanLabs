# Keep competing ideas as separate points, not an average

- **Main point:** An AI model (Qwen3-8B), given no extra training, could use several possibilities kept as separate points in its memory, and answered 99% and 100% of puzzles right. With the same possibilities averaged into one point it got 21% and 15%.
- **Status:** Independently checked
- **Date:** 2026-12-19
- **Who did what:** The idea of separate points is mine (John Whelan). Claude (Anthropic's AI model) designed the test, wrote the code, ran it and drafted this page. A separate AI reader that took no part recomputed the figures and found errors in the wording, which were corrected. I reviewed the page.

## The question

When a model has several next steps in mind, there are two ways to hold on to them without choosing. You can average them into one vector, or you can keep each as a point of its own. As I put it when we planned this: "you keep the multiple points all running together until the end." Which one can a model use?

## The test

The puzzles are small maps of depots. From a starting depot there are two ways to go, then two more, for two or three moves. The model has to say which of eight depots could have been reached. A blind guess is right 1 time in 8 (0.125). There were 120 new puzzles for each length, and nothing was trained.

A script put different things in the model's memory, and the model had to answer at once.

| What the model was given | Right, 2 moves | Right, 3 moves |
|---|---|---|
| Nothing | 0.08 | 0.11 |
| One true path | 0.38 | 0.19 |
| All the true places averaged into one point | 0.21 | 0.15 |
| The true places written out as a list | 0.93 | 0.91 |
| The full working written out | 0.98 | 0.85 |
| **The true places as separate points** | **0.99** | **1.00** |
| Separate points from a different puzzle | 0.14 | 0.15 |
| **Points the model found itself, asked "what else?"** | **0.95** | **0.83** |
| Points the model found itself, not asked | 0.33 | 0.21 |

## What it shows

- **Separate points survive; an average mostly doesn't.** This held at both lengths.
- **The model can fill in the points itself, but only when asked "what else?"** Left alone, it put nearly all its odds on the first route listed.

## What it does not show

- **The best scores test recognition.** In the rows where the script supplied the places, the right depot was already among the last points. The model only had to see which of the eight options was there.
- **The points are still words.** Each is the model's own vector for one whole word, several of them side by side. This is not yet thinking in something other than words.
- **A script ran the search.** It decided to follow two branches and when to stop. It also kept each line from reading the others: when every point could see every other, the points the model found itself scored only 0.42 and 0.30. The model looked up the places, in the rows where it found its own points, and gave the answer.
- **The lines of thought hardly met.** They ran beside each other, mostly without influencing each other.
- **It is one model and one kind of puzzle,** and there was no comparison with the model thinking aloud in its own words.

## Related work

- Sperber and others, 2019 (arXiv 1906.01617), the closest: a translation model, trained for it, reads several possible words at the same place, weighted by how they connect to the words before them.
- Parallel Context Windows (arXiv 2212.10947): an untrained model reads several texts that share the same places in its memory.
- ParaThinker (arXiv 2509.04475): a model trained to think along parallel paths.
- Superposed Decoding (arXiv 2405.18400): several drafts blended into one input.

This was not a full search, so I don't claim the result is new.

## The code

The code and the puzzles are not public yet.
