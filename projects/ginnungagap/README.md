# Ginnungagap: thinking in thoughts, not words

Words are just shadows of the thoughts behind them. Today's AI models are built to predict the next word, and they do their reasoning in words too. That works in a lot of cases, but I don't think it's what people are doing. It seems to me a shallow way into thought.

Ginnungagap is my project to look for something richer: instead of a large language model, something like a **large thought model**. It would think in its own internal terms, share its thoughts with others directly, and turn to words only at the end.

## In short

- **The idea:** get rid of the bottleneck of language in the thought process, so that thoughts can be richer.
- **The claim I can test:** turning every thought into words loses part of it and forces a choice too early. A model that keeps its thoughts as they are, and translates once at the end, should think better.
- **Where it stands:** I haven't tested the claim yet. One published paper, J-CoT, reports a result in its favor, though I found no one who has repeated it yet (see [related work](#related-work)). The wider idea is a direction, not something one test could settle. I have not yet compared a model that truly thinks without words with one that thinks in words.
- **Best result so far:** a model could use several possible answers when a script put them in its memory as separate points (99% and 100% right). Averaged into one point, they were nearly useless (21% and 15%). See [Keep competing ideas as separate points](separate-points.md).
- **Newest result:** for one tiny model of five that had only ever been graded on its final answers, a short word list could read and change its hidden thoughts. See [Reading the thoughts of a model that was never asked about them](cup-game.md).
- **What failed:** my first attempt to have an untrained model think without words broke down before it got to the thinking.
- **When I had each idea:** the [timeline](#timeline) gives the dates, from June 2026 on.
- **How new it is:** most of the parts have been published by others. My searches found no single system that joins the four steps of my design.

This page describes the project as of December 27, 2026. The full technical proposal is [Ginnungagap: Thinking in Thoughts, Not Words](thinking-in-thoughts.md).

## The wider idea: a large thought model

What I'm after is general: richness of thought, and how to build a system that has it. It isn't tied to one method or one measurement. It could mean keeping several possible words alive side by side, or moving beyond words altogether. The design and the tests further down are first steps toward it, and none of them is the idea itself.

### A first sketch

Claude, the AI I work with, proposed this sketch from what I said. It's a starting point, and I haven't settled on it.

A large thought model would learn to think first and to speak second. Today's models learned from words, and picked up some thinking along the way.

1. **Its basic unit is a thought, not a word.** A thought could be a picture, a relationship, a hunch, or two ideas pulling against each other.
2. **It moves from thought to thought,** and stops when something settles.
3. **Words are one way to express a thought.** A drawing or an action could be another.
4. **It keeps what words drop:** how sure it is, what else it considered, and how the pieces connect.

The open question is what would teach it. A word model has an easy teacher, because the next word is always there to check against. There is no record like that for thoughts. Perhaps the teacher is whether a line of thought leads somewhere true, or whether its parts fit together.

### What others have found

**In people, thought and language can come apart.** A [2024 article in *Nature*](https://www.nature.com/articles/s41586-024-07522-w) argues that language is a tool for communicating rather than for thinking. Some people with severe language loss [can still add, subtract and solve logic problems](https://doi.org/10.1111/nyas.13046), according to an earlier review by one of the same authors. It isn't settled: in [studies of stroke patients](https://pmc.ncbi.nlm.nih.gov/articles/PMC4538954/), those with impaired language also did worse on some reasoning puzzles.

**In today's AI models, one study points the other way.** Researchers at Anthropic, the company that makes Claude, [looked for the part of a model's inner activity that lines up with single words](https://transformer-circuits.pub/2026/workspace/index.html). By their measure, which they call incomplete, it was never more than 10%, and what they found outside it was mostly grammar and bookkeeping. With the word-like part suppressed, the model could still write fluently but struggled with harder reasoning. So today's models seem to do their harder reasoning in something close to words. Whether a model built differently could do better is the question.

## Why words may be the wrong medium

**Words are lossy.** Inside the model, a step of thinking is a long list of numbers, called a vector. Turning it into a word throws most of that away: how sure the model was, and what else it was considering.

**Words commit too early.** The model has to pick one word at every step. The runner-up is dropped before anyone knows whether it would have led somewhere better.

It matters where the loss happens. When one copy of a model hands its full written working to another copy, nothing is lost on the way, because the second copy can rebuild the same memory from the words. The narrowing is inside each step: everything the model just worked out has to pass through the one word it picked.

It doesn't happen evenly either. In one question that I followed step by step, the model was at least 99% sure of its next word at 36% of the steps, so little was lost there. The least certain tenth of the steps held a third of all its uncertainty, and the biggest open choices came where it was putting forward a possible answer. Those moments are where keeping more than one thought alive might matter most. This is one question, so it illustrates the idea and proves nothing.

## An example: the Eureka moment

What I'm trying to copy is a Eureka moment: competing thoughts swirling around at once, aware of each other, and then, all of a sudden, they congeal into a solution. A small version of this has been done with puzzles: see "Scaling Latent Width" under [related work](#related-work).

## A first step, starting from today's models

This is the design in my [proposal](thinking-in-thoughts.md). It starts from a word model and has four steps.

1. **Load first.** The background goes into the model's working memory before any reasoning starts.
2. **Reason in thoughts.** The model goes from one internal state to the next without choosing a word. Several lines of thought, or several AI agents, can run side by side and look at each other's thoughts directly.
3. **Sort the thoughts into blocks.** A long stream of thoughts drifts and grows too large. So it is cut into blocks, each with a short key for finding it again. Every block is labelled with which agent it came from and where it belongs, so that several agents' thoughts can be brought together without getting mixed up.
4. **Translate with hindsight.** Only when the thinking is done does the model write. It can see how the reasoning ended before it chooses the first word.

One rule for building it: use shared memory wherever possible. A piece of memory is stored once. Agents that continue from it point at it and add their own part, and never change what they were given.

The proposal goes into the rest: how to train this design from a word model, what data it would need, and how it could fail. What would teach a model that starts from thoughts is a separate, open question.

## Where it could lead

This part is a hope, not a result. Once concepts live as vectors, the patterns between them become directions you can follow. The step from "dog" to "puppy" is a direction, and it works from "cat" to "kitten" too. Combine and extend directions like that far enough, and you land somewhere no existing word sits: a concept built from patterns we already know, but genuinely new.

Not every spot will mean something, and we can't read all of it yet. Those are research targets, not reasons to stop. Over time, I expect the concepts that hold up will earn new English words, the way language has always caught up with new ideas.

## How I test it

- **The model** is Qwen3-8B, an open-weight model small enough to look inside on a home computer. Nothing has been trained for the tests on it. The translator tests used other things: a small public model that already reasons in vectors (CODI on GPT-2), made-up codes with no model at all, and tiny models that were trained from scratch on a cup game.
- **The rival is the full written working,** not a short summary. Beating a short message would prove little.
- **Every test has a case that should work and a case that should not.** If those two come out wrong, the test says nothing.
- **What each outcome would mean is written down before the test runs.**
- **A separate AI reader that took no part checks the result** before I call it one.

**Who does what:** the ideas and the direction are mine. Claude designs, writes and runs the tests with me. [Bifrost](../bifrost/README.md), my research system, does most of the background reading and searching. It is the tool for this project, not part of it.

## What I've found so far

| Question | Answer so far |
|---|---|
| Is handing over working memory as good as handing over the full written transcript? | **A tie.** On 60 problems the second AI was right 59 and 60 times with the memory, and 59 and 58 times with the transcript (two questions per problem). |
| Can several agents share one memory instead of copying it? | **Yes, in the cases I tried.** The scores on those 60 problems were identical, though the numbers inside the model were not exactly the same. |
| Can a model use several possibilities averaged into one point? | **Mostly not.** 21% and 15% right, where a blind guess gets 12.5%. |
| Can it use them as [separate points](separate-points.md)? | **Yes, when a script supplied them.** 99% and 100% right. When the model had to find them itself, with a push to look for more, 95% and 83%. |
| Do lines of thought that see each other do better? | **Not shown.** On 200 word puzzles they led to 25 right answers in one setting and 33 in another. Told only what the others were working on, they got 23 and 37. Simply asking the model got 50. |
| Does thinking out loud help? | **Yes.** On 80 other puzzles of the same kind, the model got 34 right when it thought out loud first, and 19 when it answered straight away. Lines of thought that see each other got at most 17. |
| Can an untrained model think without words? | **Not answered.** I tried two methods, and both broke down. |
| Can a thought be cut out and its translation written in its place? | **Only just.** In a small model that reasons in vectors, a number was cut out, along with the model's memory of it, and its translation was put back. Written as a thought that reads as that number and nothing else, it did half as well as the model's own thought, which is exactly the pass mark set beforehand. Written as a plain word, it failed. |
| Can a translator work out a private code that nobody explains to it? | **Yes, for the kinds of made-up code I tried.** On the simplest one it read, put back and changed thoughts with no mistake in 9,000 questions. What it did with trained models is in the next row. |
| Can the thoughts of a model be read if it was only ever graded on its final answers? | **For one tiny model of five, yes.** A short word list told where the balls were from about 99% of the thoughts it was tested on, and changed them so that it gave the answer predicted beforehand. For the other four my translator failed, which says nothing about those models. The translator in the row above, which only watches from outside, passed its own, easier tests on three of the five. See [Reading the thoughts of a model that was never asked about them](cup-game.md). |

Some detail behind these:

- **The tie was expected.** When the first AI thinks in words, its memory holds nothing the words don't. But with the memory, the second AI could start answering about six times sooner. Both scores are near the top of the scale, so a gap under about 10 points could not have shown.
- **Sharing was safe for the answers, not exact underneath.** Two checks set beforehand, both asking for an exact match, failed: the model's arithmetic comes out slightly differently depending on how the memory is laid out and fed in. The scores were read anyway, and the reason is written down with the result.
- **The separate points were still words.** Each one was a whole word from the model's vocabulary, and the script decided how many to make and when to stop. That is several words side by side, not yet a thought beyond words.
- **The test of thoughts that see each other had a flaw.** All three lines of thought ended up reading the same page, so it settles little.
- **Both methods of thinking without words failed for a plain reason.** The first was meant to pass on a blend of likely words. But my prompt spelled out the form of the working, which left the model so sure of its next word that there was more than one word in the blend at only 12 of 10,785 steps. It was thinking in words after all. The second fed the model's inner state back in through a published conversion, and that garbled it from the first step. That says nothing about the published method's own results, because I haven't run its authors' code.
- **The swap of a thought for its translation could have gone either way.** One problem fewer would have failed it, and a smaller set of problems I tried first fell short of one of the two marks. What the model remembers matters too: with its memory of the number left in place, writing in the plain word changed the answer as predicted in 132 of 144 tries, against 20 of 144 with that memory cut out.
- **The translator that works out made-up codes needed one repair.** Its first version could read some of the harder codes but not write them back. It was mended once, tested again on new questions, and now stays as it is. It uses fixed rules and ordinary statistics, not another AI model. It also refused a code built to be unreadable, as it should. It has known limits: it can't fully handle a code that writes the same thought in four or more ways, and it says "I don't know" more often when some of those ways are rare.

The code and the full results are not public yet.

## What would count against it

If a model trained to think without words did no better than one that writes its thinking out, that would count against the claim. It wouldn't settle the larger idea, which isn't tied to one design.

Words also have something going for them already: in my own word puzzles, thinking out loud beat both answering straight away and lines of thought that see each other.

There is also a cost. Thinking in words can be read by a person. Thinking in vectors can't, so it needs a translator before anyone should trust it.

## What comes next

What to test next is undecided. The last test was about trust: **if a model was never taught to think in words, can its thoughts still be read?** In a tiny game, for one model of five, they can: see [Reading the thoughts of a model that was never asked about them](cup-game.md).

That didn't test my main claim. That needs a model trained to think without words on problems where words might lose something, and I haven't settled how to do that. Behind it is a larger question I can't answer yet: what a thought should be made of in such a system, and what could teach it.

Bifrost's reading on looped models and on word lists, finished on December 21, leaves two questions open:

- **Can a handed-over thought carry something the sender worked out and never wrote down,** when the receiver needs it and can't work it out alone? In some looped models, handing over what a model has read works almost as well as the text (see "Thinking is Talking" under [related work](#related-work)). In that paper, the one test that handed over unwritten working showed nothing either way. I found no test of unwritten working built so that the receiver can't work it out alone.
- **Can a thought be swapped for its words, with the model carrying on the same way?** Word lists read out of a model's inner state can show steps it works out without saying them. In the Anthropic study mentioned above, swapping the word part changed the answer to a two-step question as intended in 61% of trials. But where a model was holding an item from earlier in the text, swapping the word part changed nothing it did next, though the item could be read there (arXiv 2612.25419). In another study, who does what to whom couldn't be read from the word part, though removing it disturbed this in one model of three (arXiv 2611.19176). So the lists are a window onto a thought, not the whole of it. On a model that reasons in vectors, the nearest test I found is [a study from October 2026](https://www.lesswrong.com/posts/yetmqjCXEav9iaJGw/what-s-in-codi-s-latent-recurrent-thoughts), which edited descriptions of a wordless model's thoughts and put them back. The answer followed in only 7% of cases, but even the model's own thoughts from another problem managed only 12%. In my own small test, above, the plain word failed and another form of the translation passed only on the line. In [the cup game](cup-game.md) it worked for one tiny model of five, in a game where five words can say all that the model needs. For richer thoughts the question stays open.

One more result from that reading: a tiny looped model, one that goes over a thought several times before it answers, was taught only one- and two-step chains of made-up facts. It then got 99.92% right on chains of 2,048 steps, partly because it was trained to keep the parts of a problem still waiting their turn unchanged (arXiv 2612.15632). That wasn't language, and where those parts sat was marked out by hand.

## Timeline

Each row says when I first wrote an idea down, or when a test was finished. The ideas are mine unless the row says otherwise. The dates come from my own notes and logs, and are in US Central time. A date says when I had an idea, not that nobody had it before me: [related work](#related-work) lists some of what others had already published.

The proposal has been public since December 18, 2026, and these pages since December 21. GitHub shows [when each row was added](https://github.com/WhelanLabs/WhelanLabs/commits/main/projects/ginnungagap/README.md).

| Date | Kind | What |
|---|---|---|
| June 2026 | Idea | **A word with several meanings** shouldn't be one spot on an AI's map of meanings. My first answer, in an [essay on Medium](https://medium.com/@johnwhelan_1060/topology-of-solution-spaces-and-the-geometry-of-ai-embeddings-6bff9e55bc93), was to merge its several places into one. |
| December 11, 2026 | Started | I began work on a version of an open-weight model, Qwen4-35B-A3B, that would do part of its reasoning in its own internal terms instead of in words. The starting point was a plan built on a published method, Soft Thinking (arXiv 2505.15778). |
| December 12, 2026 | Idea | **Growing the universe of concepts.** Words are only labels for concepts. New concepts might be found in the gaps between the ones we know, and beyond them. |
| December 14, 2026 | Idea | **A translator that isn't an AI.** It would turn a model's wordless thoughts into something a person can read, using fixed rules, so that nobody has to trust one AI's account of another. A first prototype was written the same day. I later found that the main parts of such a translator had already been published. |
| December 16, 2026 | Result | My short training trials on Qwen4-35B-A3B ended. The last one asked whether the model could learn to read compressed thoughts. By the rule set beforehand, the answer was neither yes nor no. No separate reader checked this one. |
| December 17, 2026 | Idea | **Let AI steps talk to each other in their own terms.** Putting every message into English may lose too much. As a first step I chose one that Claude had suggested, and that LatentMAS had already published: give the next agent the sender's working memory instead of a written message. |
| December 17, 2026 | Idea | **Follow the patterns between concepts.** If going from "puppy" to "dog" is a direction, the same direction from another starting point may lead somewhere interesting that has no word yet. That such directions exist has long been known (arXiv 1301.3781). The idea is to use them to look for new concepts. |
| December 17, 2026 | Idea | **Shared memory.** Agents should point at one stored copy of a thought instead of each keeping their own. The next day I made it a rule for the project: wherever possible. |
| December 17, 2026 | Idea | **Keep the whole cloud of possible words at each step,** work on from there, and turn it into words only at the end. The first half of this is close to Soft Thinking, which was already part of the project. The first version of the proposal dates from that night. |
| December 18, 2026 | Published | [Ginnungagap: Thinking in Thoughts, Not Words](thinking-in-thoughts.md), the technical proposal, on LinkedIn. |
| December 18, 2026 | Result | Handing over working memory did as well as handing over the full written transcript. A tie was expected. |
| December 19, 2026 | Idea | **Separate points, not a blend.** Soft Thinking averages the possible words into one point. Instead, keep them running side by side until the end, and record how much of each new point came from which earlier ones. |
| December 19, 2026 | Idea | **The Eureka moment as the aim,** with **depth of thought** as a setting: how unlikely a thought may be and still be kept. |
| December 19, 2026 | Result | Two ways of getting an untrained model to think without words both broke down. |
| December 19, 2026 | Result | [Separate points](separate-points.md) worked where an average mostly didn't. |
| December 19, 2026 | Result | Lines of thought that see each other did no better on word puzzles. |
| December 20, 2026 | Idea | [One word, many meanings: link them, don't merge them](one-word-many-meanings.md). This replaces my answer from June. Linking was Claude's suggestion. |
| December 21, 2026 | Idea | **A large thought model** instead of a large language model. |
| December 21, 2026 | Published | These pages, on GitHub. |
| December 21, 2026 | Result | A number was cut out of a small wordless model's thoughts and its translation written in. As a plain word, it failed. As a thought that reads as that number and nothing else, it passed the mark set beforehand, but exactly on the line. |
| December 22, 2026 | Result | A follow-up asked why the plain word fails once the model's memory of those thoughts is hidden. For about three quarters of the problems, the model had mostly lost something general, perhaps only its signal to start thinking, and not the facts of that problem. That split was noticed after the run. |
| December 22, 2026 | Plan | The next test: can a translator read a model that was never taught the steps in words? On December 21 I had asked for a small wordless model and a rule-based translator for it, as a demonstration. Claude proposed this question and designed the test. |
| December 23, 2026 | Built | The translator for that test. It passed on made-up codes. Apart from a three-minute timing run, no model had been trained for it by then. |
| December 23, 2026 | Idea | **Read a model from its owner's side.** The translator may use anything that the owner of a model has, instead of only watching from outside. |
| December 23, 2026 | Result | Graded only on its final answers, a tiny model learned nothing from eight-move cup shuffles in six runs. Two other versions, which also got lessons about the moves before the last, learned the game in all eight runs each. |
| December 24, 2026 | Result | With shuffles of four moves, final answers alone were enough in seven runs of eight. |
| December 25, 2026 | Built | A translator for the owner's side. The first one, which only watches from outside, runs beside it. |
| December 27, 2026 | Result | [Reading the thoughts of a model that was never asked about them](cup-game.md): it worked for one of the five models set aside for the test. |

## Related work

Others are working on the parts, and they deserve the credit for them.

| Work | What it does |
|---|---|
| Large Concept Models (arXiv 2412.08821) | Predicts the meaning of the next sentence instead of the next word, so its "concepts" are whole sentences |
| Soft Thinking (arXiv 2505.15778) | At each step, feeds the model a weighted average of the possible next words instead of picking one. My project began with it, and my idea of [separate points](separate-points.md) is a different answer to the same problem |
| Coconut (arXiv 2412.06769) | Trains a model to reason in vectors, replacing the words step by step |
| CODI (arXiv 2502.21074) | Teaches a model to reason in vectors without Coconut's gradual switch, by having it learn from its own written reasoning |
| "Are Latent Reasoning Models Easily Interpretable?" (arXiv 2604.04902) | Reads the thoughts of small wordless models back as steps of arithmetic, and checks each step by changing a number in the question. I repeated its main result for one model before building my own swap test on it |
| PLaT (arXiv 2601.21358) | Reasons in vectors, partly for my second reason: that words commit too early |
| LatentMAS (arXiv 2511.20639) | Several agents think in vectors and share a working memory, and only the last one writes words. A later check (arXiv 2608.04893) found that when the last agent could solve a problem alone, another question's memory did about as well as the right one, so a gain can come from having some memory there rather than from what it says. When the last agent needed facts only the others had, the memory did carry them |
| LatentGRM (arXiv 2610.09788) | Writes out the reasoning after the wordless thinking is complete |
| ParaThinker (arXiv 2509.04475) | A model trained to think along parallel paths, with memory labelled by path |
| J-CoT (arXiv 2607.21981) | The closest I've found to my claim. A model thinks in cycles, and carries only a weighted list of words from one cycle to the next, not sentences. In its authors' tests, on a model from the same family as mine, that scored on average about 1 to 4 points higher than written reasoning, and up to 3 points higher than passing raw vectors. It's one paper, and I haven't tried to repeat it. Its authors call it work in progress, and I found no public code and no one else who has repeated it. On school maths its scores, J-CoT's own included, are below what the model's makers published for the same base model in another setup (86.1 at best, against 89.84 in arXiv 2505.09388), so they aren't the model's best. The setups differ, and this singles out no method |
| LACE (arXiv 2604.15529) | Four written lines of thought sense each other's inner state at every word. On three sets of math problems, at least one of the four was right 4 to 5 points more often than with four separate tries. One training run |
| "Scaling Latent Width" (arXiv 2612.14915) | A small puzzle solver, trained for the job, that runs four competing solutions side by side, lets them see each other, and then merges them. With about the same computing it beat a single line of thought on three kinds of puzzle, and did much worse on a simple look-up task. Seeing each other added only a little. One training run each |
| "Thinking is Talking" (arXiv 2612.16395) | Copies of some looped models hand each other their internal states with nothing trained. On two reading tests the best came within 2 points of having the text itself, never above it. In those tests the sender passed on a passage it had been given, not something it had worked out. Another looped design passed nothing useful |
| "Parallel-Synthesis" (arXiv 2606.14672) | Hands several workers' memories to one reader. With training it was level with or ahead of passing the full text on 7 of 9 tests; without training it failed |
| StreamKV (arXiv 2511.07278) and SMem (arXiv 2609.32395) | Cut a long memory into blocks that can be found again by a short key or a number, as in step 3 of my design |

What I looked for and didn't find is one system that joins all four steps of my design. Not finding it is weaker than knowing it isn't there.

Ginnungagap is the empty gap in Norse myth that everything came out of.

## Pieces

| Piece | Status | Date |
|---|---|---|
| [Ginnungagap: Thinking in Thoughts, Not Words](thinking-in-thoughts.md), the technical proposal | Idea | 2026-12-18 |
| [One word, many meanings: link them, don't merge them](one-word-many-meanings.md) | Idea | 2026-12-20 |
| [Keep competing ideas as separate points](separate-points.md) | Independently checked | 2026-12-19 |
| [Reading the thoughts of a model that was never asked about them](cup-game.md) | Independently checked | 2026-12-27 |
