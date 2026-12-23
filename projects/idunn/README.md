# Idunn: using AI to clear a backlog of bugs

Idunn is my project for fixing bugs with AI. Most software projects have a list of known problems that nobody has time to fix. I want to find out whether AI, with me deciding what goes out, can work through one of those lists from start to finish, and how the people who run the software react.

I started on December 12, 2026 with Apache Nutch, a web crawler, and have since added Apache HugeGraph, a graph database. Both are open-source projects at the Apache Software Foundation, looked after by volunteers.

## In short

- **The backlog:** when I started, Nutch had 64 open bugs that nobody was assigned to, the oldest from 2009.
- **How far it is on my side:** in the first four days, about 40 fixes were written, a few of them to documentation. Together they pass Nutch's full set of tests: 539 tests, no failures, 6 skipped (December 15).
- **How far it is on theirs:** seven fixes have been sent, six to Nutch and one to HugeGraph. Five of the Nutch fixes have been reviewed and merged, the first on December 21. Two of those five were on the list I started with. The other three fixed problems found and reported along the way, two of them in Nutch's own automatic checks. The other two fixes are open.
- **What I've learned so far:** writing the fixes is the quick part. Testing them takes longer, and the maintainers' time to review them is what is really scarce.
- **What I don't know yet:** whether a whole backlog can be finished this way.

This page describes the project as of December 23, 2026. The [timeline](#timeline) says when each step happened.

## How a bug gets fixed

1. **Understand it.** Claude Code, Anthropic's coding agent, reads the report and the code, and finds the cause.
2. **Make it happen.** The bug is reproduced on the current version. If it no longer happens, what the report needs is a note that says so, not a fix.
3. **Write a test.** It has to fail on the current code, so that it proves the bug is real.
4. **Fix it,** with as small a change as will do. Now the test has to pass.
5. **Run everything.** The project's own tests and checks run on my machine, for each fix alone and for all the fixes together.
6. **Check it separately.** Another AI reader that took no part looks for what is wrong with the fix and with what we say about it.
7. **Decide.** The change comes to me, with the text that goes with it. Nothing goes out without my go-ahead.
8. **Send it,** the way that project asks for: a comment on the bug report, then a pull request.
9. **Wait, and answer.** The project's volunteers decide what happens to it.

## My rules

- Nothing goes out without my go-ahead.
- Every pull request says that AI was used.
- Only a few go out at a time. A pile of finished fixes is no gift to the volunteers who have to read them.
- When the right behavior isn't clear, the project's maintainers decide. The AI writes down the choices and asks.

## What I've found so far

**A list of bugs isn't only bugs.** Nine of the reports on Nutch's list seem to need no fix at all. Two had already been fixed and never closed, and seven were about things that no longer exist, such as a server that has since been removed. Others need a decision from the maintainers before anyone can write a fix. Clearing a backlog means closing those too. The maintainers haven't been asked to close them yet.

**The quality looks excellent to me so far, and testing sets the pace.** A Nutch maintainer has approved and merged five of the fixes. The code is written very quickly. Proving that it is right takes longer.

**The AI brought up pacing by itself.** Without my prompting, it suggested holding back further requests until the maintainers had responded to the first ones, "so it doesn't look like we're claiming more than we can deliver." I didn't expect that.

**Independent checking still matters.** Re-running every result caught mistakes, including a wrong claim in one of the AI's own reports.

**The people may be the most interesting part.** The first replies on the bug reports have been friendly: two bugs were assigned to me, and a fix I offered was welcomed. Then, on December 21 and 22, five fixes were reviewed and merged.

## Where it stands

The seven fixes that have been sent, as of December 23, 2026:

| Project | What was wrong | Sent | Merged |
|---|---|---|---|
| Apache Nutch | [One of the project's code checks failed because of how the page-list generator handled lowercase text (NUTCH-3261)](https://github.com/apache/nutch/pull/1010) | Dec 23 | not yet |
| Apache Nutch | [An automatic quality check failed when only the core tests had been run (NUTCH-3259)](https://github.com/apache/nutch/pull/1008) | Dec 22 | Dec 22 |
| Apache Nutch | [The automatic tests reported success even when the build or a test had failed (NUTCH-3258)](https://github.com/apache/nutch/pull/1007) | Dec 22 | Dec 22 |
| Apache HugeGraph | [Two graph queries crashed when their starting point links to itself](https://github.com/apache/hugegraph/pull/3572) | Dec 20 | not yet |
| Apache Nutch | [The statistics reported a wrong maximum score when no score was positive (NUTCH-3254)](https://github.com/apache/nutch/pull/1005) | Dec 20 | Dec 21 |
| Apache Nutch | [The crawl-completion report skipped pages reached through plugins (NUTCH-3081)](https://github.com/apache/nutch/pull/1002) | Dec 15 | Dec 22 |
| Apache Nutch | [A settings file could not be loaded from some places, such as a folder with a space in its name (NUTCH-3117)](https://github.com/apache/nutch/pull/1001) | Dec 12 | Dec 22 |

The other fixes for Nutch are written and tested, and go out a few at a time.

## How it fits with my other work

[Bifrost](../bifrost/README.md), my research system, keeps the project guides and other pages read along the way. So far that is a small part. The work itself is done by Claude Code and by me.

## Timeline

Each row says when something happened, in US Central time. The dates of the fixes can be checked on the public pull requests above, where a late evening here can show as the next day. GitHub shows [when each row was added](https://github.com/WhelanLabs/WhelanLabs/commits/main/projects/idunn/README.md).

| Date | Kind | What |
|---|---|---|
| December 12, 2026 | Idea | **Let AI work through a whole backlog of bugs,** with me deciding what goes out. I started with Apache Nutch and sent the first fix the same day (NUTCH-3117). |
| December 15, 2026 | Result | About 40 fixes were written, and they passed Nutch's full set of tests together. The second fix was sent (NUTCH-3081). |
| December 20, 2026 | Sent | A third fix for Nutch (NUTCH-3254), and the first for Apache HugeGraph. |
| December 21, 2026 | Merged | The first fix became part of Nutch (NUTCH-3254). |
| December 21, 2026 | Published | This page, on GitHub. |
| December 22, 2026 | Merged | Four more: NUTCH-3117, NUTCH-3081, and two repairs to Nutch's own automatic checks, sent the same day (NUTCH-3258 and NUTCH-3259). |
| December 23, 2026 | Sent | A sixth fix for Nutch (NUTCH-3261). |

Idunn is the Norse goddess whose apples keep the gods young.
