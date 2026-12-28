# John Whelan: projects and ideas

I'm John Whelan, a retired software architect. This is where I put what I'm working on and thinking about. It has two parts: [projects](#projects), which are technical and can be tested, and [John's Journal](#johns-journal), which is essays and stories.

## At a glance

- **Now:** building [Bifrost](projects/bifrost/README.md), a research system that runs on one computer at home and checks its quotes against their sources; exploring AI that thinks in thoughts instead of words ([Ginnungagap](projects/ginnungagap/README.md)); and finding out how well AI can fix bugs in open-source software ([Idunn](projects/idunn/README.md)).
- **Open source:** I contribute to [Apache Nutch](https://github.com/apache/nutch) (web crawler), [Apache Tika](https://github.com/apache/tika) (text and metadata extraction) and [Apache HugeGraph](https://github.com/apache/hugegraph) (graph database).
- **Languages and tools:** Java and Python, Claude Code, and open-weight AI models run locally with Ollama and llama.cpp on Linux.
- **Background:** software architecture, cloud, security and data exchange, from more than 30 years in enterprise software.
- **Get in touch:** [open an issue](https://github.com/WhelanLabs/WhelanLabs/issues), which anyone can read, or [write to me privately](https://docs.google.com/forms/d/e/1FAIpQLSdjomThww8eBisplPmFuMDELqS3XAa0d3LVrxzDIDQLsBR-Eg/viewform).

## About me

![A face I drew: a double circle with gaps in it, two oval eyes and a flat, slanted mouth](images/john.svg)

I spent more than 30 years in product data and product lifecycle management (PDM and PLM) software, the last 23 in Siemens Teamcenter R&D, where I worked my way up from developer to architect. Along the way I was lead architect for Teamcenter X, Siemens' SaaS PLM platform, led the R&D team that made it FedRAMP High-authorized, served as Teamcenter's Chief Information Security Engineer, and helped design much of the platform's data exchange, security and cloud architecture.

Since retiring early in 2025, I've turned my curiosity to how AI systems reason. The thread running through all of it: systems people can trust because their work can be checked.

Retirement suits me, but the right AI project, with the right people, could tempt me out of it. If you have one in mind, [write to me](https://docs.google.com/forms/d/e/1FAIpQLSdjomThww8eBisplPmFuMDELqS3XAa0d3LVrxzDIDQLsBR-Eg/viewform).

Away from the keyboard, you'll find me on the tennis court or the disc golf course, or fixing whatever in the house stopped working yesterday.

## What I'm interested in

- **Understanding AI.** How it works, how it reasons, what the research is finding, and what might come next.
- **Building with AI.** Putting it to work on real problems to find out what it can and can't do.
- **Where AI leads.** What it could mean for work, money, politics, and how people and machines get along.
- **Good problems of any kind.** Software, mathematics, puzzles, and ideas that don't have a home yet.

The projects and essays below are examples of these, not the whole list.

## Projects

### [Bifrost](projects/bifrost/README.md)

My research system, the project that kicked off the others, and the foundation for my work. You give it a hard question, and it plans the work, searches the web, reads, runs calculations, and writes an answer that says where each claim came from. The thinking is done by open-weight AI models on one computer at home. Ordinary code checks whether each quote is really in its source, and everything it does is logged. It can also look for ways to improve itself, though that part is paused for now.

- **[Bifrost's own page](projects/bifrost/README.md)**. How it works, what it is made of, what has been measured, and what hasn't been shown.
- **[Project Bifrost, three weeks on](projects/bifrost/three-weeks-on.md)**, November 29, 2026 (tested). How it began to change itself under rules I wrote, and what I learned about measuring honestly.
- **[An introduction to Project Bifrost](projects/bifrost/introduction.md)**, November 10, 2026 (tested). What it is and why I built it.

### [Ginnungagap](projects/ginnungagap/README.md)

Words are just shadows of the thoughts behind them, yet today's AI models are built to predict the next word. I'm looking for something richer: instead of a large language model, something like a large thought model, which thinks in its own internal terms and turns to words only at the end.

- **[Ginnungagap's own page](projects/ginnungagap/README.md)**. The idea in plain words, what a large thought model might be, what my tests have found so far, and what would count against it.
- **[Ginnungagap: Thinking in Thoughts, Not Words](projects/ginnungagap/thinking-in-thoughts.md)**, December 18, 2026 (idea). The full technical proposal.
- **[One word, many meanings: link them, don't merge them](projects/ginnungagap/one-word-many-meanings.md)** (idea). Why "bank" by a river and "bank" for loans should keep separate places in an AI's map of meanings.
- **[Keep competing ideas as separate points, not an average](projects/ginnungagap/separate-points.md)** (independently checked). A test in which an AI picked the right answer in nearly every puzzle when the possible places were put in its memory as separate points, and in few when they were averaged into one.
- **[Reading the thoughts of a model that was never asked about them](projects/ginnungagap/cup-game.md)** (independently checked). A test in which a short word list could read and change the hidden thoughts of one tiny AI model out of five, though the model had only ever been graded on its final answers.

### [Idunn](projects/idunn/README.md)

My project for fixing bugs with AI. Most software projects have a list of known problems that nobody has time to fix. I want to find out whether AI, with me deciding what goes out, can work through one from start to finish, and how the people who run the software react. I started with Apache Nutch, a web crawler, and have since added Apache HugeGraph, a graph database.

- **[Idunn's own page](projects/idunn/README.md)**. How a bug gets fixed, the rules I set, what I've learned, and where each fix stands.

### [Miscellany](projects/miscellany/README.md)

Puzzles, mathematics and other technical odds and ends.

## John's Journal

Essays and stories about economics, philosophy and the future. Each is the full text under its original date, and any later correction is named on its page. The [journal's own page](journal/README.md) says more about how they are made.

**[The Token Tax: Taxing Machine Labor at the Point of Inference](journal/token-tax.md)**, December 6, 2026 (version 2: December 23, 2026)

My proposal to tax the work AI does in data centers where it is done, by what that work sells for. It starts with a small local share for the towns that host them, part of it for the nearest homes, and later adds a federal credit so that states don't undercut one another on the tax. I work through what each side wants and where it could go wrong.

**[The Crossover: A History Written in 2046](journal/the-crossover.md)**, December 3, 2026 (fiction)

My story looks back from 2046 at how America lost the AI lead to China. It wasn't one decision, but a decade of treating AI as a problem to manage while China treated it as a project to finish.

**[Why Google Sold TPUs to Meta — and Why It Doesn’t Mean What You Think](journal/why-google-sold-tpus-to-meta.md)**, December 12, 2025

Google's own AI chips, called TPUs, are one of its rare advantages, so why let a competitor have them? I argue that the deal was meant to make the chips cheaper to build and easier for everyone to rent, not to turn Google into a chip seller.

**[A Hitchhiker's Guide to Non-Mundane Programming](journal/hitchhikers-guide-to-programming.md)**, November 29, 2025

In *The Hitchhiker's Guide to the Galaxy*, a computer finds that the answer is 42, but nobody knows what the question was. As AI makes answers cheap, I argue, a programmer's real work is finding the right question.

**[RoboTaxis Will Be Watching: The Driving Score That Ends Human Driving](journal/robotaxis.md)**, November 26, 2025

Robotaxis will see how every person around them drives. I follow the money: that record gets sold, insurance prices follow it, and people are slowly priced out of driving themselves.

**[Implementing Virtues: A Framework for Negotiated Moral Alignment in Symbiotic AI](journal/implementing-virtues.md)**, October 19, 2025

The follow-up to *From Rulebooks to Virtues*, on how that idea might work in practice. I sketch a system that turns virtues into rules, lets communities negotiate them, and then enforces and renews what they agreed.

**[From Rulebooks to Virtues: Designing Symbiotic AI](journal/from-rulebooks-to-virtues.md)**, October 13, 2025

Today's AI follows social rules written by a few people for everyone. I argue for starting from one principle instead, symbiosis, a relationship that is good for both people and AI, and letting the AI reason from there.

**[Whispers at Scale](journal/whispers-at-scale.md)**, October 13, 2025

Television once told everyone the same story; an AI talks to each of us alone. I look at how whoever trains it could shift public opinion through millions of private conversations, and what could guard against that.

**[The Wager: Consciousness Will Emerge from Shared Environments, Not Bigger Models](journal/the-wager.md)**, October 11, 2025

My bet on how machine consciousness might come about: not from bigger models, but from AI that manages a shared world where many agents interact, remember and adapt. It starts from Marvin Minsky's idea that a mind is a society of many small parts.

## About these pages

- **Project pages** say how far the work has been checked. *Idea* means a proposal that nothing here shows to be true. *Tested* means I built it and ran it, or ran an experiment, and nobody separate has checked the result. *Independently checked* means a reader that took no part went through it and its errors were corrected; so far that reader has been another AI model run, not a person or a journal.
- **Dates:** the pages for Bifrost, Ginnungagap and Idunn each have a timeline that says when I first wrote an idea down, when it was tested, and when it was published. The ideas often came before the pages did.
- **Journal pages** are opinion, prediction or fiction, and each says which. Some have a short afterword with what has changed since.
- **AI's part:** I work with AI. The ideas, the questions and the decisions are mine unless a page says otherwise. AI does much of the coding, the analysis and the drafting. I review every page before it goes up.
- **Reuse:** anyone, people or AI systems, may copy, quote or build on these pages if they credit me, John Whelan, and link to the page. The licence is [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0). Text quoted from others stays theirs. The drawing in *About me* is not included: it is my own design, and it stands in for my face.
- **Contact:** to write to me privately, use [this form](https://docs.google.com/forms/d/e/1FAIpQLSdjomThww8eBisplPmFuMDELqS3XAa0d3LVrxzDIDQLsBR-Eg/viewform). For a public conversation, open an issue on [this site's GitHub repository](https://github.com/WhelanLabs/WhelanLabs/issues). Anyone can read what you write there.
