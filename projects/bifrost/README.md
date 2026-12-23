# Bifrost: a research system that runs on one computer at home

Bifrost is my research system and the foundation for my work. It kicked off my other projects, [Ginnungagap](../ginnungagap/README.md) and [Idunn](../idunn/README.md).

You give it a hard question. It plans the work, searches the web, reads what it finds, runs calculations, and writes an answer that says where each claim came from. The thinking is done by open-weight AI models on a computer in my house. It can spend a few seconds on a question, or many hours.

I built it to explore one question: how far can a patient, private, single-user system get on problems that are actually hard?

## In short

- **Its claims can be checked.** Each one is stored with its source and the exact words it rests on. Ordinary code, not a model, checks whether those words are really there.
- **The model decides what to do. Plain code enforces the rules.** Bifrost works only in its own folders, treats web pages as data and never as instructions, and logs every step.
- **It has worked on itself, under rules I wrote.** It proposes improvements, and for two weeks an autopilot had some of them built and kept.
- **What I have not shown:** that its answers beat those of the large commercial systems, or that any change it built into itself made its answers better.
- **What it is not:** fast, or a product. It serves one person, it does research only, and the code is not public.

This page describes Bifrost as of December 21, 2026. The [timeline](#timeline), which goes on to December 22, says when each idea came and each part was built. Two articles tell the story as it happened: [An introduction to Project Bifrost](introduction.md) (November 10) and [Project Bifrost, three weeks on](three-weeks-on.md) (November 29).

## How a question gets answered

1. **Taking the question.** A small model decides how much effort the question deserves and which model should take it. I can choose instead, and say when it runs and for how long.
2. **Working on it.** The main model, which I call the executive, works in a loop: think, use a tool, review the result, and repeat until it has an answer or its time runs out. Its tools search the web, read pages closely, run code, and look up what Bifrost has read before.
3. **Splitting it up.** For a broad question, the executive hands parts to helpers, two at a time, each researching one part.
4. **Taking stock.** Every 15 minutes, long research reviews its own progress. If it is going in circles, it is told to change approach, with each change more unusual than the last.
5. **Writing.** The answer is written from the recorded claims and then revised for the reader. A revision is thrown out if any citation, link or number went missing in it.
6. **Checking the answer.** When a job ends, code goes through its answer and lists which papers and links it really opened, which it only came across, and which appear nowhere in its records.

If nothing works, it answers with what it has and says what it tried.

## What happens to a claim

This is the part I care about most.

- Each finding goes into a ledger with its source and the exact quote it rests on.
- Code checks whether the quote really appears in the source, word for word.
- A model can then judge whether the quote supports the claim: yes, partly or no. That is a model's opinion, and it is kept apart from the code's check. About a third of the claims with a matching quote have been judged so far. The judge is now the same model that does the research, which makes this the weaker of the two checks.
- A calculation can be run again to see whether it gives the same result, and a model judges whether the code really shows what is claimed.
- A claim found wrong later can be marked wrong, with the reason, beside the original. It isn't quietly rewritten.

On December 21, 2026 the ledger held about 9,400 claims. For about 7,100 of them the quote was found in the source. The rest stay in the ledger marked as not found.

The strictness has a reason. In December, one long answer gave three paper numbers from memory, and all three belonged to other papers. That is why finished answers are now checked in code too.

## What it can work with

- **The web.** Searches go through a search program on the same machine, which passes the words on to public search engines.
- **The web as it was.** A question can be held to pages archived on or before a chosen date, so that Bifrost can be tested on the past without seeing what came next.
- **Its own library.** Pages it reads are kept, about 3,800 documents so far, and can be searched by word and by meaning.
- **Offline archives.** Wikipedia and other references are stored on the disk and work with no internet at all.
- **A sandbox.** It writes and runs programs in a closed-off space with no network.
- **A memory of its work.** Each line of work has its own folder with notes and a diary: what was guessed, how it was tested, and what came of it. Later questions can build on that.

## What keeps it in bounds

- **It can't change its own code.** Bifrost runs under one account, and its code belongs to mine. Only my account can change it, and that is where the autopilot described below runs.
- **It only touches its own files,** and every change there is recorded in git, so any of them can be undone.
- **Text from the web is data.** An instruction found on a page is not one to follow.
- **Everything is logged.** Every model call and tool call goes in a log, and the audit log is chained so that tampering shows.
- **It stays home.** The thinking happens on my machine. What goes out is its searches and page requests, and email, only to addresses I allow.
- **It does research only.** For example, it places no trades.

## Dreaming

When the machine has time to spare, Bifrost dreams: it works on one long question, in one-hour cycles, with no end. The rule of every dream is to aim for ideas that would surprise an expert in the field. Incremental fixes are welcome. They are necessary but not sufficient.

A dream can be about the world, such as "What will the UAE look like in 10 years?", and then it writes an essay with cited evidence. Or it can be about Bifrost itself, and then it proposes improvements. The current one, which asks what would most improve Bifrost's help on hard research problems, has run for 181 cycles, about 149 hours, and is paused for now.

A bold idea doesn't need to have been published anywhere. It does need four things:

1. a mechanism, meaning a reason it would work
2. a prediction that could turn out wrong
3. the cheapest test that would show it wrong
4. an honest case for why it probably fails

## Changing itself

At first I decided on every change. On November 27 I wrote the rules down instead and let an autopilot apply them every hour:

1. The dream proposes a change.
2. If my rules don't allow it, it waits for me.
3. Claude Code, Anthropic's coding agent, builds it and runs the tests.
4. If it touches a protected file, it is taken out at once and held for me.
5. If a comparison with the old code shows that Bifrost got worse, it is taken out.
6. Otherwise it stays.

The protected list is the most important rule. It covers the sandbox, the audit trail, the evaluation and the autopilot itself. A system that improves itself must not be able to edit the rules it is judged by.

In two weeks the autopilot built and kept four changes, all small:

- the research diary
- retrying a page that failed to load
- a few of the exact quotes shown under each answer
- a hint for a common coding error

It held five more for me because they touched protected files.

## Measuring whether a change helped

A self-improving system is only as good as its measure of "better", and mine was broken at first. I ran the same model five times on a hard set of questions that are made new for each run. The scores were 0.486, 0.508, 0.565, 0.625 and 0.663. I was also changing Bifrost's code between those runs, so the spread isn't all luck. But I had no way to tell a real improvement from an easier draw of questions.

So now the old and the new version answer the very same questions, and a statistical test asks whether the difference is more than chance. One such comparison takes about 14 hours. These are the full comparisons finished so far, with scores from 0 to 1:

| What was changed | Questions | Average change | Verdict |
|---|---|---|---|
| gpt-oss-120b replaced by gemma4-31b | 53 | 0.00 | no difference shown |
| gpt-oss-120b replaced by ornith-1.5-122b | 21 | −0.19 | worse |
| gpt-oss-120b replaced by qwen3-abliterated-30b | 21 | −0.50 | worse |
| Qwen4-35B-A3B replaced by gemma4-31b | 20 | +0.09 | no difference shown |
| Research diary added, with gpt-oss-120b | 42 | +0.02 | no difference shown |
| Research diary added, with Qwen4-35B-A3B | 20 | −0.20 | no difference shown |

The research diary is the only change Bifrost built into itself that has been through this. It has not been shown to help. With the newer model it may even have hurt, but on 20 questions that could still be chance (p = 0.07).

## Working with Claude

Claude Code wrote most of Bifrost's code. I made the decisions, and more than 140 of them are written down with their reasons.

Claude also uses Bifrost. In any of my projects it can search what Bifrost has read, have a claim checked against its source, have a calculation rerun, or hand over hours of research. For a deep question, Claude frames it and Bifrost does the long reading.

The checking runs the other way too. In November, Claude told me from memory that no AI had solved a Millennium Prize problem, two months after OpenAI had announced a solution to one. So when I work on Bifrost with Claude, its claims about the world are now compared with what it actually looked up, before the answer reaches me. A claim from memory with nothing behind it goes back to be checked.

Claude runs on Anthropic's computers, so whatever it reads from Bifrost goes there. Bifrost's own work stays on my machine.

## The machine and the models

It all runs on one Minisforum MS-S1 Max with 128 GB of memory, shared by the processor and the graphics chip, and a 4 TB disk. The models are served by Ollama.

| Job | Model |
|---|---|
| Almost everything: planning, reading, checking, writing | Qwen4-35B-A3B |
| Writing code | Qwen3-Coder-Next |
| Sorting incoming questions | qwen3.5-9b |
| Grading written test answers | qwen3.6-27b, so that the main model doesn't grade itself |

The software is about 26,000 lines of plain Python, with no agent framework.

Memory is the limit. The machine has run out of it and crashed several times, because one large model was loaded beside another job. Now a job has to reserve the graphics chip before it starts.

## What is paused or switched off

- **The autopilot and the dream.** The autopilot last ran on December 11, and the dream has been paused since December 12, while the machine works on Ginnungagap.
- **Forecasts.** Bifrost was asking itself questions about future events and giving odds, to be graded by what happened. I paused that on December 8. The questions still open haven't come due, so none has been graded. In a separate trial on 33 past questions, using only pages from before each outcome, its odds were worse than the betting market's, though 33 is too few to be sure.
- **Choosing its own models.** Bifrost used to find, test and swap models by itself. Since December 9 I choose them again, with Claude's help and from published measures.
- **Asking Claude for help** in the middle of a job is built, but switched off until I decide what may leave the house.

## What it is doing now

Mostly reading for Ginnungagap. Since December 17 it has run more than 25 research jobs for that project, most of them on what others have already published.

It also keeps the process these pages go through: a check in code, one independent reader, and my review of the exact text.

## Timeline

Each row says when I first wrote an idea down, or when a part was built. The dates come from Bifrost's own logs and my notes, and are in US Central time. A date says when I had an idea, not that nobody had it before me.

The two articles were published on the dates shown, and this page on December 21, 2026. GitHub shows [when each row was added](https://github.com/WhelanLabs/WhelanLabs/commits/main/projects/bifrost/README.md).

| Date | Kind | What |
|---|---|---|
| October 29, 2026 | Started | Building began, from a written plan. |
| November 6, 2026 | Started again | I set the earlier versions aside and began the present one: a research system that runs entirely on one computer at home. |
| November 7, 2026 | Idea | **Time and disk space instead of bigger hardware.** Let it work on one question for hours, and keep what it reads. From the same day, code checks every quote against its source. |
| November 8, 2026 | Idea | **Dreaming.** When nothing else is running, it works on one long question, with no end. |
| November 10, 2026 | Published | [An introduction to Project Bifrost](introduction.md). |
| November 10, 2026 | Built | A hard set of test questions whose answers are on no page, most of them made new for each run. |
| November 11, 2026 | Built | Calculations are run again and checked, not only quotes. |
| November 26, 2026 | Built | The old and the new version answer the very same questions, so that a real improvement can be told from luck. |
| November 26, 2026 | Built | Claude can use Bifrost, and Bifrost's library can be searched by meaning. |
| November 26, 2026 | Idea | **Let it change itself with very little of me in the loop.** The next day an autopilot began to apply rules I had written, instead of asking me about every change. |
| November 28, 2026 | Built | The research diary, which Bifrost proposed itself. |
| November 29, 2026 | Published | [Project Bifrost, three weeks on](three-weeks-on.md). |
| December 4, 2026 | Built | A question can be held to the web as it was on a chosen date. |
| December 8, 2026 | Changed | Qwen4-35B-A3B became the main model. |
| December 10, 2026 | Changed | All my projects may use Bifrost's research tools. |
| December 12, 2026 | Paused | The dream, while the machine works on Ginnungagap. The autopilot last ran on December 11. |
| December 17, 2026 | Built | Code checks the papers and links in every finished answer. A claim found wrong later is marked, not rewritten. |
| December 20, 2026 | Idea | **One way to publish for all my projects:** a check in code, one independent reader, and my review. |
| December 21, 2026 | Published | This page, on GitHub. |
| December 22, 2026 | Built | A better library search. Recorded claims can now be searched by meaning too. |

The name is the rainbow bridge in Norse myth.

## Pieces

| Piece | Status | Date |
|---|---|---|
| [Project Bifrost, three weeks on](three-weeks-on.md) | Tested | 2026-11-29 |
| [An introduction to Project Bifrost](introduction.md) | Tested | 2026-11-10 |
