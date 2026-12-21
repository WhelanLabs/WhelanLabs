# The Token Tax: Taxing Machine Labor at the Point of Inference

*A study in speculative economics: a roadmap from a local host fee to a full token tax.*

- **Main point:** The work AI does in data centers should be taxed where it is done, by what that work sells for, starting with a small local share for the towns that host them.
- **Status:** Speculation
- **Date:** 2026-12-06
- **Who did what:** An AI collaboration with me, John Whelan. The idea, the direction and the decisions are mine. Claude (Anthropic's AI model) wrote the text with me, found the sources, and updated the facts on December 21, 2026. No economist or tax lawyer has reviewed it. I reviewed the page.

The facts below carry their sources. The proposal and the predictions are opinion, and nothing here has been tested. Section 14 is a short invented story.

## In brief

- **What it is.** A tax on the work AI models do in data centers, measured by what that work sells for. Its rates would be similar to the taxes on a human worker doing the same work in the same place: a federal share like the employer's payroll tax, plus state and local shares like state and local taxes on wages.
- **Why.** Most tax revenue comes from human work, and AI is starting to do some of it. Meanwhile the towns that host data centers carry the noise, water and power costs, and many give up tax revenue to win the projects.
- **How it starts.** Small and local: a county share that pays host communities for those costs. State and federal shares follow only if and when they are needed.
- **What it changes.** Communities gain a reason to welcome data centers, companies get one published rule per county instead of deal-by-deal haggling, and building in the US is meant to stay the cheaper way to serve US customers.
- **What is left open.** The exact rates are left to legislation and negotiation. The paper offers a framework that lines up what each party wants; the numbers are for the people who will live with them.

## A note from the author

The current disputes over where data centers are built look to me like, at root, an economic problem of aligning incentives. Host communities, states, the federal government and AI companies each want something different, and today's rules set them against one another. This paper is my attempt, as an amateur, at a framework that lines those incentives up. I would be glad to see others attempt solutions of their own, because the worst outcome is having none.

## Abstract

We propose a roadmap to a token tax: a levy on the work AI models do in data centers when they answer requests (inference), assessed on the value of the tokens they process. In the end state, the token tax reaches machine labor at the moment the work is done, as payroll taxes reach human labor, while the property, sales, energy and income taxes a facility already pays stay in place, so a data center is taxed as capital and labor like any other business. The path there starts with a local layer and adds state and federal layers only as the problems they answer appear.

We treat this as speculative economics: a policy for a plausible near future, specified closely enough to argue about. What the debate lacks is a framework for aligning incentives, and that is what this paper offers. Host communities want noise, power and water problems solved, and revenue. States want industry. The federal government wants AI built in the US rather than in rival countries. AI companies want profitable sites, built fast. The token tax gives each a lever. Communities share in the work done on their land, at lower rates as a site grows. Federal credits reward building in the US and spreading across regions. Charges on heavy users of power and water fund credits for light users, so each facility pays what those resources are worth. Each phase stands on its own: if the later phases prove unnecessary, the first still pays host communities and builds the meters a later layer would need. The exact rates are left to legislation and the other parameters are illustrations, but the rates must stay low enough that the US remains the best place to build AI.

We set out the roadmap and how a state law would start it, the basic formula with a worked example, the jurisdiction and incidence questions, an illustrative revenue range, a comparison with other approaches that names where the roadmap is weaker, and the failure modes a working tax would have to survive.

## 1. Introduction

Modern tax systems collect most of their revenue at the moment people work. In 2024, 84 percent of US federal revenue came from individual income and payroll taxes, both levied mainly on labor income ([RAND, 2026](https://www.rand.org/pubs/research_reports/RRA4980-1.html)). If AI performs a growing share of that work, the base shrinks just as demand for public support rises.

The tax code also tilts the choice between a worker and a model. An employer pays 7.65 percent payroll tax on wages, and the model that replaces the worker pays nothing comparable. Its data center often pays less than an ordinary business: at least 38 states have offered data centers sales tax exemptions, though several began repealing, limiting or pausing them in 2026 ([Vanderbilt Policy Accelerator, 2026](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/412/2026/10/21184136/34-Ways-to-Tax-AI.pdf)).

This paper lays out a roadmap to a **token tax**: a levy on machine labor at the place and moment it is performed, structured like the taxes on a human worker at the same site. A token is the unit of text a model reads or writes, about three quarters of an English word ([TechTimes, 2026](https://www.techtimes.com/articles/324177/20260812/casars-ai-token-tax-would-end-payroll-subsidy-automation-fund-new-wpa.htm)). In the end state, a data center owes the federal government a share of the value of its work similar to the employer's payroll tax, plus state and county shares similar to state and local taxes on wages. Every other tax the facility already pays stays in place. The path there starts with the local layer alone and adds state and federal layers as their problems appear (Section 3). We treat a data center the way tax systems treat any business: as capital and labor. Its land, buildings and chips are capital, already reached by property and income taxes. Its work is labor, reached by payroll tax for its few human staff and by the token tax for its machine work.

### Speculative economics

We call the method speculative economics. Like speculative design, it builds an institution for a plausible future and specifies it closely enough to argue with. We hold ourselves to three rules:

1.  Every mechanism is specified down to a formula or an administrative step.
2.  Every mechanism is tested against the ways it would fail or be gamed.
3.  Every novel feature is anchored to a historical precedent that worked, or failed, in a known way.

The test is not whether the tax will be enacted. It is whether it would work if it were.

### What is new here

Token taxes are no longer hypothetical. A 2026 House bill, H.R. 10044, would levy an excise on foundation-model companies equal to 2 percent of the value of tokens they process, rising with unemployment ([Congress.gov](https://www.congress.gov/119/bills/hr10044/BILLS-119hr10044ih.pdf)). Bridgewater has proposed a 35 percent token tax to buy AI equity for citizens ([ASMN, 2026](https://asset-management-news.com/markets/bridgewater-35-percent-ai-token-tax-citizen-equity/)). H.R. 10044 taxes the **developer or seller**. Other proposals tax data center operators or their electricity, and one would share existing property tax with residents (Sections 6 and 12), but none we found gives the place where the work is done a share of that work's value. Some researchers argue for the opposite design, a token tax at the point of sale, because it would "capture value where AI is used rather than where models are hosted" ([Irwin, Wu and Barez, 2026](https://arxiv.org/abs/2603.04555)).

Our design differs in four ways:

- **Base.** We tax the value of the work: metered tokens, each at its posted price, so a half-price token carries half the tax. "Token tax" names the idea (Section 7).
- **Point of assessment.** We tax the data center where inference runs, giving states and counties a local base, much as severance taxes do for oil and coal.
- **The labor side of location.** We treat a facility's tokens as a workforce taxed where it works, as human workers are, so host communities share in the work done on their grid and their land (Section 5).
- **Sequence.** We start with the local layer, which answers costs host communities bear now, and add state and federal layers as their problems appear (Section 3).

Beyond these four, the incentive framework matters most, and it is what this paper offers; Section 12 compares it with other approaches, including where it is weaker. The exact rates are left to legislation and the other parameters to negotiation (Section 15); the argument is about which party holds which lever and what each lever rewards (Sections 2 to 4).

One tax, four levers. Each party gains when the others' goals are met:

| Party | Wants from a data center | What the token tax gives it |
|---|---|---|
| Local government | Noise, power and water problems solved; revenue | A share of every token made on its land, at lower rates as a site grows |
| State government | Industry, revenue, power and water | A state layer, regional resource pools, and a fair shot at hosting |
| Federal government | AI capacity in the US, not China | A uniform layer, and domestic credits allotted region by region |
| AI companies | Profitable facilities, built fast | One predictable rule, willing hosts, efficiency credits, and tax only on output |

Each lever pays off only when the others' goals are also met: hosts gain as sites grow, companies gain by spreading across regions, and the federal layer gains when capacity is built at home.

### How to read this paper

The paper serves two kinds of reader: anyone weighing whether the idea makes sense, and the economists, legislators and AI company leaders who would have to make it work. The table suggests where each should start.

| Reader | Start with | Then |
|---|---|---|
| General reader | Section 2 on what each party wants, and Section 3, the roadmap | Section 14, a short scenario set in 2035 |
| Legislator or staff | Section 3: the roadmap, its first steps, and how a state law would work | Section 10 on where the tax is owed and its legal limits; Section 15 on what is left to negotiate |
| Economist | Section 7 on the tax base and Section 8 on the formula and rates | Section 11 on incidence, cascading and revenue; Section 12 on how the roadmap compares |
| AI company leader | Section 2's "Why each party signs" and Section 4's "The US wins in AI" | Section 3's "Rate stability"; Section 8's worked example; Section 10 on who pays |

## 2. The framework: who wants what

The token tax is an incentive system first and a revenue source second: a well-written tax law raises money and shapes behavior at once, on purpose. Four parties want different things from a data center, and today their wants collide: communities block projects, states give revenue away to win them, and builders work through a patchwork of one-off deals. The token tax gives each party a lever that pays off when the others' goals are met. This section sets out what each party wants and why each would sign; Section 3 lays out the path from a local layer to the full stack, and Section 4 the levers that do the aligning.

### What each party wants

| Party | What it wants | What the token tax gives it | Behavior it rewards |
|---|---|---|---|
| Local government | Noise, power and water problems solved; local tax revenue | A local share of the value of the work done on its land, in place of open-ended tax breaks; noise standards it enforces | Hosting data centers, and saying yes early |
| State government | Industry and tax revenue; reliable power and water | A state layer, the regional water and grid pools it runs, and a fair shot at hosting, because each economic zone has its own allotment of federal credits | Siting in the state while sparing its water and grid |
| Federal government | Data centers built in the US, not in China; a stable base for people support | A uniform federal layer that domestic facilities can offset with credits, while imported inference pays in full | Building in the US, efficiently |
| AI companies | Profitable data centers, built quickly | One predictable rule in place of negotiated deals; communities that want facilities; lower local rates as a site grows; credits for efficiency and for spreading across regions; a tax due only when a facility produces | Efficient, growing sites in several willing regions |

One instrument can serve all four because AI differs from other industries in four ways. Its work can be metered exactly, token by token. It employs few people for its size, so wage-based local taxes miss it. It draws power and water at utility scale in one place. And its work can be routed anywhere in milliseconds while its buildings cannot move. A tax on metered work, owed where the work is done, fits those facts in a way that property, payroll and sales taxes do not.

The layers follow a long-standing rule of fiscal federalism, traced to Musgrave and Oates ([Breuillé and Duran-Vigneron, 2021](https://conference.nber.org/conf_papers/f178380/f178380.pdf)). Standard guidance assigns mobile tax bases to the highest level of government and leaves bases that stay put, such as real property and natural resources, to local governments, because competition for a mobile base can undermine the base itself ([Forum of Federations](https://www.forumfed.org/wp-content/uploads/2016/02/FiscalFederalismChapter3.pdf)). AI work can be routed anywhere in milliseconds, so its federal layer is uniform. The facility, its land and its draw on local power, water and roads cannot move, so the local layer is tied to the site. The work can still be routed away from a high local rate, which Section 10 takes up. The same literature also warns against several tiers taxing one base, because each ignores its effect on the others' revenue. The layers here do share one base, which is a cost of the design.

### Other parties at the table

The four parties above hold the main levers, but others decide whether a facility gets built and whether the politics hold. Each entry below is a starting point for negotiation, not a settled design. The principle behind every entry is the same: a payment should come in a form the party values and grow with the behavior the system needs, or it buys no alignment.

| Party | What it wants | Starting point for discussion |
|---|---|---|
| Residents and ratepayers | Affordable power, quiet, safe water | A share of local token revenue, in the form residents value most, that grows when the facility meets its noise, water and power commitments; the grid pool charges each facility for the upgrades it causes |
| Utilities and grid operators | Reliability, and new load that pays its way | A credit for facilities that cut load during grid emergencies, since much AI work can pause or shift |
| Workers, displaced and local | Income security, retraining, construction and technician jobs | Federal and state revenue for transition support; local credits tied to training and apprenticeships |
| School districts and other local taxing bodies | The revenue that property-tax breaks often take first | A defined share of the local layer |
| Energy producers | Long-term buyers for gas, renewable and nuclear power | The carbon pool steers demand toward cleaner supply; facilities near stranded gas, as in the West Texas case |
| Tribal nations | Sovereign tax authority and water rights | A tribal layer alongside the state and local layers |
| National security agencies | Guaranteed compute in a crisis | AI capacity kept on US soil by the federal carrot; if Congress takes part of the federal layer in tokens, a strategic compute reserve (Section 9) |
| US allies | Access to the US market without being treated as rivals | Mutual recognition: credit for facilities in countries that run a comparable token tax |
| Buyers of AI | Low, predictable prices | A rate that is small next to how fast AI prices fall, and one uniform federal layer |

For residents the form is open: cash, utility-bill credits, home efficiency upgrades or local services. What matters is the link. If the residents' share rises when the facility stays quiet, spares water and keeps the grid stable, neighbors gain when the facility behaves well and have a stake in holding it to account. Home efficiency upgrades do double duty, lowering household bills while freeing grid capacity. If energy is cheap relative to what a token sells for, a small slice of local token revenue can fund all of this, which goes to the heart of today's backlash.

"AI companies" also splits on closer look. Operators run the chips and pay the tax, model labs rent compute and see it passed through, and landlords lease the buildings; each would bargain differently.

Two commitments make the whole framework credible. Each facility's token, energy, water and credit figures are published, which lets residents and environmental groups see that the pools are fair. And the framework is reviewed on a fixed schedule, because AI changes faster than tax law; the largest long-run risk is inference moving onto phones and laptops, beyond the reach of a facility tax.

### Why each party signs

A framework aligns incentives only if every party does better inside it than outside. Mechanism design calls this the participation constraint, and the table runs it party by party. Where a party gives something up, the framework replaces it with a larger or steadier gain.

| Party | Gives up | Gets in return |
|---|---|---|
| Local government | Open-ended incentive deals and abatements | A share of the value of the work done on its land, growing as sites grow; resource problems priced and paid for |
| State government | Bidding wars fought with sales-tax exemptions | A state layer, regional water and grid pools, and a fair share of hosting through zone allotments |
| Federal government | Some federal revenue, through domestic credits | AI capacity built at home and a revenue base for people support |
| AI companies | A share of their output, and negotiated breaks | One predictable rule, communities that want them instead of blocking them, lower rates as sites grow, efficiency credits, and a tax due only when a facility produces |
| Residents and ratepayers | The leverage of opposing every project | A share of local revenue that grows when the facility behaves well, and power bills shielded from grid costs |
| Utilities and grid operators | Nothing they hold today | New load that pays for its upgrades and can step back in emergencies |
| Workers | Nothing they hold today | Transition support from the federal and state layers, and local training |
| School districts | Revenue lost to abatements today | A defined, published share of the local layer |
| Energy producers | Nothing they hold today | Steady local buyers, including for gas they would otherwise flare |
| Tribal nations | Nothing they hold today | Their own layer, on equal footing with states and localities |
| National security agencies | Nothing they hold today | More AI capacity on US soil |
| US allies | The effort of running a comparable token tax | Recognition and access to the US market |
| Buyers of AI | A small price increase | More domestic capacity, built faster and with fewer blocked projects |

Two parties pass the test only on conditions. AI companies sign if the tax stays small next to what they gain in speed and certainty, which is why the rates are tied to existing taxes on wages. Residents sign only if their share is visibly tied to how the facility behaves, which is why the published figures matter.

### Not a partisan idea

Token taxes have so far come mostly from Democrats, and H.R. 10044 went to Republican-led committees that, as of August 2026, had not indicated support ([TechTimes, 2026](https://www.techtimes.com/articles/324177/20260812/casars-ai-token-tax-would-end-payroll-subsidy-automation-fund-new-wpa.htm)). Democrats won both chambers in November 2026 ([Ballotpedia](https://ballotpedia.org/Election_results,_2026:_U.S._Congress)), so that may change; a bill that has not passed when this Congress ends in January 2027 has to be introduced again. But ending data center giveaways is not a one-party cause: in October 2026 Republican Senator Bernie Moreno introduced legislation to impose a 100 percent tax on any state or local incentive received by AI data centers of 100 megawatts or more ([Vanderbilt Policy Accelerator, 2026](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/412/2026/10/21184136/34-Ways-to-Tax-AI.pdf)). And the framework's balance of incentives gives conservatives much of what they want.

| Conservative goal | Where the framework delivers |
|---|---|
| Beat China and keep AI built in America | The federal carrot, a matching charge on imported inference, and an allied compute bloc |
| Produce more American energy, including gas | Gas burned at home under fair efficiency rules instead of flared or exported, as in the West Texas case |
| State and local control | The tax can start as a county option under state law, with no new federal tax; states and localities set their own layers and negotiate their zones |
| Lower taxes on work | Revenue that can fund cuts in taxes on workers, as Bridgewater suggests for AI tax revenue ([ASMN, 2026](https://asset-management-news.com/markets/bridgewater-35-percent-ai-token-tax-citizen-equity/)) |
| Market prices, not bureaucratic formulas | The base is each token's posted price |
| Light-touch environmental rules | Charges and credits that balance to zero, in place of prohibitions |
| Rural growth | Data centers in rural counties that pay their way locally |

Progressives get support for displaced workers, community benefits and resource pricing from the same framework. A design that each side can read as its own is what gives it a chance to pass.

## 3. The roadmap

The framework does not have to arrive whole. This section explains why the local incentive comes first, how the tax grows from a county layer to the full stack, how a state law would set it up, and how its rates stay stable.

### Fix the local incentive first

In most places the local incentive still runs backwards. Communities attract data centers by giving up revenue, then carry the costs with few jobs to show for it, and backlash follows. In November 2026 voters in Defiance, Ohio, banned data centers over 25 megawatts, with 65 percent in favor ([Statehouse News Bureau, 2026](https://www.statenews.org/section/the-ohio-newsroom/2026-11-10/heres-how-every-data-center-related-ballot-measure-fared-in-ohio)), and a statewide group has been seeking a constitutional amendment to do the same across Ohio ([Reuters via US News, 2026](https://www.usnews.com/news/politics/articles/2026-09-19/democrats-try-to-ride-data-center-backlash-to-election-victory-in-rural-us-midwest)).

The pattern is national: \$64 billion of US data center projects were blocked or delayed by local opposition between May 2024 and March 2025 ([Data Center Watch](https://www.datacenterwatch.org/report)), and at least 75 projects worth \$130 billion in the first three months of 2026 alone ([TechTimes, July 2026](https://www.techtimes.com/articles/320963/20260719/palm-beach-rejects-600-mw-ai-campus-forcing-investors-rethink-sunbelt-bet.htm)).

The bargain has started to shift. In 2026 several states repealed, limited or paused data center tax breaks, including executive pauses in Ohio and Illinois ([Leddy, 2026](https://tax.thomsonreuters.com/news/multistate-monitor-states-diverge-on-data-center-tax-incentives/)), and the largest companies began offering hosts more: Google, for one, said it will pay full real property taxes on the land and buildings at its new campuses ([Levy and Huamani, 2026](https://www.clickorlando.com/news/politics/2026/10/21/facing-pushback-on-data-centers-tech-giants-are-promising-hosts-more-money-and-fewer-secrets/)). These steps recover costs or end giveaways; none gives a community a share that grows with the work done on its land.

The local share of the token tax turns this around. The community is paid for the work done on its land, so hosting becomes something to compete for rather than resist. Communities that say yes early gain the most: they build a local ecosystem of trained technicians, suppliers, power and fiber.

Among communities, the aim is not to favor one town over another but to make every willing community a good place to build. Changing the local incentive is the easiest reform and the one the rest depends on: once localities want facilities, the state and federal layers work as designed.

### Grow as you go

The tax begins as a local layer that pays host communities for costs they bear now. The table shows what each later phase adds, who enacts it and what might trigger it.

| Phase | Problem it answers | What is added | Enacted by | Next phase when |
|---|---|---|---|---|
| 1\. Local | Noise, water and grid strain at the site, and a property-tax base that shrinks as servers depreciate | A county layer on the value of work done at the site, with the scale schedule; counties opt in and set rates under a state cap | A state enabling law, then county or city councils | Resource strain crosses county lines, and many counties use the layer |
| 2\. State | Water and grid strain across a watershed or grid region | A state layer, the water and peak-demand pools, and state collection of the local layers | State legislatures | Several states run layers, and AI's effect on jobs and the payroll base shows in national data |
| 3\. Federal | Lost payroll revenue, displaced workers, competition with China, and concentration in a few places | The federal layer, the electricity and carbon pools, zone allotments of credits, and the import charge | Congress | No further phase; rates are reviewed every few years against the labor share of income |

The triggers are examples; when each phase begins is for legislatures to settle (Section 15).

The first phase needs no forecast about jobs. It answers costs a data center puts on its neighbors today.

A local share that grows with the work turns neighbors into hosts, and it makes a token tax familiar before anyone proposes a federal one. The first-phase rate is set by what the host community needs, not by payroll; the payroll-tax anchor belongs to the federal layer, which comes last. The reference rates in Section 8 describe the full stack, once all three phases are in place.

Each later phase is easier to administer than the first, because the meters, posted-price reports and tax returns already exist.

Stopping early is a feature, not a failure. If the federal layer proves unnecessary, the first phase still pays host communities and builds the meters, prices and returns a later layer would need. The real risk is the reverse: displacement arrives and the later phases do not, or Congress preempts local token taxes first (Section 10).

### First steps

A state that wanted to start could do so in five steps:

1.  A uniform-law body or a group of states drafts a model enabling act, so every state's law shares one base (metered tokens at posted prices), one set of definitions, one quarterly return, a cap on local rates and dates for review.
2.  A state enacts it, and host counties opt in and set their rates under the cap.
3.  Operators file a quarterly return for each facility, and the state collects the local layers and passes them to the counties, as many states already do for local sales taxes.
4.  Once a watershed or grid region has enough facilities to balance, the state opens its water and peak-demand pools.
5.  At each review date, the legislature decides from the published figures whether the next phase is needed.

### How a state law would work

A state law sets the rules, each county its rate, and each site its conditions.

| Decided by | What it fixes | Why there |
|---|---|---|
| State enabling law | The base (metered tokens at posted prices), definitions, the quarterly return, state collection, the maximum local rate, the shape of the scale schedule, and review dates | One set of rules across the state, with the worst case known in advance |
| County ordinance | Whether to opt in, and its rate up to the cap | Local choice, public and the same for every facility in the county |
| Host agreement, site by site | Noise limits, water commitments, the form of the residents' share, local training, and any time-limited development break | The local issues, negotiated in the open and published |

The rate is set by public ordinance, not bargained deal by deal. Deal-by-deal rates would bring back the one-off bargains the framework is meant to end, with towns bidding against each other in private. A public schedule lets a company know the tax before it picks a site; counties still compete, but openly and only up to the cap, which limits that competition until the federal phase rebalances the country.

### Rate stability

A data center is a long-lived investment, so its tax must be predictable for years. Five rules provide that:

1.  **A rate locked at the start of operations.** A facility's local rate is fixed for a set term, such as 10 to 15 years. A county can change its rate for new facilities but cannot raise it on existing ones during the term, much as property-tax abatement agreements run for fixed terms today.
2.  **A cap in state law.** Only the legislature can move it, so even an unlocked rate has a known ceiling.
3.  **Changes on fixed dates, with long notice.** Sales taxes already work this way: West Virginia lets local rate changes take effect only on the first day of a calendar quarter after at least 60 days' notice to sellers ([W. Va. Code § 11-15B-35](https://code.wvlegislature.gov/11-15B-35/)). A token tax needs a longer notice period, closer to a year or two.
4.  **A base that adjusts itself.** Because the tax is a share of what the work sells for, the tax per token falls as prices fall, with no rate change. An operator can model it as a fixed percentage of the value of its work at a site.
5.  **The end state published up front.** The larger uncertainty is whether state and federal layers arrive later. Publishing the full stack now, with new layers applying only going forward and with long lead times, lets companies plan to a known ceiling. A local lock does not protect against a later federal layer. A standby federal layer, enacted at zero and switched on by preset triggers, would let Congress act quickly without surprising anyone.

Locks trade flexibility for predictability. They protect investors and give both sides a known rate, but they freeze mistakes for the length of the term. The resource charges stay flexible: they adjust each period while netting to zero across the pool, so a facility can estimate them from its own efficiency.

## 4. The levers

A few levers do the aligning: a lower local rate as a site grows, federal credits that spread capacity across regions and keep it in the US, and charges and credits that price power, water and carbon. This section describes each, uses West Texas gas as a worked case, and ends with the rule for development breaks.

### Rewarding scale at each site

Data centers get cheaper to run as they grow, because power, cooling, fiber and staff are shared across more capacity. The local layer should reward that. Each added block of capacity at a site pays a lower local rate than the block before, so a company that expands where it already operates pays less per token on the expansion. Where tax credits for low earners phase out as income rises, this one phases in as a site grows. The community still gains from every block, since a lower rate on more work is still more revenue.

### Balancing across the country

Rewarding scale at each site, on its own, would pull capacity into a few places with the cheapest power and the friendliest rules. The federal layer pushes back with regional allotments. The country is divided into economic zones, and each zone receives a fixed allotment of federal credits: the discounts on the federal layer that reward domestic building. Localities keep pushing for more capacity, and within a zone the scale incentive keeps working. Once a zone has awarded its allotment, further growth there pays the full federal layer, and the next facility looks to a zone that still has credits to give.

Federal housing tax credits already work this way: each state receives an annual allocation of credit authority based on its population, and developers compete for awards through state housing finance agencies ([Low-Income Housing Tax Credit overview](https://en.wikipedia.org/wiki/Low-Income_Housing_Tax_Credit)). How the zones are drawn and how large each allotment is are for federal, state and local governments to negotiate.

The result is several concentrated hubs, each with the tax revenue that concentration brings, rather than one place winning at the expense of the rest. A company that builds everything in Texas soon exhausts Texas's allotment; one that builds in Texas, Ohio, Arizona and Pennsylvania draws on four. The hubs are big enough to capture economies of scale, and spread widely enough that one regional grid failure or drought cannot take out the country's capacity.

### A federal carrot for building in the US

The federal government wants AI capacity built at home rather than in rival countries such as China, and the federal layer can pull it home without a ban. The layer applies to all AI work done in the US, whoever buys it, and a matching charge applies to inference sold to US users from facilities abroad. A domestic facility can draw on its zone's allotment of federal credits and earn credits in the national resource pools below. A foreign facility pays the full federal layer, collected from the provider that sells to US customers, and earns no credits, unless its home country runs a comparable token tax.

The aim is that serving the US market from US soil is the cheaper option. A foreign facility pays no state or local layer, so that holds only while the federal credits are worth more than those layers cost. Treating foreign and domestic services differently raises trade-law questions, which we leave for legal review (Section 15).

### The US wins in AI, and AI wins in the US

The framework has to keep the US the best place to build AI. A technology lead fades if it is overtaxed, so the rates must stay low enough that building at home beats building abroad. They must also sit alongside export rules that keep frontier capacity out of rivals' hands, and the two have to be balanced. Four design choices push in that direction without weakening the other incentives.

- **Exported work pays like labor; imported work matches.** Tokens worked in the US pay the federal layer whoever buys them, just as wages for work sold abroad still pay payroll tax. The layer helps fund the courts, grid and security that make the US a good place to run AI. The matching charge on imported inference, described above, means that, for US customers, building at home never carries the heavier federal tax.
- **Front-loaded zone allotments.** Each zone's federal credits are largest in the early build-out years and taper as capacity matures, so the incentive is strongest while the lead matters most.
- **A small-company allowance.** The first block of each company's work each year, by value, goes untaxed, like a standard deduction, so startups can compete with incumbents and the US ecosystem stays broad.
- **One return for every government.** Once the federal layer exists, each operator files a single national return that reports each facility, and the revenue is split by site among the federal, state, local and tribal layers, so compliance stays cheap and no company faces a patchwork of filings.

### Pricing power, water and carbon

Each facility pays for the electricity, water and other resources it uses at their full value to the public, through charges and credits that balance to zero. A facility that uses more of a resource per dollar of work than the average pays a charge; one that uses less receives an equal credit. The adjustments raise no net revenue for any government. They exist only to give each resource its true price.

EPA's ENERGY STAR program already ranks data centers on a 1-to-100 scale built on power usage effectiveness: total facility energy divided by IT energy ([EPA, 2018](https://www.energystar.gov/sites/default/files/tools/Data_Center_August_2018_EN_508.pdf)). The industry measures water the same way, as liters per kilowatt-hour of IT energy ([Wikipedia](https://en.wikipedia.org/wiki/Water_usage_effectiveness)). Both ratios measure overhead, not work: a facility with excellent cooling and outdated chips can score well. We measure use per dollar of work instead.

Readers can skip the formula: the water example below shows how it works. For each resource r, u is a facility's use per thousand dollars of work and v is the resource's value: what one more unit costs the public, minus what the facility already pays for it. With V counted in thousands of dollars of work, the adjustment and the pool average are:

```math
A_{f,t} = V_{f,t} \sum_{r} v_r \left( u_{r,f} - \bar{u}_r \right), \qquad \bar{u}_r = \frac{\sum_{g} V_{g,t} \, u_{r,g}}{\sum_{g} V_{g,t}}
```

Because the average is weighted by the value of work across the pool, charges and credits sum to exactly zero each period. France's bonus-malus for new cars, a fee-and-rebate system begun in 2008, shows why both features matter ([ICCT](https://theicct.org/practical-lessons-in-vehicle-efficiency-policy-the-10-year-evolution-of-frances-co2-based-bonus-malus-feebate-system/)). At first it paid out far more in rebates than the government had projected, and its steps led carmakers to design vehicles that tested just below each one. A pivot recomputed every period keeps the pool balanced, and a continuous price leaves no step to game.

| Resource | Measured as | Pool that balances | Value set by |
|---|---|---|---|
| Electricity | Kilowatt-hours per \$1,000 of work | National | EPA, including grid costs shifted to other ratepayers |
| Water | Liters per \$1,000 of work | Each watershed or state | The water authority: affordable on average, high enough at the margin that saving water pays |
| Peak grid demand | Power drawn during grid peak hours, per \$1,000 of work | Each grid region | The grid operator's capacity value |
| Carbon | Emissions from the facility's power supply, per \$1,000 of work | National | EPA; gas that would otherwise be flared counts as carbon-free during a development period that phases out |
| Waste heat reused | Heat delivered to nearby buildings or industry | Credit within the electricity pool | The fuel it displaces |

Noise is handled differently. It is a nuisance at one site rather than a use per unit of work, so it belongs in permit standards and fines that the county sets and enforces. A pool also needs enough facilities to balance, since a county with one data center would always net to zero. That is why water pools cover a watershed or state, and the electricity and carbon pools are national.

In the illustrative water pool below, water is valued at \$2 per cubic meter above its tariff:

| Facility | Work a month (millions of dollars) | Water use (liters per \$1,000 of work) | Difference from pool average | Adjustment a month |
|---|---|---|---|---|
| A | 10 | 100 | −425 | \$8,500 credit |
| B | 20 | 400 | −125 | \$5,000 credit |
| C | 10 | 1,200 | +675 | \$13,500 charge |
| **Pool** | **40** | **525 average** |  | **\$0** |

The adjustments are small next to the tax when resources cost little relative to what a token sells for. That is intended: each resource carries its value and no more, and the price acts where operators choose cooling systems, power contracts and sites.

Measuring the work, not the power, also fixes the flaw in an electricity tax. If a facility's power use falls while its work rises, an electricity tax falls with it, and the public collects less for more work. Here the token tax tracks the work, and the efficiency gain arrives as a credit. Energy and water figures come from utility and water meters, the same meters auditors use to check token returns (Section 8).

### Pricing water: affordable, but worth saving

Water should stay affordable, yet cost enough that saving it pays. The balanced design delivers both. A facility at the pool average pays no net charge, so the average facility's water bill stays at its ordinary tariff. The value v sets only the spread around that average, so it can be high enough that a wasteful facility's charge exceeds the cost of better cooling.

A practical rule is to set v at the price per cubic meter at which the cheapest available water-saving upgrade in the watershed pays for itself. Any facility above the average then finds the upgrade cheaper than the charge, while households and other water users see no change, because the charges and credits stay inside the data center pool.

### The case of West Texas gas

West Texas shows why resource rules should work as a game with fair scoring rather than as a prohibition. The Permian Basin has often produced more gas than its pipelines could carry away, and producers flare what they cannot move or sell. When the pipelines fill, gas at the Waha hub, the region's trading point, sells for less than nothing. Prices there were below zero on 42 percent of trading days in 2024, by Natural Gas Intelligence data reported by EIA ([EIA, 2025](https://www.eia.gov/todayinenergy/detail.php?id=64445)), and for a record 78 days in a row in spring 2026 ([Pipeline & Gas Journal, 2026](https://pgjonline.com/news/2026/may/waha-gas-prices-hit-16-week-high-as-permian-pipeline-constraints-ease)). Texas taxes gas production at 7.5 percent of market value but taxes gas lawfully vented or flared at zero ([Texas Comptroller](https://comptroller.texas.gov/taxes/natural-gas/)). A flare raises no revenue, does no work and answers to no efficiency rule. Texas already points the other way in one respect: it also zero-rates gas that would otherwise be flared when it is consumed within 1,000 feet of the well, with the Railroad Commission certifying the claim.

Prohibitive federal rules on gas-fired data centers would not keep that gas in the ground. Texas would flare it or sell it to be burned elsewhere, and the infrastructure, the local revenue and the environmental control would leave with it; if the gas is exported, so is the say over how efficiently it is burned. Turning the gas into tokens near the wellhead keeps all three. The county collects its local layer, the state collects its layer on top of any severance tax, and the facility's power and carbon use are scored against the national pools.

Developers are already moving. In December 2026, Diamondback Energy, Vistra and Helix announced plans for a West Texas AI data center on about 2,000 acres, fueled by gas from Diamondback's own Permian wells ([World Oil, 2026](https://worldoil.com/news/2026/12/2/diamondback-vistra-helix-to-power-west-texas-ai-data-center-with-permian-gas/)). Under the token tax, a facility like this pays into the carbon pool if it emits more per dollar of work than the national average, and earns credits for efficient turbines, for reused waste heat, and for gas certified as otherwise flared, as Texas already certifies for its own exemption.

Starting now matters. The first facilities build the pipelines, transmission, water systems and workforce that make a region a lasting AI hub, and the rules they grow up under become the region's norms. A token tax in place before that build-out sets fair rules on energy efficiency from the start, instead of trying to retrofit them later or ceding them to whoever burns the exported gas.

### Capital, labor and development breaks

The token tax completes the tax picture of a data center rather than replacing it. As Section 1 set out, property and income taxes already reach its capital, and payroll and token taxes reach its labor. Tax breaks have a place on both bases as development policy, provided each one is visible, tied to one base and set to expire.

The flared-gas treatment above is such a break. It makes sense while Permian gas is stranded and makes none once pipelines and local demand catch up, so it should shrink as those conditions pass. Its length and pace are for negotiation; what matters is that the law labels it as a break and gives it an end.

The same rule applies to the breaks communities negotiate today. A sales-tax exemption or property abatement on the capital side can stay if it is published, time-limited and weighed against the local token revenue it helps attract. What the token tax ends is the open-ended, deal-by-deal giveaway that leaves the labor side of the facility untaxed.

## 5. The labor side of location

Data center policy counts the people a facility employs and ignores the work it does. We treat a facility's tokens as a workforce that works in the host community and, like any workforce, pays for the place where it works.

### Places tax workers where they work

Local governments have long taxed labor at the workplace. In 2006, 566 Ohio municipalities taxed the wages of residents and of nonresidents working within their limits, at rates from 0.30 to 3 percent, with employers withholding the tax and remitting it monthly ([Ohio Department of Taxation](https://dam.assets.ohio.gov/image/upload/tax.ohio.gov/communications/publications/brief_summaries/2009_brief_summary/municipal_income_tax.pdf)). The logic is the benefit principle: people who work in a place use its roads, water, police and fire service, and help pay for them.

### Data centers escape the labor side

A data center's human workforce is small. Large projects often promise only dozens to a few hundred permanent workers, and their construction jobs are temporary ([Brookings, 2026](https://www.brookings.edu/articles/new-evidence-on-data-center-employment-effects/)). Its machine workforce is enormous, and it pays no wage tax anywhere.

Incentive deals are judged on those few human jobs, and states have given revenue away to win them. Ohio forwent more than \$2 billion in sales tax through data center incentives in 2024 and 2025, and by September 2026, 71 percent of Ohioans supported a temporary ban on new construction ([Reuters via US News, 2026](https://www.usnews.com/news/politics/articles/2026-09-19/democrats-try-to-ride-data-center-backlash-to-election-victory-in-rural-us-midwest)). Ohio's governor has paused the state's sales tax exemption for new data center projects ([Leddy, 2026](https://tax.thomsonreuters.com/news/multistate-monitor-states-diverge-on-data-center-tax-incentives/)).

### Two workplaces in one county

The comparison below is illustrative. The office park has 2,000 workers averaging \$80,000 a year. The data center is the facility from Section 8's worked example, with 50 staff on the same average pay. Both pay the same local rate, 2 percent here only for illustration, on wages and on the value of the data center's work.

|                        | Office park          | Data center                  |
|------------------------|----------------------|------------------------------|
| People employed        | 2,000                | 50                           |
| Local wage tax at 2%   | \$3.2 million a year | \$80,000 a year              |
| Machine work performed | None                 | \$48 million of work a month |
| Local token tax at 2%  | None                 | \$11.5 million a year        |

Leaving property tax aside on both sides, a data center taxed only on its people contributes 2.5 percent of what the office park does. Taxed on its work as well, it contributes more than three times as much.

### Taxed for their environment

Token workers draw on their surroundings as human workers do. They use the grid, water for cooling, land and roads, and they pass noise and grid costs to their neighbors. The local layer of the token tax is a charge for that environment, and its revenue goes to local development: roads, schools, the grid and the water system. Section 4's charges and credits price the power and water each facility uses at their full value.

Rep. Andrea Salinas's H.R. 10102 moves in this direction with a 1-cent-per-kilowatt-hour excise on electricity used by data centers over 1 megawatt, split evenly among federal funds for public lands, housing, highways, hazardous-waste cleanup and energy loan guarantees ([Congress.gov](https://www.congress.gov/119/bills/hr10102/BILLS-119hr10102ih.pdf)). A token tax charges the work rather than the electricity, so the community's revenue tracks what is done there and does not shrink as chips become more efficient.

A community that collects tax from its machine workforce has a reason to host one. Facilities would then compete for sites the way employers do: by what they bring, not by what they are excused from paying.

## 6. Background

The token tax draws on three literatures: the case that tax codes favor automation, the 2026 wave of AI tax proposals, and older taxes paid in labor, in kind or where a resource leaves the ground.

### The automation bias in the tax code

Acemoglu, Manera and Restrepo find that the US tax system favors capital over labor and has done so more in recent years, which has pushed automation past its efficient level ([NBER, 2020](https://www.nber.org/papers/w27052)). Firms therefore automate some tasks that workers would do at lower social cost. Rep. Greg Casar puts the same point plainly: replacing a worker saves payroll tax, which is "functionally a tax break" ([TechTimes, 2026](https://www.techtimes.com/articles/324177/20260812/casars-ai-token-tax-would-end-payroll-subsidy-automation-fund-new-wpa.htm)).

The fiscal stakes are large. Korinek and Lockwood, citing congressional data, note that about three quarters of federal tax revenue comes from labor ([Korinek and Lockwood, 2026](https://www.brookings.edu/articles/future-tax-policy-a-public-finance-framework-for-the-age-of-ai/)). RAND finds that corporate rates would need to roughly double to match labor tax rates, and that cheap AI could shrink corporate profits through deflation ([RAND, 2026](https://www.rand.org/pubs/research_reports/RRA4980-1.html)).

Korinek and Lockwood also set the main objection this paper must answer. They support token taxes on final consumers but warn that taxing compute or business-to-business tokens would cascade through production and discourage data center investment. Section 11 takes this up directly.

### Token and AI tax proposals in 2026

| Proposal | Base | Rate | Who pays | Paid in |
|---|---|---|---|---|
| [H.R. 10044](https://www.congress.gov/119/bills/hr10044/BILLS-119hr10044ih.pdf), AI Tax and Work Protection Act (Aug 2026) | Fair market value of tokens processed, or AI revenue if higher | 2% of token value or 3% of revenue, rising when U-4 unemployment tops 5% | Foundation-model developers and sellers | Cash, to a federal trust fund |
| [Wyden draft](https://www.finance.senate.gov/wp-content/uploads/2026/10/102326_data_center_tax_package_one-pager__technical_summary.pdf), Senate Finance Democratic staff (Aug 2026; discussion draft Oct 2026) | Gross receipts from services provided by US data centers, with an imputed amount for the largest companies | A "low single-digit rate" in August ([Vanderbilt](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/412/2026/10/21184136/34-Ways-to-Tax-AI.pdf)); left open in the draft | Data center operators | Cash, with displaced workers a stated priority |
| [H.R. 10102](https://tax.thomsonreuters.com/news/experts-unpack-proliferating-ai-tax-proposals/), Data Center Community Reinvestment Act (Aug 2026) | Electricity used by data centers over 1 MW | 1 cent per kWh | Data center operators | Cash, for five federal funds |
| [Tax AI Data Centers Act](https://www.warren.senate.gov/newsroom/press-releases/warren-blunt-rochester-schneider-introduce-bill-to-tax-ai-data-centers/), Warren, Blunt Rochester and Schneider (Dec 2026) | Electricity used by AI data centers of 20 MW or more | 10 cents per kWh; 20 cents above 500 MW | Large AI data centers | Cash; its sponsors name workers and families |
| [Bridgewater](https://asset-management-news.com/markets/bridgewater-35-percent-ai-token-tax-citizen-equity/) policy paper (Oct 2026) | AI usage | 35% | Not specified in coverage | Cash, used to buy AI equity for citizens |
| [Korinek and Lockwood](https://www.brookings.edu/articles/future-tax-policy-a-public-finance-framework-for-the-age-of-ai/) (Jan 2026) | Tokens sold to final users; business purchases exempt | Not set | Final consumers | Cash |
| [Tax Policy Center](https://taxpolicycenter.org/briefs/taxing-artificial-intelligence) usage tax | Tokens a model processes or produces | Not set | Consumers | Cash |
| [Bores AI Dividend](https://www.alexbores.nyc/files/Bores-Dividend_Policy.pdf) | AI usage measured in tokens, one of three funding options | "Modest" | Not specified | Cash, funding a contingent dividend |
| Capital and profit tax reform, Brookings, ITEP and Tax Foundation authors (Aug 2026) | Capital gains, corporate profits and depreciation rules, not AI alone | Not set | Owners and corporations | Cash |
| **This paper** | Tokens processed, each at its posted price | Similar to taxes on wages, in federal, state and local layers | The inference operator at the data center | Cash, with an option to take part in tokens |

Wyden's draft taxes what data centers earn; H.R. 10102 and the Tax AI Data Centers Act tax the electricity they use. H.R. 10044 taxes tokens, reaches a developer's internal use when that use cuts its workforce, and exempts research by governments, universities, federal research centers and charities. The table is not complete: Senator Mark Kelly has a bill to tax AI-generated content by the gigabyte, and Senator Ruben Gallego has proposed a 10 percent tax on data center receipts ([Vanderbilt Policy Accelerator, 2026](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/412/2026/10/21184136/34-Ways-to-Tax-AI.pdf)). Every proposal collects cash; this paper adds an option to take part in tokens. Section 12 compares these approaches with this paper's roadmap.

### Older precedents

Nineteenth-century American road taxes are the closest precedent for paying a tax in tokens. Oregon assessed most men aged 21 to 50 two days of road work a year, and "any one may pay two dollars to the supervisor in lieu of any such day's work" ([The Chinese Tax Cases, 14 F. 338, C.C.D. Or. 1882](https://law.resource.org/pub/us/case/reporter/F/0014/0014.f.0338.pdf)). That is a labor tax payable in labor or in cash at a fixed conversion rate, which is the structure of the token option in Section 9.

The federal oil and gas Royalty-in-Kind program is the cautionary precedent. Interior accepted "oil and natural gas from producers in lieu of cash royalties" until it announced the program's end in 2009 ([US Department of the Interior, 2009](https://www.doi.gov/news/pressreleases/Salazar-Ends-Controversial-Royalty-in-Kind-Program)). The stated reasons were that it involved government too deeply in commodity markets and, per GAO, might not ensure a fair return. Any in-kind token tax must solve valuation and disposal better than that program did.

Severance taxes supply the geography. States tax oil, gas and coal where they leave the ground, some by volume, per barrel or per ton, and others by value, as Texas does. We treat a data center as a site where machine labor is extracted, and tax it there.

## 7. The tax base: what counts as a token

Providers already meter tokens for billing, which makes them tempting to tax. But a raw count treats very different amounts of work as equal, so we tax **the value of the work**: each token counted at its posted price, so a half-price token carries half the tax.

### Why a raw count fails

- **Model size.** Generating a token takes roughly two operations per active model parameter ([Kaplan et al., 2020](https://arxiv.org/abs/2001.08361)). A token from a model with 1 trillion active parameters costs about 100 times the compute of one from a 10-billion-parameter model. List prices show the spread: one provider's main models were priced from \$0.50 to \$40 per million output tokens in December 2026 ([Anthropic, 2026](https://platform.claude.com/docs/en/about-claude/pricing)).
- **Active versus total parameters.** Mixture-of-experts models use only part of their weights per token. DeepSeek-V3 has 671 billion parameters but activates 37 billion for each token ([DeepSeek-AI, 2024](https://arxiv.org/abs/2412.19437)).
- **Input, output and cache.** Reading a prompt is cheaper than writing an answer, and re-reading a cached prompt is cheaper still. The same price list charged five times more for output than input, and between a tenth and a fortieth of the fresh-input price for cache hits.
- **Reasoning tokens.** Models now write long hidden chains of thought before answering. These are real work and should be taxed, but they make raw counts swing widely between models doing the same task.
- **Tokenizers.** Each provider chooses how to cut text into tokens. Under a raw-count tax, a provider could cut its bill by switching tokenizers, and languages that need more tokens per word would pay more for the same content ([Petrov et al., 2023](https://arxiv.org/abs/2305.15425)).

### Candidate bases

| Base | What it measures | Main strength | Main weakness |
|---|---|---|---|
| Raw token count | Tokens billed | Already metered | Unequal work counted equally; tokenizer gaming |
| Token revenue or gross receipts | Price × tokens | Tracks economic value | Open to accounting choices such as transfer pricing and bundling; internal use has no price unless one is imputed, as Wyden's draft does for the largest companies |
| Electricity | Kilowatt-hours | Metered by the utility, hard to fake | Measures the input, not the work: the tax falls when a facility does more work on less power |
| Accelerator-hours | Chip time | Easy to audit | Taxes capacity, not work; idle chips pay |
| **Metered tokens at posted prices** | Tokens × each token's posted price | Tracks the value of the work; prices are public | Cash per token falls as prices fall, though revenue grows if volumes rise faster |

### Valuing the work

Each token is counted at the price its model charges for that kind of token. Providers already publish per-token prices by model, with separate prices for input, output and cached tokens, so the tax needs no weights of its own: a token from a model priced at \$40 per million carries 80 times the tax of one priced at \$0.50. Tokens a company uses internally, or sells to a related company, are valued at the posted price for the same model, the arm's-length rule tax law already applies to transfers between related firms.

For a model with no posted price, such as a lab's internal model, Treasury would publish a reference price each year from comparable models, much as H.R. 10044 directs Treasury to set the fair market value of a token. Until there is a federal layer, the state's revenue department does this job. Market prices, not production costs, set the base. Costs live in a company's own books and invite accounting choices; posted prices are public.

Because the base is value, changing the tokenizer changes nothing. A provider that cuts text into fewer, larger tokens charges more per token, and the value of the work stays the same.

### Closing the posted-price loophole

Providers set their own posted prices, so a provider could post a low per-token price and earn its money another way: through subscriptions, bundles or private contracts. Three rules close that gap.

1.  **A posted price must be a real offer.** It counts only if any buyer can purchase at it, in commercial volumes, for the whole period. A price that exists only on paper is replaced by the reference price for comparable models.
2.  **Private discounts do not lower the base.** Tokens sold under a private contract below the posted price are still valued at the posted price. Published volume tiers and batch prices count, because any buyer can take them.
3.  **Revenue sets a floor, never a ceiling.** Each token is valued at the higher of its posted price and the revenue the operator actually earns per token, with subscription and bundle revenue spread across the tokens served under them. If a model's posted price is \$1 per million output tokens but subscribers pay the equivalent of \$3, those tokens count at \$3. Bookkeeping can raise the base but never push it below the posted price, so the accounting games that make revenue a poor base on its own gain nothing.

Free tiers and flat-fee plans are the hard case. Their tokens are valued at the posted price, like internal use, so a subscriber on a \$20 monthly plan who uses \$200 of work at posted prices could owe more tax than the plan brings in. Legislatures may want a lower valuation or an allowance for free and consumer tiers; that is left to negotiation (Section 15).

### Answering the unit objection

The most common practical objection to any token tax concerns the unit. The Congressional Research Service notes that unit excise taxes work if the units are similar and can be defined, and reports concern that tokens vary in definition, could be easily changed, and differ from one AI system to another ([CRS, 2026](https://www.everycrsreport.com/reports/R49520.html)). One response is to tax revenue instead, as H.R. 10044's "greater of" formula partly does.

Our answer is that "token tax" names the idea, while the base is the value of the work. Tokens need not be alike, because each is counted at its own price: a half-price token carries half the tax. Taxing value rather than units is old practice. Texas taxes natural gas at 7.5 percent of its market value, so gas worth more pays more ([Texas Comptroller](https://comptroller.texas.gov/taxes/natural-gas/)).

- **Tokens differ between systems:** each token is counted at its own price.
- **Tokens can be redefined:** a new tokenizer changes the price per token, not the value of the work.
- **Tokens are not a standardized commodity** ([Leahey, 2026](https://news.bloomberglaw.com/tax-insights-and-commentary/taxing-ai-to-help-workers-sounds-good-but-public-deserves-more)): the base is not the token but the price buyers pay for it, and dollars are standardized.
- **Value is just revenue, with its accounting games:** the base is metered tokens times public prices, not revenue as a company books it. Bundling and transfers between related firms cannot shrink it, because internal and related-party use is valued at posted prices. Revenue enters only as a floor that can raise the base, never lower it.

### What is taxable

- **Taxable:** all inference run at a covered facility, whether sold to customers or used internally, including agent loops and reasoning tokens.
- **Exempt:** model training, treated as capital formation in the way that a worker's schooling is not payroll-taxed.
- **Below threshold:** facilities under a minimum accelerator load, such as 1 megawatt, so phones, laptops, offices and small labs fall outside the tax.

Two boundary cases stay open: synthetic data generation and reinforcement-learning rollouts. Both are inference used for training. We tax them by default, because an exemption would invite firms to relabel ordinary inference as training.

## 8. The formula and rates

A facility's liability is a fixed share of the value of the work it does in a period. For facility *f* during period *t*, the base is:

```math
V_{f,t} = \sum_{m} \sum_{k} p_{m,k} \, Q_{m,k}
```

Here *m* indexes the models served and *k* the token types: output, fresh input and cached input. Q is the number of tokens of each type, and p is the value per token for that model and type: the higher of the posted price and the revenue earned per token, or the reference price where no genuine posted price exists (Section 7).

The liability follows:

```math
L_{f,t} = \left( \tau_{\mathrm{fed}} + \tau_{\mathrm{state}} + \tau_{\mathrm{local}} \right) V_{f,t}
```

Each layer ℓ, federal, state or local, sets its own rate τ_ℓ and collects its share in cash, unless it opts to take part of it in tokens (Section 9). Section 4 adds charges and credits, balanced to zero, for each facility's use of electricity, water and other resources per dollar of work.

Because each token is taxed at its own price, the rates mean what they say: a facility owes the combined rate on the value of its work, and every model's tokens carry the same effective rate.

### Reference rates

Each layer takes its rate from a tax that human workers already pay, and legislation sets the exact figure. The federal layer is similar to the employer's share of payroll tax, today 6.2 percent for Social Security and 1.45 percent for Medicare ([IRS Topic 751](https://www.irs.gov/taxtopics/tc751)). The state and local layers are similar to the state and local taxes on wages in the same place. The table describes the full stack, once all three phases are in place.

| Layer | Reference tax (the human-worker analog) | Rate set by | Revenue goes to |
|---|---|---|---|
| Federal | Employer payroll tax: 6.2% Social Security plus 1.45% Medicare | Congress | People support: income support and retraining for displaced workers, Social Security and Medicare |
| State | State income and unemployment-insurance taxes | Each state legislature | People support: unemployment insurance, retraining, health coverage |
| Local (county or city) | Earnings taxes on people who work there, such as Ohio's municipal income taxes | Each county or city council, under the state cap | Local development: roads, schools, the grid, water |

The division of revenue mirrors the division of burdens. Displacement is felt nationally and statewide, so the federal and state layers fund people support. The environmental burden falls on the host community, so the local layer funds the place (Section 5).

### Why the payroll anchor

The alternatives run from H.R. 10044's 2 percent of token value to Bridgewater's 35 percent. We anchor the federal layer to the employer's share of payroll tax because it is what an employer actually pays on wages, and so what it avoids by automating. The full payroll wedge, which adds the employee share, is a possible upper option. The anchor applies to the federal layer, the last to arrive; a first-phase local rate answers the host community's costs, not payroll.

### Rate parity buys neutrality, not revenue

Matching the tax on machine labor to the tax on human labor removes the tax's thumb from the scale. With all three layers in place, a token worker faces taxes much like those on a human worker in the same county, leaving out the employee's half of payroll tax and federal income tax. An employer's choice between them then turns mostly on cost and quality.

Matching the rate does not replace the lost revenue. If AI does a job for a tenth of the worker's wage, a matched rate collects a tenth of the tax the wage paid.

Automation happens where AI is cheaper than people, so this gap is the normal case. Recovering the full amount would take a rate ten times the payroll rate, which would choke the productivity gains that make automation worth having. Revenue from a token tax at labor rates therefore depends on scale: on AI doing far more work than the people it replaces.

### Falling token prices

A tax on value collects less per token as prices fall, and RAND warns that cheap AI could cut corporate tax receipts through deflation ([RAND, 2026](https://www.rand.org/pubs/research_reports/RRA4980-1.html)). The base, though, is total spending on AI work, not the price of one token: when volumes rise faster than prices fall, revenue grows. A government that wants a claim that holds its real value can take part of its share in tokens (Section 9).

### Fixed rates, not an unemployment escalator

H.R. 10044 raises its rate with unemployment. An escalator ties the tax to the harm it answers, but it makes the rate hard to plan around and it can charge facilities for downturns they did not cause, though the bill lets Treasury discount downturns unrelated to AI. We prefer fixed rates, reviewed every few years against the labor share of income. A standby federal layer is not an escalator: a preset trigger switches it on once, and its rate is then fixed.

### Worked example

A facility serves three models in one month at illustrative posted prices, given per million tokens. Volumes are in trillions of tokens.

| Model | Output price | Input price | Cached price | Output | Fresh input | Cached input | Value of work |
|---|---|---|---|---|---|---|---|
| Small | \$0.20 | \$0.05 | \$0.005 | 20 | 50 | 100 | \$7.0 million |
| Mid | \$1.00 | \$0.25 | \$0.025 | 10 | 30 | 50 | \$18.75 million |
| Frontier | \$4.80 | \$1.20 | \$0.12 | 2 | 8 | 25 | \$22.2 million |
| **Total** |  |  |  | 32 | 88 | 175 | **\$48.0 million** |

The frontier model produces 12 percent of the facility's 295 trillion raw tokens but 46 percent of the value of its work. A raw-count tax would have charged its work at the same rate per token as the small model's.

Each layer applies its own rate to that \$48 million a month of work; Section 5 compares the local share with an office park's wage tax at the same local rate.

### Reporting and audit

The operator files a quarterly return per facility, listing token counts by model and type from its serving logs, with the price applied to each. Auditors check the counts against the facility's electricity use and accelerator inventory, which bound how many tokens it could physically have produced, and check the prices against the provider's published price lists.

## 9. Paying the tax

The tax is paid in cash. As an option, a layer may take part of its share in tokens: credits redeemable at the facility, which it can use or sell. The option is a refinement for governments that want it, not part of the core design.

### The token option

A layer that uses the option fixes its cash share a year ahead, so it cannot switch to whichever form is worth more after prices move. Its credits are the same percentage of each model's tokens as its tax rate, so there is nothing to value. It can use them in agencies and schools, pass them to other public bodies, or sell them back to the operator or on an open market.

A government might choose it for three reasons. Credits hold their real value as each token gets cheaper and more capable. Serving public work costs the operator only its marginal cost when a facility has spare capacity. And a standing public claim on capacity is a modest counterweight to the concentration of AI compute that Bridgewater warns about ([ASMN, 2026](https://asset-management-news.com/markets/bridgewater-35-percent-ai-token-tax-citizen-equity/)).

### Lessons from royalty in kind and road labor

Interior's royalty-in-kind program shows the risk: it had to price the oil it received and resell it like a trader. A share of the tokens themselves needs no valuation, and the operator is a ready buyer for any credits a government does not use. Oregon's road tax supplies the other lesson: a fixed conversion of two dollars a day kept labor and cash interchangeable without haggling, and the posted price plays that role here.

Credits carry the service level of a typical paying customer, a validity window long enough to plan around, and a ban on retaining or training on public workloads. The exact terms are for each government to negotiate with its operators.

## 10. Who pays and where

The taxpayer is the inference operator, the firm running the chips, and the state and local layers are owed where the chips physically sit. That makes them origin taxes, like an earnings tax at the workplace or a severance tax at the wellhead. The federal rate is the same everywhere, so location matters to the federal layer only through zone credits and administration.

### Who pays

| Candidate | Role | As taxpayer |
|---|---|---|
| Facility owner | Owns the building, often leasing space to tenants | Backstop only: jointly liable if the operator defaults |
| **Inference operator** | Runs the serving software on the accelerators: a cloud provider, or a lab on its own or rented hardware | **Taxpayer.** Holds the token logs. Where bare machines are leased, this is the tenant, not the lessor |
| Model developer | Trains the model, which may be served on someone else's cloud | Publishes its per-token prices; owes no tax unless it is also the operator |

H.R. 10044 instead taxes the model developer or seller. That suits a federal excise but gives no local government a base.

### Where the tax is owed

The origin principle sends the state and local layers to the communities that host the facilities and bear their costs in power, water, land and noise (Section 5). It follows the workplace earnings tax, which Ohio employers already withhold for the municipality where the work is done. The operator would withhold and remit the token tax the same way, facility by facility.

A workload needs a legal home. In 1882 a federal court held that railway laborers passing through an Oregon road district were not "residing" there and owed it no road work ([The Chinese Tax Cases](https://law.resource.org/pub/us/case/reporter/F/0014/0014.f.0338.pdf)). The token tax needs a sharper rule than residence: a token is generated where its forward pass is computed, whatever the location of the user, the request or the stored model weights.

### The mobility problem

An oil well cannot move; an inference request can be rerouted to another state in milliseconds. Agent workloads that run for hours are indifferent to latency, so operators would route them to the cheapest jurisdiction. Unequal local rates would invite a race to the bottom of the kind the sales-tax exemptions already show.

We propose three defenses:

- **A uniform federal layer.** Set at one rate everywhere, the largest layer gives operators no reason to move. Routing can chase only the state and local layers, a few points at most, and a federal or compact floor on those layers would narrow the gap further.
- **Facility stickiness.** Data centers take years to site, power and build. Short-run routing can shift load among existing sites, but only a durable rate gap moves where new capacity is built.
- **A state cap in the first phase.** Before the federal layer exists, the state law that enables local layers also caps them, so routing can chase no more than the cap.

### Why not tax where the user is

A destination tax, owed where the user is, would stop routing games and fits the consumption-tax logic Korinek and Lockwood prefer. It fails our purposes in two ways. Business and agent pipelines often have no meaningful user location, and the host county would get nothing. A hybrid could apportion half the base to the host jurisdiction and half to user states, as corporate income is apportioned among states today.

### Legal constraints (for legal review)

- **Commerce Clause.** State taxes on interstate activity must have substantial nexus, be fairly apportioned, not discriminate, and relate to state services (*Complete Auto Transit v. Brady*, 1977). An origin tax on chips inside the state has clear nexus; apportionment matters if origin and destination states both claim the same token. The closest precedent favors a local base: in *Commonwealth Edison v. Montana* (1981), the Supreme Court upheld 6 to 3 a coal severance tax of up to 30 percent of value that out-of-state utilities had challenged ([453 U.S. 609](https://en.wikipedia.org/wiki/Commonwealth_Edison_Co._v._Montana)). The Court left the rate to legislatures, and a concurring opinion noted that Congress has the power to stop such taxes, so federal preemption is the larger risk to a local first phase.
- **Internet Tax Freedom Act.** Federal law bars state and local taxes that are "multiple or discriminatory" taxes on electronic commerce ([CRS R43772](https://www.everycrsreport.com/reports/R43772.html)). A tax on AI tokens alone could be challenged under it, unless courts treat it as a tax on a production activity, like a severance tax, rather than on e-commerce. The risk is real: in August 2026 the Maryland Tax Court [struck down](https://marylandmatters.org/2026/08/14/digital-ad-sales-tax-struck-down/) that state's tax on digital advertising under this law, and the state has [appealed](https://marylandmatters.org/2026/09/15/state-appeals-tax-court-ruling-that-struck-down-digital-ad-tax/).
- **Foreign facilities.** Section 4 applies the federal layer to inference imported from abroad, without domestic credits, as a carrot for building in the US. That difference in treatment needs review under US trade commitments.
- **Other questions.** Federal excises must be uniform across the country, which bears on zone allotments. Tax-return secrecy laws bear on publishing each facility's figures. State uniformity clauses bear on scale schedules and locked rates.

## 11. Economic effects

At labor-parity rates the token tax is small next to AI price declines and next to payroll receipts. It becomes fiscally important only if AI inference grows into a market worth trillions of dollars a year.

### Who bears the tax

Who bears the tax depends on how quickly supply can adjust. While accelerators are scarce, operators cannot expand output fast and absorb much of the tax. As capacity catches up, competition passes it on to buyers, as with most excise taxes.

Either way, the tax is small beside price trends. Epoch AI finds that the price of reaching a fixed level of performance has fallen between 9 and 900 times per year, depending on the task ([Epoch AI, 2025](https://epoch.ai/data-insights/llm-inference-price-trends)). Even at the slowest of those rates, prices fall about 17 percent a month, so a tax at rates like those on wages is erased by a few weeks of progress.

### Cascading and investment

Korinek and Lockwood warn that taxing business use of tokens cascades through supply chains and that taxing compute deters data center building. We offer three replies.

1.  **The comparison is the labor tax, not zero.** Payroll taxes cascade too: a supplier's payroll tax is built into every price its customers pay. A token tax at payroll rates makes human and machine inputs cascade alike.
2.  **It taxes use, not capacity.** Idle chips and training runs pay nothing, so the tax reaches investment only through the expected volume of inference.
3.  **It survives the hardest scenario.** Korinek and Lockwood imagine AI-run firms that reinvest most of their surplus and report little profit or wage income. An income-based system collects almost nothing from them; a tax on activity still collects.

If cascading proves costly, a credit for token tax paid on business inputs, like a value-added tax's input credit, would remove it. The price is losing labor parity, since payroll tax carries no such credit.

### How much it could raise

Annual revenue by tax rate and size of the taxable market:

| Value of taxable inference a year | At 2% (H.R. 10044's lowest token rate) | At 7.65% (employer payroll share) | At 35% (Bridgewater) |
|---|---|---|---|
| \$0.25 trillion | \$5 billion | \$19.1 billion | \$87.5 billion |
| \$0.5 trillion | \$10 billion | \$38.3 billion | \$175 billion |
| \$1 trillion | \$20 billion | \$76.5 billion | \$350 billion |
| \$2 trillion | \$40 billion | \$153 billion | \$700 billion |
| \$4 trillion | \$80 billion | \$306 billion | \$1.4 trillion |

For scale, payroll taxes raised \$1.6 trillion in the first 11 months of fiscal 2025 ([CBO via Fox Business, September 2025](https://www.foxbusiness.com/politics/federal-budget-deficit-grows-92b-nearly-2-trillion-even-trump-tariffs-increase-revenue)). Bridgewater's base, below, is inferred from ASMN (October 2026).

Revenue is the rate times the value of taxable inference, and the base is the unknown. The payroll-rate column applies today's employer payroll share to the federal layer alone; state and local layers add to it. Bridgewater's estimate that a 35 percent tax could raise up to \$600 billion by 2030 implies a base of about \$1.7 trillion, if that figure is annual. Volumes are growing fast: Alphabet's model APIs processed about 22 billion tokens a minute in July 2026, up from 16 billion a quarter earlier ([Alphabet, 2026](https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/)). That is roughly 950 trillion tokens a month from one company's APIs alone.

The table restates Section 8's rate-parity lesson at national scale. The rate decides whether the tax is neutral; the volume of machine labor decides whether it matters. A token tax is a bet that machine labor will grow to rival human labor, and it raises little if that bet is wrong.

## 12. How the roadmap compares

The roadmap is one of several ways to tax AI or its data centers. Against the main alternatives its strength is joining two things: a base that tracks the work, and a share of it for the host community. It can also start without Congress, as state taxes on data centers can. It is weaker on simplicity, auditability, legal risk and speed.

| Approach | Tracks the work done | Pays the host community | Resists accounting games | Can start without Congress | Main weakness |
|---|---|---|---|---|---|
| Negotiated deals today: property tax with abatements and host agreements | No; property value falls as servers depreciate | Partly, deal by deal | No; each deal is negotiated | Yes, already in place | Communities resist, and revenue is given away to win projects |
| Electricity excise ([H.R. 10102](https://tax.thomsonreuters.com/news/experts-unpack-proliferating-ai-tax-proposals/)) | No; it taxes one input | No; national earmarks | Yes; utilities meter it | No, as a federal bill; Virginia [taxes data center electricity](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/412/2026/10/21184136/34-Ways-to-Tax-AI.pdf) by state law | Taxing one resource distorts the choice among resources |
| Gross receipts tax and ending bonus depreciation ([Wyden draft](https://www.finance.senate.gov/wp-content/uploads/2026/10/102326_data_center_tax_package_one-pager__technical_summary.pdf)) | Partly; it counts receipts from each US data center's services | No | Partly; an imputed amount covers the largest companies | No, as a federal bill | Misses non-US investment and may push building abroad, as the Tax Foundation notes |
| Token excise on sellers ([H.R. 10044](https://www.congress.gov/119/bills/hr10044/BILLS-119hr10044ih.pdf)) | Yes, at a Treasury-set value, or revenue if higher | No | Partly | No, as a federal bill; referred to House committees in August 2026 | Rests on forecast job losses; its rate rises with unemployment, though Treasury may discount downturns unrelated to AI |
| Public equity stakes ([Bridgewater](https://asset-management-news.com/markets/bridgewater-35-percent-ai-token-tax-citizen-equity/); [Leahey](https://news.bloomberglaw.com/tax-insights-and-commentary/taxing-ai-to-help-workers-sounds-good-but-public-deserves-more)) | No; tracks firm value | No | Yes, for a direct stake | No | No local share; large purchases or a 35 percent rate |
| Broad profit or capital tax reform ([Brookings, ITEP, Tax Foundation](https://tax.thomsonreuters.com/news/experts-unpack-proliferating-ai-tax-proposals/)) | No | No | No; profits can be booked where intellectual property sits | No | Which part of a profit a data center earned is hard to defend |
| Taxing buyers of AI (Korinek and Lockwood; Tax Policy Center) | Partly; Korinek and Lockwood tax final sales only and exempt business use | No; owed where the buyer is | Partly; the line between business and consumer use invites relabeling | Depends on design | The host county gets nothing; under Korinek and Lockwood, business and agent work also goes untaxed |
| Data center dividends: sharing existing property tax with residents (Bitcoin Policy Institute) | No; tracks assessed property, including equipment that depreciates | Yes; residents directly | Yes for assessed property, though abatements shrink it | Yes; counties, where state law allows | No new revenue: it splits a tax that shrinks as equipment depreciates and with every abatement |
| **This roadmap** | Yes; metered tokens at posted prices | Yes, from the first phase | Mostly; prices are public, and power and chips bound the counts | Yes; state law and county opt-in | A complex end state; slow if job losses come fast |

### Value of the work, not one resource

Tying the tax to one resource distorts how facilities use the others. Cooling can trade water for electricity: evaporative systems use less power and more water, so a tax on electricity alone rewards the thirstier design ([Alston, Love and Haider, 2026](https://arxiv.org/abs/2609.25437)). The roadmap taxes the dollar value of the work, which is neutral among inputs, and prices each resource separately through pools that net to zero (Section 4).

### Work at a site, not profits

Profits can be moved by bookkeeping; work done at a site cannot. A multinational chooses where its profit appears, often wherever its intellectual property is held. The European Commission found that Ireland's tax rulings let Apple allocate profits from intellectual-property licences so that its effective rate on European profits fell from 1 percent in 2003 to 0.005 percent in 2014 ([Wikipedia](https://en.wikipedia.org/wiki/Apple%27s_EU_tax_dispute)).

The Commission ordered recovery of up to €13 billion, and the EU Court of Justice confirmed the decision in 2024. A profit tax on AI would face the same question at every data center: which share of the profit did this site earn? The tokens a site served, at posted prices, are a matter of record.

### Taxing buyers instead of the site

Korinek and Lockwood favor a tax on tokens sold to final consumers, with business purchases exempt; the Tax Policy Center describes a usage tax paid by consumers, and Bores' AI Dividend names a tax on AI usage as one way to fund a contingent dividend (Section 6). Taxing buyers avoids cascading through business supply chains, the roadmap's main economic weakness, and fits the consumption-tax logic Korinek and Lockwood prefer. It does less for this paper's goals: in Korinek and Lockwood's version business and agent pipelines go untaxed, many have no meaningful user location, and the host county gets nothing, so it does not touch the local backlash.

### Sharing existing taxes with neighbors

The Bitcoin Policy Institute proposes data center dividends: counties would return part of the property tax they already collect from data centers to nearby households, as checks, property-tax credits, utility-bill credits or scholarship funds, without a new tax ([Nomani, 2026](https://www.foxnews.com/politics/proposal-would-pay-homeowners-data-center-dividends-counter-growing-backlash)). Its strength is speed: no new tax, and money straight into neighbors' hands. Its weakness is the base. In Loudoun County, Virginia, the case the proposal builds on, that tax falls on data center computer equipment, which depreciates; abatements shrink it, and it does not grow with the work done.

The two ideas fit together. The roadmap's residents' share is a dividend funded by the work rather than the building, and a county could pay it from either source.

### Where the roadmap is weaker

Other approaches beat the roadmap on several tests. Profit and equity approaches capture large returns if AI earns them, an electricity excise is simpler to audit, and H.R. 10044 reaches the whole country in one law. The table lists each weakness, who does better, how serious it is, and what softens it.

| Weakness | Who does better | How serious | What softens it |
|---|---|---|---|
| It may stop at the first phase | H.R. 10044, which enacts the whole tax at once | Low if the federal layer proves unnecessary; high if displacement arrives and Congress does not act | Stopping early still pays hosts and builds the meters; a model state act; review dates in each enabling law |
| It is slow if job losses come fast | H.R. 10044's rate, which rises automatically with unemployment | High if displacement is fast | A standby federal layer, enacted at zero and switched on by preset triggers |
| It starts with the legally riskiest layer: the Internet Tax Freedom Act and the Commerce Clause limit states and localities, not Congress | Any federal-first tax | Moderate to high, after Maryland's loss in August 2026 | Frame the local layer as a tax on production at the site, like the severance tax upheld in *Commonwealth Edison* (Section 10) |
| A patchwork of state laws and county rates in the first phase | Any single federal tax | Moderate | A model state act, with the state collecting local layers as it does local sales taxes |
| No national balance in the first phase | Uniform federal designs | Moderate | The state cap on local rates; zone allotments arrive with the federal phase |
| Little revenue early | The [Tax AI Data Centers Act](https://www.warren.senate.gov/newsroom/press-releases/warren-blunt-rochester-schneider-introduce-bill-to-tax-ai-data-centers/), projected at more than \$440 billion over ten years; H.R. 10102, which Salinas projects at \$1.76 billion a year; the Wyden draft; H.R. 10044 | Low, by design | Said plainly: the first phase is a payment to hosts, not a fix for lost payroll revenue |
| The most complex end state proposed | H.R. 10102's electricity excise; broad profit taxes that use existing systems | High | Phasing spreads the complexity over years, and each layer arrives with its own problem; payment in tokens is an option, not part of the core design |
| Harder to audit than electricity, since operators report their own token counts | H.R. 10102, metered independently by utilities | Moderate | Power use and chip inventory bound plausible output (Section 13) |
| A narrow base that can cascade through business use | Broad profit or capital taxes; Korinek and Lockwood's tax on final consumers only | Moderate | Parity with payroll taxes, which cascade too; an optional credit for tax paid on business inputs (Section 11) |
| It shares the work, not the ownership | Public equity stakes and profit taxes, which capture large returns | Moderate | The optional token share grows with capacity (Section 9) |
| Exported work pays while foreign rivals' work may not | Destination taxes such as a value-added tax, which exempt exports | Moderate | A deliberate choice for parity with payroll tax; the matching import charge protects the home market |
| Local revenue, and any tokens taken, invite political steering | Public equity stakes held for citizens, which Bridgewater preferred for this reason | Moderate | Allocation by formula, such as a per-resident allotment, and published redemption logs (Section 13) |
| Sites that mainly train models, and data centers that run no AI, owe no token tax, so they bring the host nothing new, and they sit outside the resource pools | Electricity and gross receipts taxes, which reach them | High in the first phase, since they bring noise, water use and power demand too | Left for governments to negotiate, for example in the host agreement |
| The base erodes as inference moves onto devices | No one; every token tax shares it | Growing over time | None in the design |

Section 13 turns to failure modes that any token tax would face.

## 13. Objections and failure modes

The design survives most attacks on paper, but three risks remain serious: routing to low-tax places, erosion as inference moves onto devices, and political steering of the local share. The table sets out each failure mode with its defense and what is left over.

| Failure mode | Defense | Residual risk |
|---|---|---|
| Operator understates the price of internal or related-party use | Internal and related-party use valued at posted prices for the same model | Low, where posted prices exist |
| Provider posts a low price and earns through subscriptions, bundles or private contracts | Posted prices must be genuine public offers; private discounts do not lower the base; revenue per token sets a floor (Section 7) | Moderate: the tax authority must police offers that exist only on paper, and free tiers need their own rule |
| Operator undercounts tokens | Electricity and accelerator inventory bound the plausible output; metering built into the serving software | Moderate where facilities also run non-AI loads |
| Inference relabeled as training | Synthetic data and rollouts are taxed by default (Section 7) | Pressure to widen the training exemption |
| Speculative decoding and distillation blur which model did the work | Count only delivered tokens, at the price of the model that delivered them | Rules must track fast-changing serving methods |
| Workloads routed to low-rate states | Uniform federal layer; only state and local rates differ, and a state cap limits the local gap (Section 10) | **Moderate: the state and local gap remains** |
| Inference served from abroad | Federal layer applies to imported inference, without domestic credits (Section 4) | Moderate; trade-law risk |
| Inference moves onto phones and laptops | Below the facility threshold by design | **Growing** as devices improve; the base erodes over time |
| Double taxation with property tax on equipment | Optional credit of local property tax against token tax | Bargaining over credits recreates incentive deals |
| Politicians steer the local share, or any tokens taken, to favored uses | Formula allocation, such as a per-resident allotment, and published redemption logs | **Moderate**; Bridgewater preferred equity to cash for this reason |
| The unit cannot be defined, since tokens differ between systems and can be redefined | Each token counted at its posted price, as Texas taxes gas at market value (Section 7) | Low, where posted prices exist; the tax authority publishes reference prices for the rest |

### The tax is not a claim about personhood

Calling tokens "machine labor" is an analogy for the tax base, not a legal status. The taxpayer is the firm that runs the chips, and the taxed event is an activity at a site, as with a severance tax on coal. Nothing in the design treats a model as a worker, a taxpayer or a rights-holder.

### The strongest objection

The best case against the tax is that it arrives too early. If AI mostly complements workers for the next decade, a token tax slows useful adoption while the labor base holds up. Our answer is the rate: at rates similar to the taxes on human labor, the tax is neutral rather than punitive, smaller than a few weeks of price decline, and small in effect until volumes grow. A supporter of H.R. 10044 made the same point at its launch: if the predicted displacement never comes, the tax will raise little revenue ([TechTimes, 2026](https://www.techtimes.com/articles/324177/20260812/casars-ai-token-tax-would-end-payroll-subsidy-automation-fund-new-wpa.htm)).

Phasing answers the objection as well. The first phase taxes costs that exist today at the site, and the federal layer, the part justified by displacement, waits until displacement shows up (Section 3).

## 14. A scenario: Larkspur County, 2035

*This section is fiction, written to make the mechanism concrete. Larkspur County and every figure in it are invented.*

On the first business day of April, the Larkspur County treasurer opens the quarterly token figures for the three data centers on the county's eastern edge. Together they generated 10,000 trillion tokens in the first quarter, worth \$400 million at posted prices. The federal and state layers take their own shares; the county's, set by ordinance at a rate like a local earnings tax, comes to \$8 million. The newest facility earns water credits; the oldest, cooled by evaporation, pays the water charges that fund them, though its lower power use earns it an electricity credit.

The county's layer came first, in 2028, under a state law that let counties opt in; the state and federal layers followed as the tax proved itself. Token prices have fallen steeply since then, but the facilities' volumes have grown faster, so the county's share has risen every year.

The county's \$8 million a quarter pays for what the facilities strain: a new substation, a water reclamation plant now half built, and repairs to the roads on the eastern edge. A published slice goes to the school district. Residents within two miles receive a utility-bill credit that rises when the facilities meet their noise and water targets.

Not everyone is satisfied. Operators are lobbying to reclassify reinforcement-learning rollouts as training. Two neighboring counties have set their rates at zero to lure the next facility, though the region's zone allotment of federal credits now matters more than any county rate. The treasurer's sharpest worry is the residents' credit: the county executive wants to move a fifth of it to a program run by a major campaign donor.

## 15. Details left to negotiation

The framework fixes who holds which lever; the numbers are for the people who will live with them to negotiate. Every figure in this paper, from the water values to the flared-gas break, is an illustration, not a proposal. The rates are modeled on existing taxes on wages, and the exact figures are left to legislation. The table names each detail and who would settle it.

| Detail | Settled by |
|---|---|
| Rates for the federal, state and local layers | Congress, state legislatures, and county or city councils |
| Reference prices for models with no posted price | The state revenue department, then Treasury once there is a federal layer, from comparable posted prices |
| Resource values and pool boundaries | EPA, water authorities and grid operators |
| Local scale schedule | Each locality, within the shape set by state law |
| Economic zones and their allotments of federal credits | Federal, state and local governments, by negotiation |
| Development breaks and their phase-outs | States and localities, published deal by deal |
| Terms of the optional token payment | Each collecting government with its operators |
| Treatment of foreign facilities | Congress, within US trade commitments |
| Inference used for training, such as synthetic data | State rules first, then Treasury rulemaking |
| Residents' share, its form and the performance it rewards; school-district shares; tribal layers | States, localities and tribal governments |
| Recognition of allied token taxes, and any strategic compute reserve | Congress |
| Grid-emergency credits and the review schedule | Grid operators and state regulators; Congress for the federal rate review |
| The import charge, the small-company allowance and the allotment schedule | Congress, with states for their own layers |
| When each phase begins, and the state cap on local rates | State legislatures for the cap and the state layer; Congress for the federal layer |
| The model state act, its review dates, and state collection of local layers | States, through a uniform-law body or an interstate compact |
| Whether to enact a standby federal layer, and its triggers | Congress |
| Length of the local rate lock, and the notice period for rate changes | State legislatures, in the enabling law |
| The genuine-offer test for posted prices, and the valuation of free tiers and flat-fee consumer plans | State rules first, then Treasury rulemaking; Congress or state legislatures for any consumer-tier allowance |

### Research that would strengthen the case

- A formal model showing that matched taxes on human and machine labor leave the choice between them to cost and quality.
- A calibration of the taxable base by state, simulating how capacity would move under the scale and balancing levers.
- A legal analysis under the Commerce Clause, the Internet Tax Freedom Act and US trade commitments.

## References

- Acemoglu, D., Manera, A. and Restrepo, P. (2020). "Does the US Tax Code Favor Automation?" *Brookings Papers on Economic Activity*, Spring 2020. [NBER Working Paper 27052](https://www.nber.org/papers/w27052).
- Alphabet (2026). [Q2 2026 earnings call: remarks from our CEO](https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/). July 22, 2026.
- Alston, G., Love, N. and Haider, R. (2026). [Data center cooling choices shift water impacts across the grid: an integrated water-energy model for sustainable data center development](https://arxiv.org/abs/2609.25437). arXiv:2609.25437.
- Anthropic (2026). [Pricing, Claude Platform Docs](https://platform.claude.com/docs/en/about-claude/pricing). Accessed December 2026.
- Wikipedia. [Apple–EU tax dispute](https://en.wikipedia.org/wiki/Apple%27s_EU_tax_dispute). Accessed December 2026; summarizes European Commission Decision (EU) 2017/1283 and Court of Justice case C-465/20 P (2024).
- ASMN Research (2026). [Bridgewater proposes 35% AI token tax to fund citizen equity](https://asset-management-news.com/markets/bridgewater-35-percent-ai-token-tax-citizen-equity/). October 6, 2026.
- Ballotpedia. [Election results, 2026: U.S. Congress](https://ballotpedia.org/Election_results,_2026:_U.S._Congress). Accessed December 2026.
- Bores, A. (2026). [The AI Dividend: preparing America for the AI economy](https://www.alexbores.nyc/files/Bores-Dividend_Policy.pdf). Policy summary.
- Breuillé, M.-L. and Duran-Vigneron, P. (2021). [Decentralization when tax bases are interdependently mobile: shared or exclusive tax bases?](https://conference.nber.org/conf_papers/f178380/f178380.pdf) NBER conference paper, June 2021.
- Brookings (2026). [New evidence on data center employment effects](https://www.brookings.edu/articles/new-evidence-on-data-center-employment-effects/).
- *Commonwealth Edison Co. v. Montana*, 453 U.S. 609 (1981). [Wikipedia summary](https://en.wikipedia.org/wiki/Commonwealth_Edison_Co._v._Montana), accessed December 2026.
- Congress.gov (2026). [H.R. 10044, AI Tax and Work Protection Act](https://www.congress.gov/119/bills/hr10044/BILLS-119hr10044ih.pdf). Introduced August 6, 2026.
- Congress.gov (2026). [H.R. 10102, Data Center Community Reinvestment Act](https://www.congress.gov/119/bills/hr10102/BILLS-119hr10102ih.pdf). August 2026.
- Congressional Research Service (2026). [Taxing AI: alternative approaches](https://www.everycrsreport.com/reports/R49520.html). Report R49520, November 18, 2026.
- Congressional Research Service. The Internet Tax Freedom Act: In Brief. Report [R43772](https://www.everycrsreport.com/reports/R43772.html).
- Data Center Watch. [\$64 billion of data center projects have been blocked or delayed amid local opposition](https://www.datacenterwatch.org/report).
- DeepSeek-AI (2024). [DeepSeek-V3 technical report](https://arxiv.org/abs/2412.19437). arXiv:2412.19437.
- Energy Information Administration (2025). [Natural gas spot prices fell across key regional trading hubs in 2024](https://www.eia.gov/todayinenergy/detail.php?id=64445). Today in Energy, February 3, 2025.
- Environmental Protection Agency (2018). [ENERGY STAR score for data centers: technical reference](https://www.energystar.gov/sites/default/files/tools/Data_Center_August_2018_EN_508.pdf). August 2018.
- Epoch AI (2025). [LLM inference prices have fallen rapidly but unequally across tasks](https://epoch.ai/data-insights/llm-inference-price-trends). March 12, 2025.
- Forum of Federations. [Fiscal federalism, chapter 3: revenues](https://www.forumfed.org/wp-content/uploads/2016/02/FiscalFederalismChapter3.pdf).
- Fox Business (2025). [Federal budget deficit grows \$92B to nearly \$2T](https://www.foxbusiness.com/politics/federal-budget-deficit-grows-92b-nearly-2-trillion-even-trump-tariffs-increase-revenue). September 12, 2025. Reports CBO's 11-month FY2025 payroll tax total.
- ICCT. [Practical lessons in vehicle efficiency policy: the 10-year evolution of France's CO2-based bonus-malus (feebate) system](https://theicct.org/practical-lessons-in-vehicle-efficiency-policy-the-10-year-evolution-of-frances-co2-based-bonus-malus-feebate-system/).
- Internal Revenue Service. [Topic no. 751, Social Security and Medicare withholding rates](https://www.irs.gov/taxtopics/tc751).
- Irwin, L., Wu, T.-Y. and Barez, F. (2026). [Position: token taxes can mitigate AI's economic risks](https://arxiv.org/abs/2603.04555). arXiv:2603.04555.
- Kaplan, J. et al. (2020). [Scaling laws for neural language models](https://arxiv.org/abs/2001.08361). arXiv:2001.08361.
- Korinek, A. and Lockwood, L. M. (2026). [The future of tax policy: a public finance framework for the age of AI](https://www.brookings.edu/articles/future-tax-policy-a-public-finance-framework-for-the-age-of-ai/). Brookings, January 8, 2026.
- Leahey, A. (2026). [Taxing AI to help workers sounds good, but public deserves more](https://news.bloomberglaw.com/tax-insights-and-commentary/taxing-ai-to-help-workers-sounds-good-but-public-deserves-more). Bloomberg Law, August 18, 2026.
- Leddy, M. (2026). [Multistate Monitor — States diverge on data center tax incentives](https://tax.thomsonreuters.com/news/multistate-monitor-states-diverge-on-data-center-tax-incentives/). Thomson Reuters Checkpoint News, August 3, 2026.
- Levy, M. and Huamani, K. (2026). [Facing pushback on data centers, tech giants are promising hosts more money and fewer secrets](https://www.clickorlando.com/news/politics/2026/10/21/facing-pushback-on-data-centers-tech-giants-are-promising-hosts-more-money-and-fewer-secrets/). Associated Press, October 21, 2026.
- Wikipedia. [Low-Income Housing Tax Credit](https://en.wikipedia.org/wiki/Low-Income_Housing_Tax_Credit). Accessed December 2026; summarizes NCSHA and Congressional Research Service material.
- Maryland Matters (2026). [Digital ad sales tax struck down by court](https://marylandmatters.org/2026/08/14/digital-ad-sales-tax-struck-down/). August 14, 2026. The [appeal](https://marylandmatters.org/2026/09/15/state-appeals-tax-court-ruling-that-struck-down-digital-ad-tax/) was reported on September 15, 2026.
- Nomani, A. Q. (2026). [Proposal would pay homeowners 'data center dividends' to counter growing backlash](https://www.foxnews.com/politics/proposal-would-pay-homeowners-data-center-dividends-counter-growing-backlash). Fox News, September 9, 2026. Reports a Bitcoin Policy Institute report.
- Ohio Department of Taxation (2009). [Municipal income tax](https://dam.assets.ohio.gov/image/upload/tax.ohio.gov/communications/publications/brief_summaries/2009_brief_summary/municipal_income_tax.pdf). Brief summary of major state and local taxes.
- Petrov, A. et al. (2023). [Language model tokenizers introduce unfairness between languages](https://arxiv.org/abs/2305.15425). arXiv:2305.15425.
- Pipeline & Gas Journal (2026). [Waha gas prices hit 16-week high as Permian pipeline constraints ease](https://pgjonline.com/news/2026/may/waha-gas-prices-hit-16-week-high-as-permian-pipeline-constraints-ease). May 2026.
- Price, C. C. and Suresh, A. (2026). [Federal revenue when AI replaces labor](https://www.rand.org/pubs/research_reports/RRA4980-1.html). RAND RR-A4980-1, August 25, 2026.
- Reuters via US News (2026). [Democrats try to ride data center backlash to election victory in rural US Midwest](https://www.usnews.com/news/politics/articles/2026-09-19/democrats-try-to-ride-data-center-backlash-to-election-victory-in-rural-us-midwest). September 19, 2026.
- Patel, E. S. and Mathur, A. (2026). [Taxing artificial intelligence](https://taxpolicycenter.org/briefs/taxing-artificial-intelligence). Tax Policy Center, October 27, 2026.
- Senate Finance Committee, Ranking Member Wyden (2026). [Data center tax package: one-pager and technical summary](https://www.finance.senate.gov/wp-content/uploads/2026/10/102326_data_center_tax_package_one-pager__technical_summary.pdf). October 2026.
- Statehouse News Bureau (2026). [How every data center-related ballot measure fared in Ohio](https://www.statenews.org/section/the-ohio-newsroom/2026-11-10/heres-how-every-data-center-related-ballot-measure-fared-in-ohio). November 10, 2026.
- TechTimes (2026). [Palm Beach rejects 600 MW AI campus, forcing investors to rethink Sunbelt bet](https://www.techtimes.com/articles/320963/20260719/palm-beach-rejects-600-mw-ai-campus-forcing-investors-rethink-sunbelt-bet.htm). July 19, 2026.
- TechTimes (2026). [Casar's AI token tax would end payroll subsidy for automation, fund new WPA](https://www.techtimes.com/articles/324177/20260812/casars-ai-token-tax-would-end-payroll-subsidy-automation-fund-new-wpa.htm). August 12, 2026.
- Texas Comptroller of Public Accounts. [Natural gas production tax](https://comptroller.texas.gov/taxes/natural-gas/).
- *The Chinese Tax Cases* (On Yuen Hai Co. v. Ross), [14 F. 338](https://law.resource.org/pub/us/case/reporter/F/0014/0014.f.0338.pdf) (C.C.D. Or. 1882).
- Thomson Reuters Checkpoint (2026). [Experts unpack proliferating AI tax proposals](https://tax.thomsonreuters.com/news/experts-unpack-proliferating-ai-tax-proposals/). August 19, 2026.
- US Department of the Interior (2009). [Salazar ends controversial Royalty in Kind program](https://www.doi.gov/news/pressreleases/Salazar-Ends-Controversial-Royalty-in-Kind-Program). September 16, 2009.
- Vanderbilt Policy Accelerator (2026). [34 ways to tax AI](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/412/2026/10/21184136/34-Ways-to-Tax-AI.pdf). October 2026.
- Warren, E., Blunt Rochester, L. and Schneider, B. (2026). [Tax AI Data Centers Act: press release](https://www.warren.senate.gov/newsroom/press-releases/warren-blunt-rochester-schneider-introduce-bill-to-tax-ai-data-centers/). December 15, 2026.
- Wikipedia. [Water usage effectiveness](https://en.wikipedia.org/wiki/Water_usage_effectiveness). Accessed December 2026.
- West Virginia Legislature. [W. Va. Code § 11-15B-35, Local rate and boundary changes](https://code.wvlegislature.gov/11-15B-35/). Accessed December 2026.
- World Oil (2026). [Diamondback, Vistra, Helix to power West Texas AI data center with Permian gas](https://worldoil.com/news/2026/12/2/diamondback-vistra-helix-to-power-west-texas-ai-data-center-with-permian-gas/). December 2, 2026.
