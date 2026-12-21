# One word, many meanings: link them, don't merge them

- **Main point:** An AI that gives "bank" one place in its map of meanings gets a bad compromise. The meanings should keep their own places and only be linked.
- **Status:** Idea
- **Date:** 2026-12-20
- **Who did what:** An AI collaboration with me, John Whelan. The problem, and merging as a first answer to it, are from my essay of June 2026 on [Medium](https://medium.com/@johnwhelan_1060/topology-of-solution-spaces-and-the-geometry-of-ai-embeddings-6bff9e55bc93). Claude (Anthropic's AI model) found that merging fails, suggested linking the meanings instead, which follows my idea of [separate points](separate-points.md), did the small calculation and drafted this page. I reviewed it.

## The problem

An AI model keeps meanings as places on a map with very many dimensions. Things that belong together sit close together. "Bank" should be near "river", and it should be near "loan". But "river" and "loan" should not be near each other. If "bank" gets only one place, no place is right. It ends up somewhere in between.

## Why merging doesn't work

The tidy answer, and the one in my June essay, is to treat a word's several places as one and train the model to pull them together. But if both banks are one place, then "river" and "loan" are both next to it, so they are close to each other, which is what we were trying to avoid.

A small calculation shows it. Four points, "river", "loan" and the two banks, each move to where they fit best. Each bank wants to be next to its own neighbor, and "river" and "loan" want to be at least 2 apart. Then the merging rule, which pulls the two banks together, is switched on, more and more strongly.

| Strength of the rule | Distance from "river" to "loan" | Distance from each "bank" to its neighbor |
|---|---|---|
| 0 (off) | 2 or more | 0.00 |
| 0.1 | 1.85 | 0.15 |
| 1 | 1.50 | 0.50 |
| 10 | 1.35 | 0.65 |
| 100 | 1.34 | 0.66 |

The stronger the rule, the closer "river" and "loan" get, and the further each "bank" is dragged from where it belongs. Anyone can check the numbers: at strength *a*, "river" and "loan" settle 2(1 + 2a)/(1 + 3a) apart, and each "bank" settles 2a/(1 + 3a) from its neighbor. This is a toy with four points, not a test on a real model. It shows only that the rule pulls the wrong way.

## The fix

Keep a separate place for each meaning. Record that they share a word as a link between them, not as closeness.

Merging is still right in a different case: one thing met in many contexts. Paris in a travel guide and Paris in a history book are the same city.

## Why this matters for thinking in vectors

Merging is what a word does. Inside the model the two banks are different thoughts. Written down, both become "bank", and the reader has to work out from the rest of the sentence which one was meant. Usually that works. But it is a small example of what [this project](README.md) is about: a thought can be more definite than the word it is turned into.

## What is already known

Most of this is not new.

- Giving a word one vector per meaning goes back to at least 2010 (Reisinger and Mooney, "Multi-Prototype Vector-Space Models of Word Meaning"). A 2014 paper (arXiv 1504.06654) describes the same problem with "plant", "pollen" and "refinery".
- Models since about 2018 already give a word a different place in each context. In three of them, a single fixed place per word explained less than 5% of the variation on average (arXiv 1909.00512).
- In one such model, BERT, unrelated meanings ("bat" the animal and "bat" for baseball) sit further apart than related ones ("chicken" the animal and "chicken" the meat) (arXiv 2010.13057). A later dataset found that the distances follow human judgment only in part (arXiv 2105.13266).

So a modern model may already do what this page asks for, without being told to.

## What would change my mind

If an explicit link adds nothing to what models already learn, the idea isn't needed. A fair test would fine-tune a small open model three ways, with nothing added, with merging, and with links, and see how often each picks the right meaning. I expect merging to do worst. Nobody has run this for this page.
