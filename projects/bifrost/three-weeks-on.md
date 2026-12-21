# Project Bifrost, three weeks on

- **Main point:** Bifrost began to propose and build changes to itself under rules I wrote, and that only makes sense with honest ways to measure whether a change helped.
- **Status:** Tested
- **Date:** 2026-11-29
- **Who did what:** An AI collaboration with me, John Whelan. First published on [LinkedIn](https://www.linkedin.com/pulse/project-bifrost-three-weeks-john-whelan-zubsc/). Claude (Anthropic's AI model) drafted the afterword and wrote the diagrams out as text. I reviewed the page.

This is Bifrost as it was on November 29, 2026. [Bifrost's own page](README.md) says how it works now, and [the introduction](introduction.md) came first.

## Who pushes the button

On November 10 I introduced Project Bifrost, a research system that runs on one machine in my house. The article ended: "Claude Code wrote most of the code. I made the decisions, and I still push the button."

Nineteen days later, that last sentence is no longer quite true. Bifrost now proposes changes to itself, and an hourly autopilot accepts the ones my rules allow, has Claude Code build them, measures whether they helped, and undoes what made things worse. I still write the rules. I no longer press the button for each change.

That shift, from making each decision to writing the policy that makes them, is the most interesting thing that has happened to the project. Almost everything else that changed follows from it: once a system can change itself, you need to measure honestly, choose models by evidence, and catch mistakes before they reach you. This is a report on what that took, and what it taught me.

| Where it runs | Part | What it does | What it calls |
|---|---|---|---|
| My account | Claude Code | chats and builds | the Claude model, Bifrost's MCP server |
| My account | Autopilot | hourly, by my rules | reads the proposals, has Claude Code build, commits to and reverts in the Git repository |
| My account | Git repository | Bifrost's own code | pushes to GitHub |
| Bifrost's account | MCP server | tools for Claude | searches and checks in the library and ledger |
| Bifrost's account | Worker and jobs | requests and dreams | runs the agent loop |
| Bifrost's account | Periodic tasks | watchdog, forecasts | email; reads the autopilot's log |
| Bifrost's account | Library and ledger | claims and quotes | qwen3.6-27b, for claim checks |
| Bifrost's account | Agent loop | the executive and its helpers | gpt-oss-120b, the tools, the library and ledger |
| Bifrost's account | Tools | web, sandbox, files | SearXNG for searches, and the web |
| Ollama | qwen3.6-27b | checking and reading | |
| Ollama | gpt-oss-120b | the executive | |
| Docker | SearXNG | searches the web's search engines | the web |
| Outside the machine | Anthropic API | the Claude model | |
| Outside the machine | GitHub | a backup of the code | |
| Outside the machine | Email | only to addresses I allow | |
| Outside the machine | The web | search engines, and the pages fetched | |

*Bifrost as deployed on November 29, 2026: components and calls*

Everything runs on one machine, split between two accounts. Bifrost's own account does the research and the measuring, and it cannot change its code. Only my account can: Claude Code builds there, and the autopilot commits there. The one place Bifrost looks into my side is the autopilot's log, read-only.

## The autopilot, and the night it said no

When the machine is idle, Bifrost dreams up ways to improve itself. Until November 27, every one of those proposals waited for me. Now an autopilot works through them every hour, running under my account rather than Bifrost's, within rules I wrote:

1. The dream proposes a change.
2. Does my policy allow it? If not, it waits for me.
3. Claude Code builds it and runs the tests.
4. Does it touch a protected file? If so, it is reverted at once and held for me.
5. Pairs measure it against the old code.
6. Did Bifrost get worse? If so, the change is reverted automatically. If not, or if no difference shows, it is kept.

*How the autopilot decides*

Fixes come before bold ideas, and a bold idea needs a checked source behind it.

Bifrost itself still cannot write to its own repository. What changed is who decides, not who types.

The most important rule is a protected list: the sandbox, the audit trail, the evaluation, and the autopilot itself. A system that improves itself must not be able to edit the rules it is judged by.

That rule fired for the first time last night. Shortly after midnight the autopilot accepted an idea for better forecasts: imagine several possible futures for each question, weigh them, and combine them into one probability by Monte Carlo simulation. Claude Code built it in minutes. The autopilot rolled it back at once and held it for me, because it touched protected code.

In the morning Claude Code reviewed the held change for me. The code worked, but the review caught two subtler flaws: the new forecasts could simply echo the old ones, and the comparison would report a difference without saying whether it was more than noise. I accepted the change with both fixed. Keeping a human on the rules, rather than on every change, worked as intended.

The same night brought a less flattering lesson. Right after that run, the autopilot quietly stopped. A scheduling detail meant it never ran again once my login session restarted, and for 19 hours nothing noticed. I found out only by asking what it planned to build next.

A system that watches itself needs something watching the watcher. Bifrost's watchdog now raises an alarm if the autopilot goes two hours without running, or is stuck. To do that it reads the autopilot's log, but it cannot change it: Bifrost may see what the autopilot does, never alter what it acts on.

And the morning's second flaw, a difference reported with no sense of how much was noise, is the theme of the next section.

## Learning to measure

A self-improving system is only as good as its measure of "better", and mine was broken in a way I did not see for two weeks.

The first article described a hard evaluation set whose questions are generated fresh for every run, so nothing can be memorized. Then I ran the same model on it five times, and the scores ranged from 0.49 to 0.66 with nothing changed but the luck of the draw. A single run could not show whether a change had helped. My first rule for adopting a new model, "beat the old one by 0.05", would have swapped models on luck.

| Full run of the hard set, gpt-oss-120b, new questions each time | Score |
|---|---|
| Lowest | 0.486 |
| Second | 0.508 |
| Third | 0.565 |
| Fourth | 0.625 |
| Highest | 0.663 |

*Bifrost's evaluation records: five full runs of the hard set, November 2026*

Each row is one full run. A change of 0.05 is small next to that spread of 0.18.

The fix is old and simple: a paired comparison. The old and new versions answer the very same questions, so the luck of the draw cancels out. Then a permutation test asks whether the difference is more than chance. If the change did nothing, each question's difference is as likely to point one way as the other, so Bifrost flips their signs at random thousands of times and counts how often the shuffled result looks as good as the real one: a Monte Carlo estimate of how surprising the difference is.

The cost is time. A pair takes about 14 hours of machine time, so the machine settles about one change a night. Measurement became the bottleneck, and the rest of the design bends around it: the autopilot builds at most one change a day, and anything that can rule an idea out in minutes instead of a night became the most valuable thing to build.

## Models chosen by evidence, not by me

The first article said "a smaller model handles bulk reading". Which model was a line in a config file that I edited by hand. But open models now arrive every few weeks, and at one point I found a large model sitting on the machine that nothing had ever tested.

Now Bifrost keeps up by itself. It finds new models that fit the machine, tries each on small tests for each job it might do, ranks them by what it measured, and proposes changes that the autopilot accepts within my rules.

So far it has downloaded 15 models and changed which model does a job 14 times. One morning it moved seven helper jobs to a new model, and two hours later to another. That churn is a warning that small tests are noisy too, and it is why one of the ideas now waiting replaces today's fixed margin of victory with a Bayesian test: switch only when the posterior probability that the new model is really better is high, so that how much evidence stands behind a difference counts, not just its size.

The lesson generalizes beyond my house: when the components change every few weeks, a hand-edited choice of model starts going stale the day you make it. Treat it as a measured decision that gets revisited.

## Claude and Bifrost, checking each other

In the first article, Claude Code only wrote the code. Now it also uses Bifrost. It can search what Bifrost has read, have a claim checked against its source, rerun a calculation, hand off hours of research, and recall what we decided in earlier conversations. For a deep question, Claude frames it and Bifrost does the long research.

The checking also runs the other way. On November 28 Claude told me, from memory, that no AI had solved a Millennium Prize problem. In September, OpenAI had announced that its model solved one of them, the Navier-Stokes problem ([NPR](https://www.npr.org/2026/09/22/nx-s1-5968588/openai-navier-stokes-problem-mathematicians-learn-little)). Claude's training simply ended before that.

So now, before an answer reaches me, a check pulls out Claude's claims about the world and tests them against what Claude actually looked up. A claim made from memory with nothing behind it sends Claude back to check. On the Millennium sentence it fired in under a second. Tellingly, the checker first missed it, because it counted "nothing in Bifrost's library" as support. A small library that has nothing on a topic proves nothing about the world.

| From | To | What passes |
|---|---|---|
| Claude Code | Bifrost's MCP server | a request for one of its tools |
| MCP server | library and ledger | a search of pages, claims and quotes |
| MCP server | check lane | a claim to check, or code to rerun |
| MCP server | research jobs | a question for hours of local research |
| MCP server | recall | a search of earlier conversations, which the autopilot hands over |
| MCP server | usage counts | each call, counted for the dream |
| Claude Code's finished answer | answer checker | its claims, set against the searches it made |
| Answer checker | Claude Code | "check again", when nothing supports a claim |

*Claude Code and Bifrost: components and calls, November 29, 2026*

The two meet in both directions. Claude asks Bifrost through one server of tools; Bifrost checks each of Claude's answers before I see it. Every call Claude makes is counted, so the dream can propose improvements to this side too.

The early numbers are humbling: so far it has flagged 8 of the 11 claims about the world it checked. Whether that means Claude often answers from memory, or the checker is too strict, is one of tonight's experiments. Claude also used Bifrost's tools less than it should have. A habit that matters needs a trigger outside the model's memory, so Claude's work now comes with a checklist of Bifrost tools to use, and Bifrost tracks how Claude uses it, so that half of the system can improve too.

One flag was well earned tonight. Explaining why the autopilot had stopped, Claude wrote that it "has never run". The check pointed to logs showing it had run that morning. Claude corrected itself before I acted on it.

## Graded by the world, not by a model

A standing worry with AI systems is models grading models. Three new parts of Bifrost take their scores from outside.

**A forecast set.** Every week Bifrost writes 20 yes-or-no questions about the world that will be settled within a few months, such as central bank decisions, elections and official statistics, and gives a probability for each. When a date passes, it looks up what happened, counting an outcome only if it can quote a source, and scores its probabilities with the Brier score, a proper scoring rule that rewards both being right and being well calibrated. No model can have seen the answers, because they did not exist when the questions were asked. The first ones resolve in mid-December at the earliest. As of this morning, each question is also worked as several possible futures, combined by Monte Carlo simulation and scored beside the direct guess, to see whether thinking in scenarios beats a single judgment.

**Search with a scorer.** Some problems come with an automatic measure of success. For those, Bifrost now runs an evolutionary search in the style of DeepMind's FunSearch: a coding model proposes changes to a program, Bifrost runs each candidate in its sandbox and scores it, and the best few seed the next round. The test problem is the cap set: the largest set of length-8 vectors over {0, 1, 2} with no three of them on a line. A simple greedy program finds 256, and FunSearch found 512 ([Nature, 2023](https://www.nature.com/articles/s41586-023-06924-6)). Bifrost's run, on local models on one home machine, has reached 400 after 180 candidates and about ten hours, and it carries on tonight.

**A findings library.** Everything that passed a check, quotes found in their sources and calculations Bifrost reran and reproduced, is now searchable in one place: about 650 claims and 63 results so far. A model's own notes never count as a source.

## When the dream could not rank its own ideas

The first article said the dreams had only just begun. The current one, about Bifrost itself, has now written 34 proposals, most of them dropped along the way. Then I noticed something odd: all eight live ideas carried the top impact score, 5 out of 5. The ranking could not tell them apart, so in effect the order was set by proposal number.

A score written when an idea is recorded says nothing about how it would actually turn out on this machine. So the next version, decided today and not yet built, replaces it with something closer to how a careful engineer thinks:

- **Outcomes, not a number.** For each idea, Bifrost takes the outside view first, as reference-class forecasting does: it reads the last year or so of research on how the idea works, what succeeded, what failed to replicate, and at what scale, to find a base rate. Then the inside view: what is particular to this machine, since a trick shown on the largest models may not hold on a local one. It writes three to five outcomes as a pre-mortem, from a clear win to a cost, gives each a probability range, and combines them by Monte Carlo simulation into an expected value with an uncertainty band.
- **Looking backward.** The same analysis runs on what was already built. A feature that is barely used, or that measurement shows changes nothing, becomes a proposal to remove it. "This did not work out" counts as a result. Safety controls are never candidates.
- **Probes before building.** Every bold idea already had to name the cheapest test that would prove it wrong, but nothing had ever run one. Now each analysis names the few assumptions its outcome turns on, and each gets a small experiment, minutes to an hour, with each outcome's prediction written down before it runs, as in a pre-registered study. The result then updates the outcome weights by Bayes' rule: outcomes that predicted it gain weight, and the rest lose it.

The first probe ran tonight. With every idea tied, the autopilot's next pick was an orchestrator to run helper agents in parallel, predicted to cut solving time by 30% or more. Its whole case rested on one untested assumption: that two model calls at once on this single GPU get more done than one after another. A quarter of an hour of measuring answered it. On short prompts, yes: 1.5 times as much. On prompts the size real agent work carries, no gain at all. The bigger half of the idea was never built.

| Layer | Parts | What happens there | What it calls |
|---|---|---|---|
| Agents | the executive, two helpers at a time, a review every 15 minutes | plans, calls tools, delegates, writes the answer from the ledger | the executive calls the helpers; both call the tools and gpt-oss-120b |
| Tools, checked in code | sandbox (no network), close reading (exact quotes), claim check (supported?), search and fetch (through SearXNG) | the only way the agents touch files, code or the web | qwen3.6-27b; search and fetch call the web |
| Records | results (reproduced), claims ledger (claim, exact quote, source, verdict), library (every page kept) | the sandbox fills the results, close reading and the claim check fill the ledger, search and fetch fill the library | |
| Models, on Ollama | gpt-oss-120b (executive and helpers, two slots), qwen3.6-27b (reading, checking, review) | do the thinking | |

*One research request inside the bifrost account: components and calls*

This is where the probe's answer lives. The executive and its helpers share one model and its two slots. A second slot helps while the other call is writing, or waiting on the web, but not while both are reading long prompts.

Looking back had its first test too. The dream re-proposed an idea I had ruled out the day before, because it could quietly edit the wrong part of a file. It slipped through because its earlier version had been dropped rather than rejected. I rejected it with the reason, so it can only come back with new evidence.

Five of these analyses run tonight, three on new ideas and two looking back. I have also given the dream thirteen ideas of my own to judge, built on Monte Carlo methods and Bayesian statistics. Among them: report the posterior probability that a change helps instead of a yes-or-no verdict, stop a measurement as soon as the answer is clear, and calibrate the analyses against what actually happened. My favorite is choosing what to build by Thompson sampling, a Bayesian approach to the multi-armed bandit: draw one plausible outcome for each idea, and build whichever draws highest. A bold idea with a wide range wins now and then, a safe one wins often, and one rule balances exploring against exploiting.

## What has not changed, and what is still unproven

The reasoning still happens on one Minisforum MS-S1 Max in my house, on open-weight models served by Ollama. A tool that lets Bifrost ask Claude for help at a hard step is built, but it is switched off, with a monthly budget of zero, until I decide what may leave the house. Bifrost still serves one person and still does research only, though it now emails me a daily digest, and only to addresses I allow. The software is still plain Python with no agent framework, but the runtime has grown from about 6,900 lines on November 10 to about 18,100.

The honest list of what is unproven is long. I still have not shown that Bifrost's answers beat the large commercial systems. No change the autopilot built has finished being measured yet. The first forecasts resolve in mid-December. The outcome analyses are a day old, and tonight's first runs will show whether they can even tell ideas apart.

Looking back over these three weeks, the changes that mattered most were not smarter models. They were honest instruments: pairs that cancel noise, checks on Claude's own claims, a forecast set the world grades, small experiments before big ones, and something watching the watcher. The autonomy came last, and it only makes sense because those instruments can tell it when it is wrong.

I still write the rules. Next time, I hope to report whether the forecasts held up, and whether thinking through outcomes picked better ideas than a score from 1 to 5.

## Sources

- [An introduction to Project Bifrost](introduction.md), the first article, November 10, 2026
- [AI solved one of math's hardest problems. Humanity learned nothing (so far)](https://www.npr.org/2026/09/22/nx-s1-5968588/openai-navier-stokes-problem-mathematicians-learn-little), NPR, September 22, 2026
- [Mathematical discoveries from program search with large language models](https://www.nature.com/articles/s41586-023-06924-6), Nature, 2023 (FunSearch and the 512 cap set)
- Everything else comes from Bifrost's own records: its decision log, evaluation runs, autopilot log and event log, as of November 29, 2026.

## Afterword, December 2026

What became of the open questions:

- **The autopilot** ran until December 11. It built and kept four changes. It held five more for me because they touched protected files. The only one whose comparison finished, a research diary, made no clear difference to the scores.
- **The five runs of the hard set** differed by more than luck. I was also changing Bifrost's code between them. The lesson is the same: one run couldn't show whether a change had helped.
- **The forecasts.** The first batch was thrown out on December 4, because about half of its questions were already settled, badly posed, or out of date. The next one that worked was asked on December 5. I paused the forecasts on December 8, and none has come due, so none has been graded.
- **The outcome analyses** never got past their first trial.
- **The cap set search** never got past 400. A crash lost its place, and a fault made it start over.
- **Models:** I choose them again, with Claude's help. Left to itself, Bifrost downloaded again some that I had just removed.
