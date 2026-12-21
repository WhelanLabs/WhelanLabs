# A Hitchhiker's Guide to Non-Mundane Programming

*In the Age of AI, the Questions Matter More Than the Answers.*

- **Main point:** AI is making answers cheap, so a programmer's value moves to working out the right question: what problem is really being solved, and what the design quietly assumes.
- **Status:** Speculation
- **Date:** 2025-11-29
- **Who did what:** An AI collaboration with me, John Whelan. First published on [Medium](https://medium.com/@johnwhelan_1060/a-hitchhikers-guide-to-non-mundane-programming-8a64455e49d2). Claude (Anthropic's AI model) drafted the afterword and the corrections it names. I reviewed the page.

There is a moment in *The Hitchhiker’s Guide to the Galaxy* that feels strangely relevant today. After seven and a half million years of computing, the supercomputer Deep Thought finally announces the answer to the greatest question of life, the universe, and everything. The answer, as everyone knows, is simply: 42.

But the real punchline is what comes after the reveal. Deep Thought informs the eager crowd that the answer is not very useful because no one actually knows what the question was. In other words, calculating the answer was the easy part. Understanding the problem was the hard part.

Here we are, decades later, looking at advanced AI systems that can produce answers instantly. These systems can generate code, documentation, explanations, tests, architectures, debugging strategies, and even entire project plans. The answers are appearing faster than we can type the prompts.

What most people have not yet internalized is the shift that follows. AI is taking over the work that can be patterned, repeated, or reduced to a clear set of steps. The real value, the work that remains deeply human, is the non-mundane layer. This is the work that deals with ambiguity and complexity and human context. It is the work of deciding what the code should even be doing in the first place.

Ask any experienced programmer to describe their most time-consuming tasks, and the list often includes writing boilerplate, translating requirements into data structures, creating CRUD endpoints, writing tests, performing repetitive migrations, and handling obvious bugs. These tasks are not trivial, but they are predictable. They can be described in a mechanical way. This is exactly why AI handles them so well. As Geoffrey Hinton [put it](https://www.entrepreneur.com/business-news/geoffrey-hinton-these-jobs-will-be-replaced-due-to-ai/493388), “for mundane intellectual labor, AI is just going to replace everybody,” and programming is no exception. The repetitive, pattern-driven parts of the job are already being eaten alive.

The better AI gets, the clearer it becomes that the value of a programmer is not in their typing speed or their recall of language trivia. Those mattered when human execution was the bottleneck. That bottleneck is gone.

The new bottleneck is thought.

Non-mundane programming begins where the patterns stop. It is the work of figuring out what problem is actually being solved, not the problem written on a ticket but the real constraint underneath. It is the moment when someone notices that a proposed solution depends on an assumption that is not true, or creates a silent scaling issue, or will collapse in six months, or solves one stakeholder’s need while quietly breaking another’s.

It is the moment when someone says, “Hold on, this design treats X as fixed, but X is almost certainly going to change.” Or, “This entire approach assumes the inputs are consistent, and they are not.” Or, “Yes, the AI generated code that looks correct, but the architecture is pointing in the wrong direction.”

These insights do not come from templates or pattern matching. They come from judgment.

The people who excel at this type of work tend to have certain habits. They are comfortable at the beginning of a project when nothing is clear yet. They like questions that do not have obvious answers. They enjoy peeling apart competing goals and tracing cause and effect across a system. They zoom from the macro picture to the micro detail without losing their place.

They walk into a messy situation and start organizing it without being asked. They say things like, “Here is what we know, here is what we do not know, and here is the real question we have to answer.” They notice constraints that no one has said out loud. They sense the hidden edges of a problem. They make tradeoffs intentionally rather than reluctantly. They understand that every decision has a cost, and that clean abstractions rarely survive their first encounter with reality.

They also tend to think in terms of mental models. Not in an academic way, but in a natural and cross-disciplinary way. They borrow ideas from economics, psychology, physics, design, biology, and any other field that helps them understand how complex systems behave. They read widely and think in patterns.

Someone like this does not just learn the “tragedy of the commons” as a sociology concept. They see how it appears in shared compute resources, rate limits, caches, queues, and even cross-team politics. They see Goodhart’s Law in engineering metrics that distort behavior. They see second-order effects in every proposed fix. These models become a form of intuition. They shape the way the programmer understands what will work, what will break, what is missing, and what matters.

This leads to a point that is often missed. Programmers who can think this way will be in elastic demand. When execution becomes cheap, good direction becomes valuable. AI turns thinkers into force multipliers, not anachronisms. People who can guide powerful tools do not become unnecessary. They become leveraged. They become the ones who can orchestrate multiple AI agents simultaneously, each performing code generation, testing, documentation, and experiments, all aligned with a unified understanding of what the system is supposed to do.

If you can do that, companies will not hire fewer of you. They will try to hire every one they can.

The path of preparation will change. Programmers will not need to memorize syntax or framework trivia. They will need to learn how to think. They will need to study systems design. They will need to work on end-to-end projects. They will need to understand incentives, ask good questions, break down ambiguous problems, read outside their field, and cultivate judgment.

The new generation of programmers will not prepare to be codewriters. They will prepare to be sense-makers. They will define the problem, notice the hidden constraint, and design the architecture that AI fills in.

Which brings us back to the Hitchhiker’s Guide metaphor.

We are building our own Deep Thought, a machine that gives us answers instantly. We are also becoming its complement, the entity that knows the context, determines the question, and understands the messy human world behind the prompt.

Future programming is not about typing code. It is about shaping a system, making decisions, and forming questions. It is more creative and more interesting than what it replaces.

The programmers who thrive will be the ones who move upstream into this non-mundane layer, where thought matters more than keystrokes. And the work in that layer will not be scarce. Quite the opposite.

Anyone who can think, reason, design, synthesize, and direct will find no shortage of opportunity. Because as the answers become cheap, the question becomes priceless.

## Afterword, December 2026

The wording of the quotation from Geoffrey Hinton was corrected.
