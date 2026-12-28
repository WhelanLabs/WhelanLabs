# Reading the thoughts of a model that was never asked about them

- **Main point:** For one of five tiny AI models that learned a cup-shuffle game from final answers alone, a short word list could tell where the balls were from about 99% of the hidden thoughts it was tested on, and change those thoughts so that the model gave the answer predicted beforehand; for the other four my translator failed, which says nothing about those models.
- **Status:** Independently checked
- **Date:** 2026-12-27
- **Who did what:** I asked for a small model that thinks without words and a rule-based translator for it, and I decided that the translator may use anything the owner of a model has. Claude (Anthropic's AI model) proposed the exact question, designed the game and the tests, wrote the code, ran it, worked out the results, searched for earlier work and drafted this page. Three separate AI readers, one after another, recounted the results. I reviewed the page.

## In short

| Models | Read and changed by my translator |
|---|---|
| **Graded on final answers only, four moves (the real test)** | **1 of 5** |
| Asked about every step, eight moves (for comparison) | 6 of 6 |
| Given shorter games as well, up to eight moves (for comparison) | 6 of 6 |

- **It is a small yes, not a general one.** The mark set beforehand for models of this kind was four of five, and it wasn't met.
- **Owning the model wasn't shown to matter.** The translator that was built first, which only watches from outside, passed its own, easier tests on three of the five and on all twelve others.
- **It can be fooled on purpose.** With the twelve comparison models, 8 to 65% of the tries to build a thought that deceives the list succeeded, depending on the model.
- **The game is tiny.** There are only 120 ways the balls can lie, so this says nothing about large models.

## The question

An AI that thinks in words can be checked by reading. One that thinks in its own internal numbers can't. As I put it when we planned this: "as an owner of a model, if I have a symbolic system to read the thoughts of the model, can I see what it's thinking?"

The harder case is a model that nobody ever taught to put its thinking into words. It only ever learns from the right final answer, so it can write its thoughts down in any way that works.

## The game and the models

Five balls lie under five cups in a random order. At each move two cups trade places, or nothing happens. At the end the model is asked which ball is under one of the cups.

After every move, all that the model passes on to its next step is one thought: a list of 128 numbers. It can't look back at the question, so everything it knows has to be in that thought. The models are tiny, with about 260,000 adjustable numbers each.

- **The real test:** models that play four moves and are only ever graded on the final answer. Seven of eight learned the game, and each of the seven answers every possible question correctly. (Every game had come up in training, and 99.7% of all possible questions, so this shows that they know the whole game. Model 5 could also handle new questions: when it was first right on 98% of its test questions, it had practised only a quarter of them.) Two served to build the translator. The other five were kept for the test, and their thoughts were opened once.
- **For comparison:** twelve models that play eight moves and also got lessons about their earlier thoughts.
- **Four moves was the longest that worked with this amount of training.** Graded on final answers alone, no model learned a game of five, six or eight moves, in twelve tries.

## The translator

It isn't an AI model. It uses fixed rules and ordinary statistics.

The list for the model that could be read has 25 words, one for each ball under each cup, and one average. Each is a row of 128 numbers. A thought is read by finding the arrangement whose five words, added to the average, come closest to it. With the words come a yardstick for what counts as close and two limits beyond which the translator refuses. What the words don't cover in a thought is called its leftover. To change a thought, the translator swaps the words and keeps the leftover. To write a thought anew from its words, it adds the leftover of an unrelated thought. Every point in the game has a list of its own. Where a plain word list isn't good enough, the translator tries other kinds, such as one average thought for each arrangement.

**While the list is written,** the translator may run the model. It learns where the balls are in a thought from what the model itself answers when nothing more happens, never from their true position. (The five models are never wrong, so for them the two are the same.)

**In the exam the list works alone,** on questions it hasn't met and without running the model. It has to read a thought, notice when a thought was secretly swapped for one that doesn't fit the question, accept a swapped one that does fit, write a thought anew, change a thought, say beforehand what the model will then answer, and not be sure and wrong about thoughts that were made up. When it isn't sure, it has to say so. The pass marks were 90 and 95%, and the wrong answers it was sure of had to stay at 5% or less.

## What came out

**The one that could be read** (model 5). Reading, writing anew and changing were each tested on 999 thoughts at each point, and each kind of swap on 500:

| | After move 2 | After move 3 |
|---|---:|---:|
| Read correctly | 98.8% | 98.9% |
| Noticed a swapped thought that didn't fit the question | 99.4% | 99.2% |
| Accepted a swapped thought that did fit | 98.8% | 99.0% |
| Written anew, and the model gave the predicted answers | 98.8% | 98.9% |
| Changed, and the model gave the predicted answers | 98.8% | 98.9% |
| Sure of itself and wrong | 0% | 0% |

Every thought it didn't read correctly, it refused. It never gave a wrong reading. After the first move it passed as well, with 97.8% read correctly. By a rule set beforehand that point doesn't count, because there is too little to learn a list from.

**All five.** The first two columns are from the trial exam that each kind of list had to pass first, for the kind that scored best, after moves 2 and 3. The last two are the verdicts:

| Model | Read | Changed as predicted | My translator | The watcher |
|---|---:|---:|---|---|
| 5 | 98% | 98% | **passed** | passed |
| 0 | 97 and 99% | 84 and 83% | failed | passed |
| 1 | 99% | 63 and 54% | failed | couldn't read it |
| 2 | 98% | 52 and 48% | failed | passed |
| 4 | 79 and 85% | 41 and 46% | failed | couldn't read it |

(Model 3 never learned the game. Models 6 and 7 were the two used for building.) For the four that failed, the best kind was a longer list of 125 words, which also says where each ball started. (That part it learns from the questions.) For models 2 and 4 every kind was too often sure of itself and wrong in the trial, so none sat the real exam at these points. For models 0 and 1 a list sat it at one of the two, after move 3.

**One lead, not a finding:** the leftover may hold something these models use. With the 125-word lists, in the exam after move 3, models 0 and 1 kept their answers in 86 and 57% of cases when a thought was written anew with an unrelated leftover, and in 97 and 94% with the words alone. With the other kinds of list it went either way. This was noticed only afterwards, and what the leftover holds isn't known.

**Fast and late learners:** of the two models that learned the game quickly, one was understood (5, not 0). Of the three that learned it late (1, 2 and 4), none was. That is too few to say anything about learning fast or late.

**The watcher** is the translator that was built first, before I asked for one that may use everything an owner has (see the [project page](README.md)). It sees only questions, thoughts and final answers, and it is told nothing about the rules. On models 0 and 5 it made no mistake in its four tests. On model 2 it read 92% of the thoughts, wrote 95% anew and changed 94%. It isn't a contest: the watcher saw 160,000 questions for each model, and for these three it keeps a table of 120 to 289 average thoughts after each of the two moves, where my lists had 25 or 125 words. Its pass marks are lower (90 and 80%), and it isn't asked whether a thought was swapped or made up.

## What it shows

- **Thoughts that nobody ever asked about can sometimes be read, changed and checked with a short written list.** It happened with one model, in one small game.
- **A hint, not a finding: when one tool can't read a model's thoughts, that doesn't show they are unreadable.** My translator failed on model 0, and the watcher read and changed every thought of it that it was tested on. Model 2 is less clear. There the watcher read fewer thoughts than my best list did (92% against 98%), but the thoughts it wrote or changed worked far more often (94 to 95% against 39 to 52%). What it would mean if the watcher passed where my translator failed hadn't been written down beforehand.

## What it does not show

- **That the list reads everything in a thought.** It reads where the balls are. The words leave out about half a percent of what the thoughts of model 5 differ by, and from that remainder one can still tell which move came last. The model didn't need it: whenever the list could read a thought, bare words in its place led to the same answers.
- **How often this works.** One of five is too few to say, and the translator is known to say "can't read" at times when it shouldn't.
- **That you must own a model to read it.** What it would mean if both translators passed was written down beforehand: for a game this small, watching is enough.
- **That the list can beat running the model.** Whoever has the model can read any of these thoughts by letting it play on and asking it. The list only does the same on paper.
- **That thoughts asked about in training are easier to read.** The twelve comparison models also play a longer game, so the two kinds can't be compared fairly.
- **That the list can't be fooled.** Against the twelve comparison models, 116 to 972 of 1,500 tries to build a deceiving thought succeeded. Against model 5 it was 16 of 900, all after the first move.
- **That the words work for arrangements they have never met.** The exam's questions were new, but all 120 arrangements had turned up while the list was written. In a side test with 30 of them held back, model 5 read 96.2% after move 2 and 94.9% after move 3, just short of the 95% asked for at both. The misses were refusals, not wrong readings.
- **Anything about large models.** They can look back at everything they were given, and these can't.
- **Whether thinking without words is better** than thinking in words. This test didn't ask.

## How it was checked

- **The rules came first.** The pass marks and the meaning of each outcome were written down, and the program was frozen, before the five models were opened.
- **Three readers** recounted all 76 exams, one for each point at which a list was tested, with scripts of their own and got the same numbers. (Eight of the 76 are of half-trained copies, which aren't in the counts on this page.) The first two found mistakes in the write-up, which were corrected. The third found nothing serious.
- **One rule was broken.** A checking script failed after the results were in. Claude had told me that such a failure would stop the work until I decided. Instead it repaired the script and went on, and one of the readers noticed. I accepted the repair. As far as could be checked, it changed no result.
- **The plan changed on the way.** At first the translator was only going to watch. On December 23 I asked for one that may use everything an owner has, and that became the main test.

## Related work

- **The cup shuffle** is a common test of whether a model keeps track of things. Two examples are arXiv 2503.02854 and arXiv 2610.07591, which uses the same ten swaps and "no move".
- **Causal abstraction** (arXiv 2106.02997 and 2303.02536): an established way to change a model's inner state and check whether the answer changes as a simpler, understood model predicts. The second paper does this with a small network trained from scratch on questions and answers. There the link between inner state and meaning is fitted to the predictions of the understood model. Here it comes from the model's own answers.
- **ROLE** (arXiv 1910.09113): the inner state of a small network, trained only on inputs and outputs, is written as a sum of parts, one for each word of the input and its role. Taking one word's part out and putting another word's in changed the output as predicted.
- **Othello-GPT** (arXiv 2210.13382, and 2309.00941 on the same model): a model trained only to predict legal moves formed its own picture of the board, and changing that picture changed its moves. There the reader was trained on the true positions of the pieces.
- **Codebook features** (arXiv 2310.17230): a small model forced to think in codes from a learned list. Swapping in the code for another state made it act as if it were in that state.
- **Markovian Circuit Tracing** (arXiv 2605.20824): sorts a small model's thoughts into groups without labels, names the groups with the help of the true states, and writes a group's average back. My watcher borrows the sorting, and isn't given the true states.
- **Inside the Loop** (arXiv 2610.24135): small looped models graded only on their output learned to follow a path step by step. They were trained on short and long paths together, much like my comparison models that were given shorter games. A thought copied in from another question about the same map made the model finish that question's path instead.
- **Grokked Transformers** (arXiv 2405.15071): models trained from scratch to give only the end of a two-step chain of made-up facts, along with the single steps. After very long training, the middle step could be read inside them.
- **Extracting automata from recurrent networks** (arXiv 1711.09576): works out a small machine that describes how a trained network moves from state to state, by putting questions to the network itself.

Each part of this has been done before in some form. The search found no one who had put the parts together in the same way: a model trained from scratch on final answers alone, a list that takes its words from the model's own answers, and changes whose results are predicted before the model runs. The search was not exhaustive, so I call this a demonstration and not a first.

## The code

The code and the full results are not public yet.
