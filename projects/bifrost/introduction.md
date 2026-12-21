# An introduction to Project Bifrost

- **Main point:** Bifrost is a research system that runs on one computer in my house, keeps the exact quote behind every claim it records, and can work on a hard question for hours.
- **Status:** Tested
- **Date:** 2026-11-10
- **Who did what:** An AI collaboration with me, John Whelan. First published on [LinkedIn](https://www.linkedin.com/pulse/introduction-project-bifrost-john-whelan-ehwoc/). Claude (Anthropic's AI model) drafted the afterword. I reviewed the page.

This is Bifrost as it was on November 10, 2026. [Bifrost's own page](README.md) says how it works now, and [three weeks on](three-weeks-on.md) is the next article.

## What Project Bifrost Does

Project Bifrost is a research system I built that runs on one machine in my house. You give it a hard question, and it plans the work, searches the web, reads what it finds, runs calculations, and writes an answer that says where each claim came from. The reasoning is done by open-weight models on my own hardware. Nothing I ask leaves the house except the searches and page requests it makes on the public web.

The question I wanted to explore was simple: how far can a patient, private, single-user system get on problems that are actually hard?

## How a question gets answered

A local reasoning model (gpt-oss-120b) acts as the executive. It works in a loop: think, use a tool, review the result, and repeat until it has an answer or its budget runs out. A smaller model handles bulk reading, and a model from a different family can be used as a critic.

A request can take a few seconds or many hours. I choose when it runs and how long it may take. Long research runs in the background and steps aside whenever I want the machine for something else.

For a broad question, it splits the work among helpers, each researching one part. Every 15 minutes, it reviews its own progress. If it is going in circles, it is told to change approach, with each change more unusual than the last. If nothing works, it answers with what it has and says what it tried.

## Evidence, not confidence

The part I care about most is what happens to a claim. Each finding goes into a ledger with the exact quote it rests on and its source. Code checks that the quote really appears in the source, word for word. A model then checks whether the quote actually supports the claim. The answer is written from that ledger.

The model decides what to do. Plain code enforces the rules. It can only touch files in its own workspace, where every change is a git commit. Anything it runs happens in a sandbox with no network. Text from the web is treated as data, never as instructions. Every model call and tool call is logged, and the audit log is hash-chained so that tampering shows.

## Dreaming

When the machine has nothing else to do, Bifrost dreams: it works on one long question, in cycles, with no end. The rule of every dream is to aim for ideas that would surprise an expert in the field. Incremental fixes are welcome; they are necessary but not sufficient.

A dream can be about Bifrost itself, in which case it produces ideas for improving the system. Those are only proposals: I decide, and an accepted idea becomes a brief for Claude Code to implement. Or a dream can be about the world, such as "What will the UAE look like in 10 years?", and produce an essay with cited evidence.

A bold idea does not need to be published anywhere first. It does need a mechanism, a prediction that could be wrong, the cheapest test that would show it wrong, and an honest case for why it probably fails.

## Measuring it

I also wanted to know whether a change actually helps, so Bifrost has an evaluation system. Questions with known answers run as background jobs and are scored automatically. The first set scored 0.86, but those questions mostly tested finding the right page, which isn't what I care about.

So there is now a harder set, with answers that cannot be looked up. Most of its questions are generated fresh for every run, and they are scored by code. Each carries hidden markers and a planted decoy answer file, and the system audits every run for signs of cheating.

## What it is not

It is not fast, and it is not a product. It serves one person. It does research only: it places no trades and uses no accounts. It cannot change its own code. I have not yet shown that its answers beat those of the large commercial systems, and its dreams have only just begun.

The machine is a Minisforum MS-S1 Max with 128 GB of memory. The software is under 10,000 lines of plain Python, with no agent framework, and the models are served by Ollama. Claude Code wrote most of the code. I made the decisions, and I still push the button.

## Afterword, December 2026

The model that does the thinking is now Qwen4-35B-A3B, and the code has grown to about 26,000 lines. Bifrost still can't change its own code. For two weeks, though, an autopilot working under my rules had Claude Code build some of its ideas without my pressing the button.
