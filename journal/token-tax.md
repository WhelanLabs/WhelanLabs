# The Token Tax: Taxing Machine Labor at the Point of Inference

*A study in speculative economics: how to tax AI work so that hosts, neighbors, states and the country all want it built.*

- **Main point:** The work AI does in data centers should be taxed where it is done, by what that work sells for. A federal credit for state and local token taxes would keep places from undercutting one another on that tax, and part of the local share should go straight to the people next door.
- **Status:** Speculation
- **Date:** 2026-12-06
- **Version:** 2, dated 2026-12-23. [Version 1](https://github.com/WhelanLabs/WhelanLabs/blob/2109e95f05d250f517ff3c7a6e6958d8a46c65cb/journal/token-tax.md) is still available.
- **Who did what:** An AI collaboration with me, John Whelan. The idea, the direction and the decisions are mine. Claude (Anthropic's AI model) wrote the text with me and found the sources. No economist or tax lawyer has reviewed it. I reviewed this version.

The facts below carry their sources. The proposal and the predictions are opinion, and nothing here has been tested. Section 14 is a short invented story.

## What changed in version 2

- **A federal offset (Section 4).** In version 1 the federal, state and local layers simply added up, so a state could still win facilities by charging less. Now state and local token taxes are credited against the federal one, up to a cap. A tax that a state hands back to the operator earns no credit.
- **The people next door (Section 5).** Version 1 paid the county and left the residents' share open. This version proposes a yearly payment that follows the property, a one-time payment to existing owners, and a path to a buffer.
- **States that lose wages (Section 6).** Part of the federal revenue goes to places where paychecks shrink, whether or not they host data centers.
- **A federal floor before the full federal layer (Section 3).** The offset can start early, at a low rate, without waiting for proof of job losses.
- **A shorter paper.** The option to pay in tokens, the resource formulas and the West Texas case are now summaries.

## In brief

- **What it is.** A tax on the work AI models do in data centers, measured by what that work sells for. In its final form, the federal rate would be similar to the employer's payroll tax on a human worker, with state and local shares credited against it.
- **Why.** Most tax revenue comes from human work, and AI is starting to do some of it. Meanwhile the towns that host data centers carry the noise, water and power costs, and most Americans do not want one nearby.
- **How it starts.** Small and local: a county share that pays the host community and its nearest residents.
- **What keeps it from unraveling.** Once the federal credit exists, a state that gives up its token tax does not make itself cheaper. It only sends the money to Washington.
- **What it changes.** Hosting pays, living near a site pays, and states that lose wages to machines elsewhere get a share. Companies get one predictable total rate and communities more willing to say yes.
- **What is left open.** Every rate in this paper is an illustration. The real ones belong to legislation and negotiation.

## A note from the author

The current disputes over where data centers are built look to me like, at root, an economic problem of aligning incentives. Host communities, states, the federal government and AI companies each want something different, and today's rules set them against one another. This paper is my attempt, as an amateur, at a framework that lines those incentives up. I would be glad to see others attempt solutions of their own, because the worst outcome is having none.

## Abstract

We propose a roadmap to a token tax: a levy on the work AI models do in data centers when they answer requests (inference), assessed on the value of the tokens they process. It reaches machine labor where and when the work is done, as payroll taxes reach human labor. The property, sales, energy and income taxes a facility already pays stay in place.

The design has to solve three problems at once. The first is competition: any state that taxes AI work can be undercut by one that does not. A federal token tax with a capped credit for state and local token taxes removes the reason to undercut on the tax, as federal credits did for estate taxes in the 1920s and unemployment insurance in the 1930s. The second is consent: revenue for a county does little for the household beside the site. We direct part of the local share to the nearest properties, sized against published estimates of what a data center does to home values. The third is geography: the places that lose wages to AI may not be the places that host it. We set aside part of the federal revenue for states whose payrolls fall behind.

The tax arrives in four phases: a county layer, a state layer, a low federal floor that is fully creditable, and a full federal layer that waits for evidence of displacement. Each phase is useful if the next never comes. We give the formula, worked examples, an illustrative revenue range, a comparison with other proposals, and the ways the design could fail.

## 1. Introduction

Modern tax systems collect most of their revenue when people work. In 2024, 84 percent of US federal revenue came from individual income and payroll taxes, both levied mainly on labor income ([RAND, 2026](https://www.rand.org/pubs/research_reports/RRA4980-1.html)). If AI performs a growing share of that work, the base shrinks just as demand for public support rises.

The tax code also tilts the choice between a worker and a model. An employer pays 7.65 percent payroll tax on wages, and the model that replaces the worker pays nothing comparable. Its data center often pays less than an ordinary business: at least 38 states have offered data centers sales tax exemptions, though several began repealing, limiting or pausing them in 2026 ([Vanderbilt Policy Accelerator, 2026](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/412/2026/10/21184136/34-Ways-to-Tax-AI.pdf)).

This paper lays out a roadmap to a **token tax**: a levy on machine labor at the place and moment it is performed. A token is the unit of text a model reads or writes, about three quarters of an English word ([OpenAI](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)). We treat a data center as capital and labor, like any other business. Its land, buildings and chips are capital, already reached by property and income taxes. Its work is labor, and today almost none of that labor is taxed.

### Why the terms should be set early

Every party in this story has bargaining power that fades. A county has the most before a site is approved. Workers have the most while their work is still needed. An operator has the most before it pours concrete, and is exposed to a tax increase afterward.

States face the same clock. If AI replaces a large share of labor, a state full of data centers could prosper while a neighbor loses its wage base. Nobody yet knows for certain which states those will be, and that is what makes a fair bargain possible now. Once the winners know who they are, they have little reason to share.

We do not claim to know how much work AI will replace, or how fast. The roadmap is built to be useful if the answer is "not much," and ready if the answer is "a great deal."

### Speculative economics

We call the method speculative economics. Like speculative design, it builds an institution for a plausible future and specifies it closely enough to argue with. We hold ourselves to three rules:

1.  Every mechanism is specified down to a formula or an administrative step.
2.  Every mechanism is tested against the ways it would fail or be gamed.
3.  Every novel feature is anchored to a precedent that worked, or failed, in a known way.

The test is not whether the tax will be enacted. It is whether it would work if it were.

### What is new here

Token taxes are no longer hypothetical. A 2026 House bill, H.R. 10044, would levy an excise on foundation-model companies equal to 2 percent of the value of tokens they process, rising with unemployment ([Congress.gov](https://www.congress.gov/119/bills/hr10044/BILLS-119hr10044ih.pdf)). Bridgewater has proposed a 35 percent token tax to buy AI equity for citizens ([ASMN, 2026](https://asset-management-news.com/markets/bridgewater-35-percent-ai-token-tax-citizen-equity/)). Others would tax data center electricity or receipts, or share existing property tax with residents (Section 12). This design differs in five ways:

- **Place.** The data center where the work runs is the point of assessment, which gives counties and states a base of their own.
- **Base.** We tax the value of the work: metered tokens, each at its posted price, so a half-price token carries half the tax.
- **Offset.** State and local token taxes are credited against the federal one, so no place gains by cutting its token tax.
- **Neighbors.** Part of the local share belongs, by rule, to the properties closest to the site.
- **Sequence.** The tax starts with costs that exist today and adds layers as their problems appear.

### How to read this paper

| Reader | Start with | Then |
|---|---|---|
| General reader | Section 2 on who wants what, and Section 5 on the people next door | Section 14, a short scenario set in 2037 |
| Legislator or staff | Section 3, the roadmap, and Section 4, the offset | Section 10 on legal limits; Section 15 on what is left to negotiate |
| Economist | Section 7 on the base and Section 8 on the formula | Section 11 on incidence and revenue; Section 13 on weaknesses |
| AI company leader | Section 2's "Why each party signs" and Section 3's "Rate stability" | Section 4's total rate; Section 8's worked example |

## 2. Who wants what

The token tax is an incentive system first and a revenue source second. Today the parties' wants collide: communities block projects, states give revenue away to win them, and builders work through a patchwork of one-off deals. The tax gives each party a lever that pays off when the others' goals are met.

| Party | What it wants | What it gets | What it gives up |
|---|---|---|---|
| Nearest residents | Quiet, safe water, affordable power, a house that holds its value | A yearly payment that follows the property, a one-time payment to existing owners, a standing buyout offer, enforceable limits | Some of the power that comes from opposing every project |
| Host county | Revenue, and its costs covered | A share of the value of every token made on its land | Open-ended incentive deals |
| State government | Industry, revenue, reliable power and water | A state layer that a neighbor cannot undercut once the offset exists | Using the token tax as a bargaining chip |
| States with few data centers | A replacement for lost wage taxes | A share of federal revenue when their payrolls fall behind | Nothing they hold today |
| Federal government | AI built in the US, and a stable base for people support | A uniform layer and a matching charge on imported inference | Part of its revenue, through the offset |
| AI companies | Profitable sites, built fast | One total rate, faster decisions where published limits are met, a tax that follows output | A share of output, and negotiated breaks |
| Workers | Income security | Transition support and local training | Nothing they hold today |
| Schools and other local bodies | The revenue that abatements often take first | Part of the county's share, which property tax abatements do not touch | Reliance on abated property tax |

Utilities, tribal nations, energy producers, security agencies and US allies also have a stake. Utilities want new load that pays for its own upgrades. Tribal nations should be able to levy their own layer, creditable on the same terms as a state's. Allies are taken up in Section 4.

### Why a share of the work

One instrument can serve all of these because AI differs from other industries in four ways. Its work can be metered token by token. It employs few people for its size, so wage-based local taxes miss it. It draws power and water at utility scale in one place. And its work can be routed anywhere in milliseconds, while its buildings cannot move.

Local governments have long taxed labor at the workplace. In 2006, 566 Ohio municipalities taxed the wages of people working within their limits, residents or not, at rates from 0.30 to 3 percent ([Ohio Department of Taxation](https://dam.assets.ohio.gov/image/upload/tax.ohio.gov/communications/publications/brief_summaries/2009_brief_summary/municipal_income_tax.pdf)). A data center escapes that logic. Large projects often promise only dozens to a few hundred permanent workers ([Brookings, 2026](https://www.brookings.edu/articles/new-evidence-on-data-center-employment-effects/)), while the machine workforce inside is enormous.

The comparison below is illustrative. The office park has 2,000 workers averaging \$80,000 a year. The data center is the facility from Section 8's worked example, with 50 staff at the same average pay. Both pay the same 2 percent local rate.

| | Office park | Data center |
|---|---|---|
| People employed | 2,000 | 50 |
| Local wage tax at 2% | \$3.2 million a year | \$80,000 a year |
| Machine work performed | None | \$48 million a month |
| Local token tax at 2% | None | \$11.5 million a year |

Leaving property tax aside on both sides, a data center taxed only on its people contributes 2.5 percent of what the office park does. Taxed on its work as well, it contributes more than three times as much.

### Consent is the bottleneck

In an October 2026 poll, 72 percent of Americans opposed a new data center in their own community, including 58 percent of Republicans and 81 percent of Democrats ([ABC News/Washington Post/Ipsos](https://abc7news.com/story/most-americans-say-ai-is-bad-society-oppose-more-data-centers-abcpostipsos-poll/19964027/)). Opinion has been moving against them. The share of adults who say data centers are mostly bad for nearby quality of life rose from 30 percent in January 2026 to 49 percent in August ([Pew Research Center, 2026](https://www.pewresearch.org/short-reads/2026/09/22/americans-views-of-data-centers-have-turned-more-negative/)).

The money at stake is large. At least 75 projects worth \$130 billion were blocked or delayed in the first three months of 2026 ([TechTimes, July 2026](https://www.techtimes.com/articles/320963/20260719/palm-beach-rejects-600-mw-ai-campus-forcing-investors-rethink-sunbelt-bet.htm)). In November, voters in Defiance, Ohio, banned data centers over 25 megawatts with 65 percent in favor ([Statehouse News Bureau, 2026](https://www.statenews.org/section/the-ohio-newsroom/2026-11-10/heres-how-every-data-center-related-ballot-measure-fared-in-ohio)).

**County revenue alone does not settle it.** Loudoun County, Virginia, is the hardest test. Data centers brought it \$1.2 billion in fiscal 2026, about 39 percent of its budget ([Loudoun County](https://www.loudoun.gov/6439/Data-Center-Dashboard)). In 2025 the county still ended "by right" approval for new ones, amid concerns about noise, water, air quality, land values and energy ([Loudoun County](https://www.loudoun.gov/6408/Data-Centers-The-Loudoun-Story)). A rich county budget and an unhappy neighborhood can exist at the same time. That is why Section 5 deals with households rather than budgets.

### Why each party signs

A framework holds only if every party does better inside it than outside. Two parties sign only on conditions. AI companies sign if the tax stays small next to what they gain in speed and certainty, which is why the local rate is capped in state law and the federal rate is published in advance. Residents sign only if they are protected first and paid second, which is why limits on noise and water come before any payment.

### Not a partisan idea

Token taxes have so far come mostly from Democrats, and H.R. 10044 went to Republican-led committees that, as of August 2026, had not indicated support ([TechTimes, 2026](https://www.techtimes.com/articles/324177/20260812/casars-ai-token-tax-would-end-payroll-subsidy-automation-fund-new-wpa.htm)). Democrats won both chambers in November 2026 ([Ballotpedia](https://ballotpedia.org/Election_results,_2026:_U.S._Congress)), so that may change, though a bill that has not passed when this Congress ends in January 2027 has to be introduced again. Ending giveaways already crosses party lines: in October 2026 Republican Senator Bernie Moreno introduced a 100 percent tax on state or local incentives received by AI data centers of 100 megawatts or more ([Vanderbilt Policy Accelerator, 2026](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/412/2026/10/21184136/34-Ways-to-Tax-AI.pdf)).

Conservatives can find state and local control here, market prices as the base, protection for homeowners, revenue that could fund lower taxes on work, and a reason to build in America. Progressives can find support for displaced workers, community benefits and resource pricing. A design that each side can read as its own has a better chance of passing.

## 3. The roadmap

The framework does not have to arrive whole. It starts where the costs are felt today and grows only as later problems appear.

| Phase | Problem it answers | What is added | Enacted by | Next phase when |
|---|---|---|---|---|
| 1\. Local | Noise, water and grid strain; neighbors who carry costs and see no gain | A county layer on work done at the site, with the neighbor share; counties opt in and set rates under a state cap | A state enabling law, then county or city councils | Many counties use the layer, and strain crosses county lines |
| 2\. State | Water and grid strain across a watershed or grid region | A state layer, resource pools, and state collection of local layers | State legislatures | Several states run layers, and others begin to undercut them |
| 3\. Federal floor | States undercutting one another | A low federal token tax, fully creditable for state and local token taxes, and a matching charge on imported inference | Congress | The displacement trigger in Section 6 is met |
| 4\. Full federal layer | Lost payroll revenue and displaced workers | A federal rate similar to the employer's payroll tax, a capped credit, the displacement share, and zone credits | Congress, ideally in advance, on standby | No further phase; rates are reviewed every few years |

The triggers are examples for legislatures to settle.

The first phase needs no forecast about jobs. The third needs none either: it exists to stop undercutting, and in a state that already taxes at the floor rate it adds nothing to an operator's bill. Only the fourth depends on displacement, and it waits for displacement to show up.

Stopping early is a feature. If the full federal layer proves unnecessary, the earlier phases still pay hosts and neighbors, and they build the meters, price reports and tax returns that a later layer would need. The real risk is the reverse: displacement arrives and the later phases do not, or Congress preempts local token taxes first (Section 10).

### First steps for a state

1.  A uniform-law body or a group of states drafts a model enabling act, with one base, one set of definitions, one quarterly return, a cap on local rates, a minimum neighbor share, and review dates.
2.  A state enacts it, and host counties opt in and set their rates under the cap.
3.  Operators file one return for each facility. The state collects the local layers and passes them on, as many states already do for local sales taxes.
4.  Once a watershed or grid region has enough facilities, the state opens its resource pools.
5.  At each review date, the legislature decides from published figures whether the next phase is needed.

### Who decides what

| Decided by | What it fixes | Why there |
|---|---|---|
| State enabling law | The base, definitions, the return, collection, the maximum local rate, the minimum neighbor share, and review dates | One set of rules, with the worst case known in advance |
| County ordinance | Whether to opt in, its rate up to the cap, and the neighbor zone | Local choice, public and the same for every facility |
| Host agreement, site by site | Noise limits, water commitments, setbacks, buyout terms, the minimum neighbor payment, local training, and any time-limited development break | Local issues, negotiated in the open and published |

The rate is set by public ordinance, not bargained deal by deal. A public schedule lets a company know the tax before it picks a site, and it lets residents know their share before they decide how they feel about one.

Better still, communities could **volunteer**. A state could publish the terms, invite places to apply, and require a local vote. A town that applied for a data center stands in a different position from a town that had one announced to it.

### Rate stability

A data center is a long-lived investment, and trust can fail in both directions. Before construction, the operator can walk away. Afterward, the building is stuck, and a government is tempted to raise the tax. Five rules protect both sides:

1.  **A locked local rate.** A facility's local rate is fixed for a set term, such as 10 to 15 years from the start of operations. It moves during that term only to fit under a later federal credit cap, as the enabling law provides. The neighbor share is locked for the same term.
2.  **A cap in state law.** Only the legislature can move it.
3.  **Changes on fixed dates, with long notice.** West Virginia lets local sales tax changes take effect only on the first day of a calendar quarter, after at least 60 days' notice to sellers ([W. Va. Code § 11-15B-35](https://code.wvlegislature.gov/11-15B-35/)). A token tax needs closer to a year or two.
4.  **A base that adjusts itself.** Because the tax is a share of what the work sells for, the tax per token falls as prices fall, with no rate change.
5.  **The end state published up front.** Congress can enact the full layer at zero and let a preset trigger switch it on. Companies then plan to a known ceiling.

Locks have a cost: they freeze mistakes for the length of the term.

## 4. The offset: why no state gains by cutting the tax

A state that taxes AI work alone invites its neighbor to charge less. The neighbor has the same worry about the next state, so each does better by cutting, and all of them end up with little. The sales tax exemptions of the past decade show where that leads. A federal credit changes the choice.

### How it works

The federal government levies a token tax. An operator subtracts the state and local token taxes it has paid on the same work, up to a cap. The illustration below uses a federal rate equal to today's employer payroll share, 7.65 percent, and a credit capped at 3 percentage points, on \$100 of AI work.

| What the state and county charge | Operator pays in total | State and county keep | Washington keeps |
|---|---|---|---|
| Nothing | \$7.65 | \$0 | \$7.65 |
| 2% combined | \$7.65 | \$2.00 | \$5.65 |
| 3% combined, the credit cap | \$7.65 | \$3.00 | \$4.65 |
| 4% combined, above the cap | \$8.65 | \$4.00 | \$4.65 |

**Up to the cap, the operator's total never changes.** A state that charges nothing is no cheaper. It has only handed its share to Washington. A state that goes above the cap does raise its price, so the cap also discourages overreach.

States and counties still compete, on power, land, speed and a trained workforce. They stop competing on giving the tax away, as long as the credit cannot be claimed on tax that is handed back.

### No credit for tax handed back

Without that condition, the offset has a hole. A state could charge 3 percent, let the operator claim the credit, and return the money as a grant or a tax break. The operator would pay 4.65 percent instead of 7.65, the state would be no worse off than if it had charged nothing, and Washington would pay for the discount.

The law that creates the credit should therefore deny it for any tax handed back. The foreign tax credit already works this way. A foreign income tax does not count to the extent that the country uses it to subsidize the taxpayer, when the size of the subsidy depends on the tax or its base ([26 U.S.C. § 901(i)](https://www.law.cornell.edu/uscode/text/26/901)). The estate tax credit of 1926 also covered only state taxes "actually paid" ([*Florida v. Mellon*](https://www.law.cornell.edu/supremecourt/text/273/12)). Ordinary public spending, such as grid or water work that serves the area, would not count as handing the tax back. Neither would the resource credits of Section 9, which other facilities pay for.

The rule will not catch everything. A state can still offer cheap land or a sales tax exemption that has no formal link to the token tax, and some of the bidding may move there. Requiring states to publish every incentive they give a facility would at least make those visible.

### The floor comes first

The offset does not have to wait for the full federal layer. In phase 3 Congress could set a federal rate of, say, 2 percent and credit all of it. In a state that already collects 2 percent, the operator owes nothing more and Washington receives nothing. In a state that collects none, the operator pays Washington 2 percent. The floor raises little federal money by design. Its purpose is to make state and local token taxes safe to have.

### It has been done twice

**Estate taxes.** Florida voters barred a state death tax in 1924, while other states worried about losing wealthy residents to it. Congress had just allowed a credit for state death taxes of up to 25 percent of the federal estate tax, and in 1926 it raised the limit to 80 percent. Florida sued. The Supreme Court turned it away in January 1927, saying that federal taxes need only apply the same rule everywhere, not produce the same result in states whose own laws differ ([*Florida v. Mellon*](https://www.law.cornell.edu/supremecourt/text/273/12)). Florida adopted a tax matched to the credit in 1931 ([Cooper](https://core.ac.uk/download/71932542.pdf)).

**Unemployment insurance.** In the 1930s states held back from unemployment laws for fear of putting their own industries at a disadvantage. The Social Security Act taxed employers and credited contributions to a state fund, up to 90 percent of the federal tax. The Supreme Court upheld the design in 1937, treating the credit as an inducement rather than coercion ([*Steward Machine Co. v. Davis*](https://www.law.cornell.edu/supremecourt/text/301/548)). This is the closer model for a token tax, because it too was a tax tied to labor.

Both histories carry warnings:

- **It can be slow.** Florida held out for about five years after the credit reached 80 percent.
- **It can leak.** When a state lowers an employer's unemployment tax rate for a good layoff record, the employer can still claim much of the federal credit as if it had paid the higher rate ([26 U.S.C. § 3302(b)](https://www.law.cornell.edu/uscode/text/26/3302)). A token tax credit should count only tax actually paid.
- **It lasts only as long as the credit.** By 2001 every state and DC had an estate tax tied to the federal credit, and 38 states and DC had no other. After Congress repealed the credit, 32 of those 51 taxes were gone by 2006 ([Minnesota House Research](https://www.house.mn.gov/hrd/issinfo/stn_estate.pdf)). State token taxes should therefore set their own rates in their own statutes, not adopt "whatever the federal credit allows."

### What it costs

Every dollar credited to a state is a dollar Washington does not collect for worker support. The cap is where that trade is made. A low cap leaves more for national needs. A high one leaves more for hosts and gives states a stronger reason to take part. We use 3 points only as an illustration.

The state and its counties must also share the room under the cap. If both fill it separately, the total runs over and the operator pays more. The enabling law should fix the split, and say how rates locked before the credit exists adjust to its cap.

### Imports and allies

The same rule solves a problem that version 1 left open. An overseas data center pays no US state or local tax, so a domestic site could have ended up paying more to serve the same American customer. With the offset, the domestic total is the federal rate, as long as state and local taxes stay within the cap. A matching charge on inference sold to US users from abroad is also the federal rate. Neither has the advantage.

Allies fit the same formula. If the host country runs a comparable token tax, that tax is credited against the import charge, up to the same cap. The country that hosts the machines collects first, and the US collects the rest. That gives partners a reason to adopt the system rather than fight it. Differences in treatment still need review under US trade commitments (Section 10).

The nearest modern comparison is the global minimum tax. It sets a 15 percent floor under the taxes large multinationals pay in each country, and the country where the profit is earned has the first right to collect the difference ([CRS, 2023](https://www.everycrsreport.com/reports/R47174.html)). It also shows how a floor can fray. In January 2026 an international arrangement exempted US multinationals from most of its rules ([EY, 2026](https://taxnews.ey.com/news/2026-0115-breaking-tax-news-oecd-releases-side-by-side-arrangement-exempting-us-multinationals-from-most-pillar-two-global-minimum-tax-rules)). A token tax credit shared among allies would face the same pressure for exemptions.

Building at home should be the better deal, not only an equal one. In the full federal layer, **zone credits** provide the push. The country is divided into economic zones, each with a fixed allotment of extra federal credits for new capacity, larger in the early years and tapering later. When a zone's allotment is used up, the next project has a reason to look elsewhere, which spreads capacity across regions. Federal housing tax credits already work through annual state allotments ([CRS, 2025](https://www.everycrsreport.com/reports/RS22389.html)).

## 5. The people next door

Few people will ever want a data center next door. The realistic goal is that the closest neighbors come out ahead, and that places where they would not are ruled out. This section spends part of the local share on doing that.

### What a neighbor stands to lose

The best early evidence is mixed but not comforting. A September 2026 working paper, not yet peer reviewed, estimates that homes within one mile of a newly announced large data center lose about 7.2 percent of their value on average. Within three miles the average loss is about 3 percent. Losses are larger in urban areas and around bigger sites, and smaller and less certain in rural ones ([Schlauch and Greenhill, 2026](https://escholarship.org/uc/item/2z83c21b)). A study of Loudoun County found homes within half a mile sold for about 2.8 percent less ([Newsweek, October 2026](https://www.newsweek.com/ai-politics/ai-data-center-property-value-communities-at-risk-12580464)).

Other studies did not find harm. A Realtor.com analysis of 43 ZIP codes found no meaningful difference in home values in the first two years after a data center opened ([Realtor.com, 2026](https://www.prnewswire.com/news-releases/americans-arent-moving-toward-data-centers-data-centers-are-coming-to-them-realtorcom-report-finds-302847528.html)). A George Mason University study found that homes closer to Northern Virginia's data centers tended to sell for more, and noted that data centers are built where roads, utilities and jobs already attract buyers ([George Mason University, 2025](https://schar.gmu.edu/news/2025-11/study-home-prices-are-higher-when-house-near-data-center)).

County averages cannot show what happens beside the site. Counties with ten or more data centers have seen faster home price growth than counties with none, but the National Association of Realtors' chief economist cautioned that county data cannot say what happens to the house beside the site ([PhillyVoice, 2026](https://www.phillyvoice.com/data-centers-pennsylvania-poconos-payments-northpoint/)).

Cash alone has not been persuasive. In Hazle Township, Pennsylvania, a developer offered \$10,000 to each of about 4,500 households if local leaders approved its campus. Many residents were unmoved, and one told a reporter that the money would not cover the damage to his property's value (same source). For many families the house is most of what they own. An offer that ignores the house misses the point.

### Limits come first

Noise limits, water commitments and setbacks are conditions of operating, enforced with fines, and they apply whoever lives nearby. No payment buys an exemption. **The payments are for being near the site, not for harm beyond the limits.** Without that rule, the design would amount to paying poorer households to live with noise.

### Three parts

1.  **A yearly payment that follows the property, largest for the closest homes.** The owner can take it as a credit on the property tax bill or in cash. Where the credit is larger than the bill, the rest is paid in cash. It belongs to the property, not the person, so when a house is sold the payments go to the new owner. It shrinks with distance instead of stopping at a line. Where the home is rented, the tenant receives a set part of it, because the tenant hears the noise.

    The payment's share of the local tax is locked for the same term as the local rate. A share still rises and falls with the site's work, so the host agreement should also set a minimum in dollars. A buyer can count on that minimum, and it supports the price of the house.

    A home qualifies if it stood, or had a building permit, when the project became public. Anyone who builds later does so knowing about the site, and paying for new homes would shrink the payment to everyone else. If the site expands, homes that stood or had a permit when the expansion became public share in what it adds.
2.  **A one-time payment to existing owners.** Losses can begin when a project is announced, years before it produces a taxable token. The operator therefore pays this part up front and deducts it from later local tax. The advance counts as local tax paid when the federal credit is figured. Otherwise the deduction would shrink that federal credit, and the operator would owe the same money again to Washington. The payment goes only to people who had owned for some time, such as a year, before the project became public, which shuts out insiders who buy just ahead of the news.
3.  **A path to a buffer.** The county rezones the closest ring for uses that can live with a hum, such as warehouses, workshops, battery storage, and greenhouses that use waste heat. Owners who would rather leave have a standing buyout offer at what the home was appraised at before the announcement, less any one-time payment already received. Buyouts are paid first from whatever is left of the neighbor share, and the host agreement says who pays the rest. Over time the land nearest the site fills with neighbors that do not mind it.

The buyout also covers a gap in the property value guarantees that some developers offer. Those usually end when the property is sold ([Columbia Law School, 2026](https://blogs.law.columbia.edu/climatechange/2026/05/28/community-benefits-agreements-and-data-center-development/)). A yearly payment attached to the property carries over to the next owner.

### Does the money work?

Section 8's example facility pays its county \$11.5 million a year at a 2 percent local rate. Suppose 10 percent of that, about \$1.15 million, goes to homes within a mile, with a cap of \$5,000 a home. To keep the example simple, every home gets an equal share.

Take a \$300,000 house. A 7.2 percent loss is \$21,600. A payment of about \$2,400 a year for 15 years, discounted at 7 percent, is worth roughly the same amount. That is the break-even point. The number of homes decides whether the money reaches it.

| Homes within a mile | Equal share a year | Paid after the \$5,000 cap | Covers the estimated loss? |
|---|---|---|---|
| 15 | \$76,800 | \$5,000 | Yes, about twice over |
| 100 | \$11,520 | \$5,000 | Yes, about twice over |
| 360 | \$3,200 | \$3,200 | Yes |
| 480 | \$2,400 | \$2,400 | Just |
| 2,000 | \$576 | \$576 | No |

By Realtor.com's count, the median large data center opening in 2026 had about 32 homes per square mile around it, down from 116 in 2017 ([Newsweek, October 2026](https://www.newsweek.com/ai-politics/ai-data-center-property-value-communities-at-risk-12580464)). If those averages held within a mile of the site, they would mean roughly 100 and 360 homes. At these illustrative rates the yearly payment covers the estimated average loss in both cases, and money is left over at the lower density for one-time payments and buyouts.

**The last row matters most.** Beside a dense suburb the yearly payment cannot make neighbors whole, and that is useful information. It steers projects toward places with few neighbors, where the money works, and away from places where it does not. Rural consent still cannot be taken for granted: in the October 2026 poll, opposition to a local data center was highest in rural communities, at 78 percent ([ABC News/Washington Post/Ipsos](https://abc7news.com/story/most-americans-say-ai-is-bad-society-oppose-more-data-centers-abcpostipsos-poll/19964027/)).

**The payment can be larger than the property tax bill.** On a \$300,000 house, \$5,000 is more than the whole property tax bill unless the tax rate is above about 1.67 percent. In 2024 only New Jersey and Illinois averaged that much ([Tax Foundation, 2026](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/)). That is why it cannot be a tax credit alone.

The example has limits. It uses an average loss, one house price and a site at full production. A small site, a slow start or an expensive neighborhood would each change the answer. So would location: the losses in the working paper were larger in urban areas and smaller in rural ones, so the last row probably understates the gap.

It also stops at one mile. The same working paper's average loss of about 3 percent out to three miles takes in far more homes. If homes were spread evenly, covering all of those losses would take about 8 percent of the county's token tax at the lower density and about 28 percent at the higher one.

Finally, it assumes a 15-year term and a site whose work holds its value throughout. Over 10 years, break-even rises to about \$3,075 a year, which the 360-home case only just covers. Over 15 years, a fall of about 26 percent in the value of the site's work would take that case below break-even. The minimum in dollars is there for years like that. Whether the operator or the county covers a shortfall is for the host agreement to settle.

### Precedents

The Minneapolis–St. Paul airport shows that paying the neighbors can be done at scale, and what it costs. By 2006 the airport commission had insulated 7,846 single-family homes, 1,327 multi-family units and 19 schools and bought 437 residential properties, for about \$386 million in all. In 2005 three cities and a housing authority sued over which homes qualified, and a 2007 consent decree extended the program ([Metropolitan Airports Commission, 2026](https://www.lrl.mn.gov/docs/2026/other/261018.pdf)). By 2019 it had treated more than 15,000 homes, 3,300 multi-family units and 19 schools at a total cost of nearly \$500 million ([MAC, 2019](https://metroairports.org/flipbook/2019/inc/html/14.html)). The lesson is to settle who is covered before anything is built.

Airports also draw a line in time. Since October 1998 the Federal Aviation Administration's policy, with limited exceptions, has been not to approve soundproofing and similar fixes for new homes built near airports under its noise compatibility program. Homes caught by a later airport expansion may still qualify ([FAA, 1998](https://www.faa.gov/sites/faa.gov/files/airports/resources/federal_register_notices/environmental_63fr16409.pdf)). The rule for new homes above follows the same pattern.

Yearly payments are planned in other places too. The United Kingdom plans to take up to £250 a year, for up to 10 years, off the electricity bills of households within 500 meters of new or upgraded high-voltage lines and substations. If Parliament approves the rules, the first discounts are due in the first half of 2027. Homes built after construction starts are left out ([UK government, July 2026](https://www.gov.uk/government/publications/bill-discounts-for-transmission-network-infrastructure-scheme-design-update/scheme-design-for-bill-discounts-for-new-transmission-network-infrastructure-update)). The government rejected a single up-front payment, partly because a resident could take it and move, leaving the next one with nothing ([UK government, consultation response](https://www.gov.uk/government/consultations/scheme-design-for-bill-discounts-for-new-transmission-network-infrastructure/outcome/scheme-design-for-bill-discounts-for-transmission-network-infrastructure-government-response-accessible-webpage)). The design here uses both kinds. The one-time payment reaches whoever owns the home when the news breaks, before any tax is collected. The yearly payment reaches whoever has the home afterward.

In De Soto, Kansas, a data center developer agreed in December 2026 to pay \$20 million over 10 years for residents' benefit, including credits on utility and property tax bills. It was part of a deal that gave the project 20 years of public financing. The company says the fund means up to \$1,000 a household each year. The city attorney's estimate, based on roughly 3,000 households, was about \$667. The agreement did not settle who qualifies, and some residents still opposed the project ([Johnson County Post, December 2026](https://johnsoncountypost.com/2026/12/10/digital-realty-data-center-de-soto-303639/)). A rule written into law before any project is proposed would settle who qualifies in advance.

The Bitcoin Policy Institute has proposed data center dividends: counties would return part of the property tax they already collect to nearby households, as checks, property tax credits, bill credits or scholarships ([Nomani, 2026](https://www.foxnews.com/politics/proposal-would-pay-homeowners-data-center-dividends-counter-growing-backlash)). Its strength is speed, since it needs no new tax. Its weakness is the base, which shrinks as equipment depreciates and with every abatement. The two ideas fit together, and a county could fund the neighbor share from either.

Some people will not be won over at any price. They are defending a place, or they do not trust the company. For them the honest answer is distance, or no.

## 6. Paying the places that lose wages

Machines may work in one state while the wages they replace disappear in another. North Dakota could fill with data centers while Minnesota has few. Minnesota would then lose income tax to work it cannot tax. The offset does not help, because it rewards states that host.

### The displacement share

In the full federal layer, a fixed part of Washington's net revenue, one quarter in our illustration, goes to states whose payrolls fall behind. Each state's share depends on how far its wages in industries exposed to AI drop below their earlier trend, averaged over several years. The money supports displaced workers there.

Part of the money should follow how far a state has fallen below its own trend, and part how far it has fallen behind the nation. Congress would set the mix. Each measure covers a weakness in the other. The comparison with the nation screens out some losses that AI did not cause. But if every state lost about a third of those wages, that comparison alone would pay nothing to a state that lost slightly less than the average, just when the loss was widest.

The host keeps everything it was promised. The displacement share comes out of Washington's part, never out of the credit, because taking money back from hosts would undo the consent the earlier phases paid for.

The data already exist. The Bureau of Labor Statistics publishes wages by county, state and detailed industry every quarter, from employers' unemployment insurance reports covering more than 95 percent of US jobs, within about six months ([BLS](https://www.bls.gov/cew/overview.htm)). Those records follow the worksite, so there is no need to track where users are.

The measure is imperfect. The records sort workers by industry, not occupation. A state can lose payroll for reasons unrelated to AI. Remote workers may be counted where their employer is. Averaging over years and paying by state rather than by city softens these problems without removing them.

### The trigger

The full federal layer waits for evidence, and two signals work together:

- **Early warning: the value of AI work.** The returns filed in the earlier phases show it every quarter. A sharp, sustained rise starts a formal review. It does not switch anything on, because heavy AI use can also mean that people are getting more done.
- **Confirmation: labor's share of national income.** If it stays below a preset level for a preset time, the layer switches on.

We prefer this to unemployment, the trigger in H.R. 10044. Unemployment rises in ordinary recessions, and the bill has to let Treasury discount downturns unrelated to AI. It can also miss the quieter form of displacement, in which jobs are never filled and people stop looking.

The trigger works once. It turns on a fixed rate rather than one that climbs with bad news, so operators can plan for it. It has its own weakness: labor's share of income is reported with a delay, gets revised, and moves for other reasons too. The law needs a rule for acting on early figures.

### A rival use of the money

The federal share could instead build a fund owned by citizens, as Bridgewater and others suggest. That would share ownership rather than only income, and a yearly payment is harder to take away than a budget line. But it starts small. At \$1 trillion of taxable work a year, Washington's net share in Section 11 is \$46.5 billion, about \$140 a person. We keep support for displaced workers as the default and leave a fund as an option for Congress.

## 7. The tax base: what counts as a token

Providers already meter tokens for billing, which makes them tempting to tax. But a raw count treats very different amounts of work as equal, so we tax **the value of the work**: each token counted at its posted price.

### Why a raw count fails

- **Model size.** Generating a token takes roughly two operations per active model parameter ([Kaplan et al., 2020](https://arxiv.org/abs/2001.08361)), so a token from a model with 1 trillion active parameters costs about 100 times the compute of one from a 10-billion-parameter model. One provider's main models were priced from \$0.50 to \$40 per million output tokens in December 2026 ([Anthropic, 2026](https://platform.claude.com/docs/en/about-claude/pricing)).
- **Input, output and cache.** Reading a prompt is cheaper than writing an answer, and re-reading a cached prompt is cheaper still. The same price list charged five times more for output than input.
- **Reasoning tokens.** Models write long hidden chains of thought before answering. These are real work, but they make raw counts swing widely between models doing the same task.
- **Tokenizers.** Each provider chooses how to cut text into tokens. Under a raw count, a provider could cut its bill by switching tokenizers. One provider says its newer tokenizer produces about 30 percent more tokens from the same text ([Anthropic, 2026](https://platform.claude.com/docs/en/about-claude/pricing)), which under a raw count would have raised its tax by about as much. Languages that need more tokens per word would also pay more for the same content ([Petrov et al., 2023](https://arxiv.org/abs/2305.15425)).

### Candidate bases

| Base | Main strength | Main weakness |
|---|---|---|
| Raw token count | Already metered | Counts unequal work equally; invites tokenizer gaming |
| Revenue or gross receipts | Tracks economic value | Open to transfer pricing and bundling; internal use has no price |
| Electricity | Metered by the utility, hard to fake | Measures the input: the tax falls when a site does more work on less power |
| Accelerator-hours | Easy to audit | Taxes capacity, not work; idle chips pay |
| **Metered tokens at posted prices** | Tracks the value of the work; prices are public | Free and flat-fee plans need their own rule |

### Valuing the work

Each token is counted at the price its model charges for that kind of token. Tokens a company uses internally, or sells to a related company, are valued at the posted price for the same model, the arm's-length rule tax law already applies to related firms. For a model with no posted price, the tax authority publishes a yearly reference price from comparable models: the state revenue department at first, and Treasury once there is a federal layer.

Providers set their own prices, so three rules close the obvious loophole:

1.  **A posted price must be a real offer.** It counts only if any buyer can purchase at it, in commercial volumes, for the whole period.
2.  **Private discounts do not lower the base.** Published volume tiers and batch prices count, because any buyer can take them.
3.  **Revenue sets a floor, never a ceiling.** Each token is valued at the higher of its posted price and the revenue the operator earns per token, with subscription and bundle revenue spread across the tokens served under them.

Free tiers and flat-fee plans are the hard case. A subscriber on a \$20 monthly plan who uses \$300 of work at posted prices could owe more tax than the plan brings in. Legislatures will likely want a lower valuation or an allowance for consumer plans (Section 15).

### Answering the unit objection

The Congressional Research Service notes that unit excise taxes work if the units are similar and can be defined, and reports concern that tokens vary, could be easily changed, and differ between systems ([CRS, 2026](https://www.everycrsreport.com/reports/R49520.html)). Our answer is that "token tax" names the idea, while the base is the value of the work. A new tokenizer changes the price per token, not the value of the work. Taxing value rather than units is old practice: Texas taxes natural gas at 7.5 percent of its market value ([Texas Comptroller](https://comptroller.texas.gov/taxes/natural-gas/)).

### What is taxable

- **Taxable:** all inference run at a covered facility, sold or used internally, including agent loops and reasoning tokens.
- **Exempt:** model training, treated as capital formation, in the way a worker's schooling is not payroll-taxed.
- **Below threshold:** facilities under a minimum load, such as 1 megawatt, so phones, laptops, offices and small labs fall outside the tax.

Synthetic data and reinforcement-learning rollouts are inference used for training. We tax them by default, because an exemption would invite firms to relabel ordinary inference as training.

## 8. The formula and rates

A facility owes a fixed share of the value of the work it does. For facility *f* during period *t*, the base is:

```math
V_{f,t} = \sum_{m} \sum_{k} p_{m,k} \, Q_{m,k}
```

Here *m* indexes the models served and *k* the token types: output, fresh input and cached input. Q is the number of tokens of each type, and p is the value per token from Section 7. The total liability is:

```math
L_{f,t} = \left( \tau_{\mathrm{fed}} + \tau_{\mathrm{sl}} - \min(\tau_{\mathrm{sl}},\, c) \right) V_{f,t}, \qquad \tau_{\mathrm{sl}} = \tau_{\mathrm{state}} + \tau_{\mathrm{local}}
```

The term c is the cap on the federal credit. When the combined state and local rate is at or below c, the total is simply the federal rate times the value of the work. In phases 1 and 2 there is no federal layer, so the facility owes only the state and local rates. In phase 3, c equals the floor rate. Inference imported from a country with a comparable token tax at rate h owes the federal rate less the smaller of h and c. Zone credits (Section 4) and resource adjustments (Section 9) are applied afterward.

### Reference rates

Each layer is modeled on a tax on human work, and legislation sets the exact figure. In version 1 the layers simply added up. Now the state and local rates have to fit together under the credit cap, so they may be lower than the taxes they are modeled on.

| Layer | Reference tax | Rate set by | Revenue goes to |
|---|---|---|---|
| Federal | Employer payroll tax: 6.2% Social Security plus 1.45% Medicare ([IRS](https://www.irs.gov/taxtopics/tc751)) | Congress | Support for displaced workers, including the displacement share; Social Security and Medicare |
| State | State income and unemployment insurance taxes | Each legislature | Unemployment insurance, retraining, health coverage |
| Local | Earnings taxes on people who work there | Each county or city, under the state cap | The neighbor share, schools, roads, the grid, water |

We anchor the full federal rate to the employer's payroll share because it is what an employer pays on wages, and so what it avoids by automating. The first-phase local rate answers a different question: what hosting costs.

### Parity buys neutrality, not revenue

Matching the tax on machine labor to the tax on human labor takes the tax's thumb off the scale. It does not replace the lost revenue. If AI does a job for a tenth of the worker's wage, a matched rate collects a tenth of the tax. Recovering the full amount would take a rate ten times higher, which would choke the productivity gains that make automation worth having. Revenue at parity therefore depends on AI doing far more work than the people it replaces.

### Falling token prices

The cost of reaching a given level of AI performance has fallen about 47 percent a quarter since 2023, by one estimate, though its authors caution against reading the figure as exact ([Epoch AI, 2026](https://epoch.ai/publications/the-plunging-price-of-thought)). A tax on value collects less per token as prices fall. But the base is total spending on AI work, not the price of one token. Revenue holds up if volume grows as fast as prices fall, or if buyers keep moving to better and more expensive models.

If neither happens, the value has moved out of the token and into the profits of whoever uses it. A token tax cannot follow it there. In that case taxes on profits, or public ownership, would have to take over, and the token tax would remain a local charge and a source of information.

### Worked example

A facility serves three models in one month at illustrative posted prices, per million tokens. Volumes are in trillions of tokens.

| Model | Output price | Input price | Cached price | Output | Fresh input | Cached input | Value of work |
|---|---|---|---|---|---|---|---|
| Small | \$0.20 | \$0.05 | \$0.005 | 20 | 50 | 100 | \$7.0 million |
| Mid | \$1.00 | \$0.25 | \$0.025 | 10 | 30 | 50 | \$18.75 million |
| Frontier | \$4.80 | \$1.20 | \$0.12 | 2 | 8 | 25 | \$22.2 million |
| **Total** |  |  |  | 32 | 88 | 175 | **\$48.0 million** |

The frontier model produces 12 percent of the raw tokens but 46 percent of the value. In the full stack, with a 2 percent county rate, a 1 percent state rate and a 3-point credit cap, the month's tax divides like this:

| Recipient | Share of value | Amount |
|---|---|---|
| Neighbors (10 percent of the county's share) | 0.20% | \$96,000 |
| Rest of the county's share | 1.80% | \$864,000 |
| State | 1.00% | \$480,000 |
| Displacement share (a quarter of the federal net) | 1.16% | \$558,000 |
| Rest of the federal net | 3.49% | \$1,674,000 |
| **Operator's total** | **7.65%** | **\$3,672,000** |

### Reporting and audit

The operator files a quarterly return for each facility, listing token counts by model and type from its serving logs, with the price applied to each. Auditors check the counts against electricity use and accelerator inventory, which bound how many tokens the site could have produced, and check the prices against published price lists. Once there is a federal layer, one return serves every government.

The tax is paid in cash. Version 1 described an option for a government to take part of its share as token credits, which it could use or resell. We leave it as a refinement. The federal Royalty-in-Kind program, which took oil and gas instead of cash until Interior announced its end in 2009, shows the risks: it drew government deeply into commodity markets and might not have ensured a fair return ([US Department of the Interior, 2009](https://www.doi.gov/news/pressreleases/Salazar-Ends-Controversial-Royalty-in-Kind-Program)).

## 9. Scale, power and water

Two more levers shape how a site grows and how it treats its surroundings.

### Rewarding scale at a site

Data centers get cheaper to run as they grow, because power, cooling, fiber and staff are shared. The local layer can reward that by charging a lower rate on each added block of capacity. The community still gains, since a lower rate on more work is more revenue. Under the offset this matters less than it did in version 1, because a local discount below the credit cap goes to Washington rather than to the operator. Scale schedules therefore belong mainly to the first two phases.

### Pricing power, water and carbon

A facility that uses more of a resource per dollar of work than the average pays a charge, and one that uses less receives an equal credit. The adjustments sum to zero across the pool, so no government gains from them.

In the illustration below, water is valued at \$2 per cubic meter above its tariff:

| Facility | Work a month (millions of dollars) | Water use (liters per \$1,000 of work) | Difference from average | Adjustment a month |
|---|---|---|---|---|
| A | 10 | 100 | −425 | \$8,500 credit |
| B | 20 | 400 | −125 | \$5,000 credit |
| C | 10 | 1,200 | +675 | \$13,500 charge |
| **Pool** | **40** | **525 average** |  | **\$0** |

France's bonus-malus for new cars, begun in 2008, shows two mistakes to avoid. It paid out far more than the government projected, and its steps led carmakers to design vehicles that tested just below each one ([ICCT](https://theicct.org/practical-lessons-in-vehicle-efficiency-policy-the-10-year-evolution-of-frances-co2-based-bonus-malus-feebate-system/)). An average recomputed each period keeps the pool balanced, and a continuous price leaves no step to game.

Water pools cover a watershed or state, peak-power pools cover a grid region, and electricity and carbon pools are national. A practical value for water is the price at which the cheapest water-saving upgrade in the watershed pays for itself. Households see no change, because the charges stay among data centers. Noise is different: it is a nuisance at one site, so it belongs in the limits of Section 5, not in a pool.

### Stranded energy

West Texas shows why resource rules should work as prices rather than prohibitions. Gas at the Permian's Waha hub sold for less than nothing on 42 percent of trading days in 2024 ([EIA, 2025](https://www.eia.gov/todayinenergy/detail.php?id=64445)), and producers flare what they cannot move or sell. A ban on gas-fired data centers would not keep that gas in the ground. Used on site, it does work, pays a county and answers to an efficiency rule. Developers are already moving: in December 2026 Diamondback Energy, Vistra and Helix announced a West Texas AI data center fueled by gas from Diamondback's own wells ([World Oil, 2026](https://worldoil.com/news/2026/12/2/diamondback-vistra-helix-to-power-west-texas-ai-data-center-with-permian-gas/)). Gas certified as otherwise flared could count as carbon-free for a limited period.

Any such break should be published, tied to one base and set to expire. The same goes for the sales tax exemptions and abatements communities negotiate today.

## 10. Who pays and where

The taxpayer is the inference operator, the firm running the chips. State and local layers are owed where the chips physically sit, like an earnings tax at the workplace or a severance tax at the wellhead.

| Candidate | Role | As taxpayer |
|---|---|---|
| Facility owner | Owns the building, often leasing space | Backstop only: jointly liable if the operator defaults |
| **Inference operator** | Runs the serving software: a cloud provider, or a lab on its own or rented hardware | **Taxpayer.** Holds the token logs. Where bare machines are leased, this is the tenant, not the lessor |
| Model developer | Trains the model, which may be served on someone else's cloud | Publishes its prices; owes no tax unless it is also the operator |

A token is generated where its forward pass is computed, whatever the location of the user, the request or the stored model.

### The mobility problem

An oil well cannot move, but an inference request can be rerouted to another state in milliseconds. Three defenses apply, in order of arrival:

- **A state cap** limits the gap between counties from the first phase.
- **Facility stickiness.** Data centers take years to site, power and build, so routing can shift load among existing sites, but only a durable gap moves new capacity.
- **The offset** ends the problem for rates at or below the cap, because the operator's total is the same everywhere, provided states cannot hand the tax back (Section 4). Until phase 3, competition between states remains the design's main exposure.

Companies can move their headquarters too, along with whatever staff they still have. That does not affect this tax. It follows the machines, and with the offset the machines gain nothing by moving.

### Why not tax where the user is

A tax owed where the user is would stop routing games and fits the consumption-tax logic that some economists prefer. It fails our purposes in two ways. Business and agent pipelines often have no meaningful user location, and the host county would get nothing. User location matters in one place only, the import charge. There the test should be the customer's billing address or legal entity, and which company benefits from the use, because an internet address is easy to disguise.

### Legal constraints (for legal review)

- **Commerce Clause.** State taxes on interstate activity must have substantial nexus, be fairly apportioned, not discriminate, and relate to state services (*Complete Auto Transit v. Brady*, 1977). The closest precedent favors a local base. In 1981 the Supreme Court upheld Montana's coal severance tax of up to 30 percent, though about 90 percent of the coal went to other states ([*Commonwealth Edison v. Montana*](https://www.law.cornell.edu/supremecourt/text/453/609)). It left the rate to legislatures. Congress could still preempt local token taxes, which is the larger risk to the first phase.
- **Internet Tax Freedom Act.** Federal law bars "multiple or discriminatory" state and local taxes on electronic commerce ([CRS R43772](https://www.everycrsreport.com/reports/R43772.html)). In August 2026 the Maryland Tax Court [struck down](https://marylandmatters.org/2026/08/14/digital-ad-sales-tax-struck-down/) that state's digital advertising tax under this law, and the state has [appealed](https://marylandmatters.org/2026/09/15/state-appeals-tax-court-ruling-that-struck-down-digital-ad-tax/). A token tax would need to be treated as a tax on production at a site. The act that creates the federal floor could also settle the question by stating that creditable token taxes are allowed.
- **The offset.** *Florida v. Mellon* and *Steward Machine* support a federal tax that is the same everywhere with a credit for state taxes. Whether they reach this design is a question for counsel.
- **Zone credits.** Credits that vary by region are a harder case under the Constitution's uniformity rule than an offset that applies everywhere.
- **Exports.** The Constitution bars federal taxes on "Articles exported from any State" ([Constitution Annotated](https://www.law.cornell.edu/constitution-conan/article-1/section-9/clause-5/export-clause-and-taxes)). The Supreme Court has applied that to goods in export transit and to some closely related services ([*United States v. IBM*](https://www.law.cornell.edu/supremecourt/text/517/843), 1996). Whether AI work sold to customers abroad is covered is a question for counsel.
- **Foreign facilities.** The import charge, and the credit for allied token taxes, need review under US trade commitments.
- **Neighbor payments.** State constitutions may limit property tax credits that vary by location. Where they do, the yearly payment could be made only in cash or as a utility bill credit.

## 11. Economic effects

At labor-parity rates the token tax is small next to AI price declines and next to payroll receipts. It becomes fiscally important only if AI inference grows into a market worth trillions of dollars a year.

### Who bears the tax

While accelerators are scarce, operators cannot expand output fast and absorb much of the tax. As capacity catches up, competition passes it on to buyers, as with most excise taxes. Either way, it is small beside price trends. At the pace Epoch AI reports, the price of a fixed level of performance falls by more than the full 7.65 percent in about two weeks.

### Cascading and investment

Korinek and Lockwood warn that taxing business use of tokens cascades through supply chains, and that taxing compute deters data center building ([Brookings, 2026](https://www.brookings.edu/articles/future-tax-policy-a-public-finance-framework-for-the-age-of-ai/)). We offer three replies:

1.  **The comparison is the labor tax, not zero.** A supplier's payroll tax is built into every price its customers pay. A token tax at payroll rates makes human and machine inputs cascade alike.
2.  **It taxes use, not capacity.** Idle chips and training runs pay nothing.
3.  **It survives the hardest scenario.** An economy of AI-run firms that reinvest their surplus and report little profit or wage income would leave an income tax with almost nothing. A tax on activity still collects.

If cascading proves costly, a credit for token tax paid on business inputs would remove it, at the price of parity with payroll tax.

### How much it could raise

The table uses the illustrative rates of Section 4: 7.65 percent in total, with the full 3-point credit taken everywhere.

| Value of taxable inference a year | Total collected | States and counties keep | Washington's net | Displacement share (a quarter of the net) |
|---|---|---|---|---|
| \$0.25 trillion | \$19.1 billion | \$7.5 billion | \$11.6 billion | \$2.9 billion |
| \$0.5 trillion | \$38.3 billion | \$15 billion | \$23.3 billion | \$5.8 billion |
| \$1 trillion | \$76.5 billion | \$30 billion | \$46.5 billion | \$11.6 billion |
| \$2 trillion | \$153 billion | \$60 billion | \$93 billion | \$23.3 billion |
| \$4 trillion | \$306 billion | \$120 billion | \$186 billion | \$46.5 billion |

Even the smallest row may be larger than today's market. One estimate put the revenue of the whole generative AI industry at about \$175 billion a year in June 2026 ([Epoch AI, August 2026](https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number)). That is only a rough guide to the base, which would add the work companies do for themselves and leave out training and most work done abroad.

For scale, payroll taxes raised \$1.6 trillion in the first 11 months of fiscal 2025 ([CBO via Fox Business, 2025](https://www.foxbusiness.com/politics/federal-budget-deficit-grows-92b-nearly-2-trillion-even-trump-tariffs-increase-revenue)). The base is the great unknown. Volumes are growing fast: Alphabet's model APIs processed about 22 billion tokens a minute in July 2026, up from 16 billion a quarter earlier ([Alphabet, 2026](https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/)). A token tax is a bet that machine labor will grow to rival human labor, and it raises little if that bet is wrong.

## 12. How the roadmap compares

Against the main alternatives, the roadmap's strength is joining three things: a base that tracks the work, a share for the host and its neighbors, and a rule that stops undercutting on the tax. It can also start without Congress, though its strongest part needs one. It is weaker on simplicity, auditability, legal risk and speed.

| Approach | Tracks the work | Pays the host community | Can start without Congress | Main weakness |
|---|---|---|---|---|
| Negotiated deals today | No | Partly, deal by deal | Yes, already in place | Communities resist, and revenue is given away to win projects |
| Token excise on sellers: [H.R. 10044](https://www.congress.gov/119/bills/hr10044/BILLS-119hr10044ih.pdf), 2% of token value or 3% of revenue, rising with unemployment | Yes | No | No | The rate moves with unemployment, which has many causes |
| Electricity excise: [H.R. 10102](https://www.congress.gov/119/bills/hr10102/BILLS-119hr10102ih.pdf), 1 cent per kWh; [Tax AI Data Centers Act](https://www.warren.senate.gov/newsroom/press-releases/warren-blunt-rochester-schneider-introduce-bill-to-tax-ai-data-centers/), 10 to 20 cents | No; it taxes one input | No | No, as federal bills | The tax falls as chips do more work on less power |
| Gross receipts of data centers: [Wyden draft](https://www.finance.senate.gov/wp-content/uploads/2026/10/102326_data_center_tax_package_one-pager__technical_summary.pdf) | Partly | No | No | May push building abroad |
| Public equity stakes: [Bridgewater](https://asset-management-news.com/markets/bridgewater-35-percent-ai-token-tax-citizen-equity/), a 35% tax to buy AI equity; [Leahey](https://news.bloomberglaw.com/tax-insights-and-commentary/taxing-ai-to-help-workers-sounds-good-but-public-deserves-more) | No; tracks firm value | No | No | No local share; large purchases or a high rate |
| Taxing final consumers of AI: [Korinek and Lockwood](https://www.brookings.edu/articles/future-tax-policy-a-public-finance-framework-for-the-age-of-ai/); [Tax Policy Center](https://taxpolicycenter.org/briefs/taxing-artificial-intelligence) | Partly | No | Depends on design | Host county gets nothing; under Korinek and Lockwood, business and agent work goes untaxed |
| Data center dividends: [Bitcoin Policy Institute](https://www.foxnews.com/politics/proposal-would-pay-homeowners-data-center-dividends-counter-growing-backlash) | No; tracks assessed property | Yes, residents directly | Yes, where state law allows | No new revenue, and a base that depreciates |
| **This roadmap** | Yes | Yes, with a set share for the nearest homes | Yes, for the first two phases | A complex end state; exposed to undercutting until the federal floor |

Two comparisons deserve more than a row.

**One resource or the work.** Cooling can trade water for electricity, so a tax on electricity alone rewards the thirstier design ([Alston, Love and Haider, 2026](https://arxiv.org/abs/2609.25437)). Taxing the value of the work is neutral among inputs, and Section 9 prices each resource separately.

**Profits or the work.** Profits can be moved by bookkeeping, and work done at a site cannot. The European Commission found that Irish tax rulings let Apple's effective rate on European profits fall to 0.005 percent in 2014 ([European Commission, 2016](https://ec.europa.eu/commission/presscorner/detail/en/ip_16_2923)), and the EU's highest court confirmed the decision in 2024 ([Court of Justice, 2024](https://curia.europa.eu/jcms/upload/docs/application/pdf/2024-09/cp240133en.pdf)). The tokens a site served, at posted prices, are a matter of record. The price of that clarity is that a token tax misses profits earned further along, as Section 8 concedes.

## 13. Where it could fail

The design has real weaknesses. The table lists the ones we think matter most, how serious each is, and what softens it.

| Weakness | How serious | What softens it |
|---|---|---|
| **States undercut one another before the federal floor exists** | High in phases 1 and 2 | A cap in state law, a model act adopted by several states together, and a floor that does not wait for displacement |
| **Congress never acts, or acts too late** | High if displacement is fast | A standby full layer enacted in advance; the earlier phases stand on their own |
| **The first phase is the legally riskiest** | Moderate to high, after Maryland's loss | Frame the tax as one on production at a site; let the federal floor confirm it |
| **The base moves out of reach**, onto phones and laptops or into the profits of AI users | Growing | None in the design for devices; a profits tax or public stake would have to follow the second |
| **Congress later cuts the credit** | Moderate; it happened to the estate tax | State taxes that stand on their own statutes |
| **Hosts resist the full federal layer** once they are winning | Moderate | Hosts keep their whole credit, and the displacement share comes only from Washington's part |
| **Neighbor payments miss the real losers**, or are seen as hush money | Moderate | Published rights set before a project is proposed; no payment depends on supporting it; limits apply to everyone |
| **Training sites and data centers that run no AI owe nothing**, though they bring the same noise and demand | High in the first phase | A minimum neighbor payment written into the host agreement |
| **Politicians steer the money** | Moderate | Formulas in law, published figures, and a neighbor share that goes straight to properties |
| **The displacement formula pays for losses AI did not cause** | Moderate | Multi-year averages and a focus on exposed industries; some error will remain |
| **It is complex** | High at the end state | Each layer arrives with its own problem, on one return |
| **Exported AI work pays while foreign rivals' may not** | Moderate | A choice for parity with payroll tax, which also falls on work sold abroad, if the Constitution's export rule allows it (Section 10) |

Several ways to game the tax also have answers:

| Attempt | Defense | What is left |
|---|---|---|
| Post a low price and earn through subscriptions or private contracts | Genuine-offer test; revenue floor (Section 7) | Moderate: offers that exist only on paper need policing |
| Undercount tokens | Electricity and chip inventory bound plausible output | Moderate where sites also run non-AI loads |
| Relabel inference as training | Synthetic data and rollouts taxed by default | Pressure to widen the exemption |
| Buy AI through a foreign subsidiary | Import charge follows the company that benefits | Moderate: hard cases will be argued |
| Buy homes near a site before it is announced | One-time payment limited to those who held title for some time, such as a year, before the project was public | Low for the one-time payment, if the date is well documented. The yearly payment still goes with the house |
| Move in for the payment alone | Allowed in existing homes: the yearly payment is meant to attract people who do not mind. Homes without a building permit when the project became public do not qualify, except for a share of what a later expansion adds | Small, though some may build in the hope of an expansion |
| A state collects the tax, then returns it to the operator as a grant or tax break | No federal credit for tax handed back; incentives published (Section 4) | Moderate: a break with no formal link to the tax is hard to catch |

Calling tokens "machine labor" is an analogy for the tax base, not a legal status. The taxpayer is the firm that runs the chips. Nothing in the design treats a model as a worker, a taxpayer or a rights-holder.

### The strongest objection

The best case against the tax is that it arrives too early. If AI mostly complements workers for the next decade, a token tax slows useful adoption while the labor base holds up. The phases are the answer. The first pays for costs that exist today at the site. The federal floor adds nothing in states that already take part. The full layer, the part justified by displacement, waits until displacement shows.

A harder version of the objection is that waiting for proof means acting late. We think the resolution is to write the full layer now and switch it on later. A rule is easiest to agree on while it looks as though it may never be needed.

## 14. A scenario: Larkspur County, 2037

*This section is fiction, written to make the mechanism concrete. Larkspur County and every figure in it are invented.*

On the first business day of May, the Larkspur County treasurer opens the quarterly token figures for the three data centers on the county's eastern edge. Together they produced \$400 million of work in the first quarter. The operators owe \$30.6 million on it. The county keeps \$8 million, the state \$4 million, and Washington the remaining \$18.6 million.

The county's layer came first, in 2028. For three years it was a nervous arrangement. Two neighboring counties, and then a neighboring state, set their rates at zero to lure the next facility. Then Congress passed the floor, and the zero rates stopped being much of a discount. The neighboring state held out for two sessions before its legislature noticed how much it was sending to Washington.

A tenth of the county's money never reaches the general fund. It goes to the 180 homes within a mile as a yearly payment, which most owners take as a credit on their property tax bills. What is left once each home reaches its cap pays for buyouts. Ellen Marsh, who can see the cooling towers from her kitchen, has kept her house and complains about them at every meeting. Her former neighbor took the buyout. His lot is now a greenhouse, heated by the building Ellen dislikes, and it sells her tomatoes.

Four hundred miles away, a city that hosts no data centers has lost a third of its insurance jobs. Its state receives a displacement payment each quarter. The mayor says it covers about half of what the city needs, and that the formula was two years late in noticing.

Not everyone in Larkspur is satisfied either. The county drew its zone with a hard edge, and families just outside the one-mile line want it moved. Operators are lobbying to reclassify reinforcement-learning rollouts as training. And the ten-year rate lock on the oldest facility expires next year, so for the first time in a decade, both sides are checking what the other can do without them.

## 15. Details left to negotiation

Every figure in this paper is an illustration, not a proposal. The table names the main open details and who would settle them.

| Detail | Settled by |
|---|---|
| Federal rates, the credit cap, and the size of the floor | Congress |
| What counts as handing the tax back | Congress |
| How the state and its counties split the room under the cap | State legislatures |
| The neighbor zone, the share, the cap on each home's yearly payment, the cutoff dates, and the tenant's part | State minimums, then county ordinance |
| Buyout terms, setbacks, noise limits and the minimum neighbor payment | Host agreements, within state law |
| The displacement share, its formula, and which industries count as exposed | Congress |
| The trigger for the full federal layer, and the rule for early figures | Congress |
| Whether part of the federal share builds a citizen fund | Congress |
| Reference prices, the genuine-offer test, and the treatment of free and flat-fee plans | State revenue departments first, then Treasury |
| The import charge, and credit for allied token taxes | Congress, within trade commitments |
| Zone boundaries and allotments | Federal, state and local governments |
| Resource values and pool boundaries | Water authorities, grid operators and EPA |
| Tribal layers and their credit | Tribal governments and Congress |
| Length of the rate lock, and notice for changes | State legislatures |
| A small-company allowance, such as an untaxed first block of work each year, and how it reaches startups that run on someone else's cloud | Congress, with states for their own layers |

### Research that would strengthen the case

- A model of how state and county rates would settle with and without the offset, at different credit caps.
- Better evidence on home values near data centers, by distance, size and noise, over more than two years.
- A test of the displacement formula on past shocks, to see how much of what it pays for would have been the wrong cause.
- A legal analysis under the Commerce Clause, the Internet Tax Freedom Act, state uniformity clauses and US trade commitments.

### A question for readers

Which part would break first: the federal credit, the neighbor share, the trigger, or the tax base? I have spent a good deal of time on this and would like to know what I am missing.

## References

- ABC News/Washington Post/Ipsos (2026). [Most Americans say AI is bad for society, oppose more data centers](https://abc7news.com/story/most-americans-say-ai-is-bad-society-oppose-more-data-centers-abcpostipsos-poll/19964027/). Poll conducted October 9-13, 2026.
- Alphabet (2026). [Q2 2026 earnings call: remarks from our CEO](https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/). July 22, 2026.
- Alston, G., Love, N. and Haider, R. (2026). [Data center cooling choices shift water impacts across the grid: an integrated water-energy model for sustainable data center development](https://arxiv.org/abs/2609.25437). arXiv:2609.25437.
- Anthropic (2026). [Pricing, Claude Platform Docs](https://platform.claude.com/docs/en/about-claude/pricing). Accessed December 2026.
- ASMN Research (2026). [Bridgewater proposes 35% AI token tax to fund citizen equity](https://asset-management-news.com/markets/bridgewater-35-percent-ai-token-tax-citizen-equity/). October 6, 2026.
- Ballotpedia. [Election results, 2026: U.S. Congress](https://ballotpedia.org/Election_results,_2026:_U.S._Congress). Accessed December 2026.
- Belchez, A. (2026). [De Soto OKs incentives for \$7.5B data center](https://johnsoncountypost.com/2026/12/10/digital-realty-data-center-de-soto-303639/). Johnson County Post, December 10, 2026.
- Brookings (2026). [New evidence on data center employment effects](https://www.brookings.edu/articles/new-evidence-on-data-center-employment-effects/).
- Bureau of Labor Statistics. [Quarterly Census of Employment and Wages: overview](https://www.bls.gov/cew/overview.htm). Accessed December 2026.
- *Commonwealth Edison Co. v. Montana*, [453 U.S. 609](https://www.law.cornell.edu/supremecourt/text/453/609) (1981).
- Congress.gov (2026). [H.R. 10044, AI Tax and Work Protection Act](https://www.congress.gov/119/bills/hr10044/BILLS-119hr10044ih.pdf). Introduced August 6, 2026.
- Congress.gov (2026). [H.R. 10102, Data Center Community Reinvestment Act](https://www.congress.gov/119/bills/hr10102/BILLS-119hr10102ih.pdf). August 2026.
- Congressional Research Service (2026). [Taxing AI: alternative approaches](https://www.everycrsreport.com/reports/R49520.html). Report R49520, November 18, 2026.
- Congressional Research Service. The Internet Tax Freedom Act: In Brief. Report [R43772](https://www.everycrsreport.com/reports/R43772.html).
- Congressional Research Service (2025). [An introduction to the Low-Income Housing Tax Credit](https://www.everycrsreport.com/reports/RS22389.html). Report RS22389, updated July 11, 2025.
- Congressional Research Service (2023). [The Pillar 2 global minimum tax: implications for US tax policy](https://www.everycrsreport.com/reports/R47174.html). Report R47174, September 22, 2023.
- Constitution Annotated. [Export Clause and taxes](https://www.law.cornell.edu/constitution-conan/article-1/section-9/clause-5/export-clause-and-taxes). Article I, Section 9, Clause 5.
- Cooper, J. A. (2006). [Interstate competition and state death taxes: a modern crisis in historical perspective](https://core.ac.uk/download/71932542.pdf). *Pepperdine Law Review*, vol. 33, p. 835.
- Court of Justice of the European Union (2024). [Press release 133/24, Case C-465/20 P, *Commission v Ireland and Others*](https://curia.europa.eu/jcms/upload/docs/application/pdf/2024-09/cp240133en.pdf). September 10, 2024.
- Energy Information Administration (2025). [Natural gas spot prices fell across key regional trading hubs in 2024](https://www.eia.gov/todayinenergy/detail.php?id=64445). Today in Energy, February 3, 2025.
- Epoch AI (2026). [An update on AI's most important number](https://epoch.ai/gradient-updates/an-update-on-ais-most-important-number). August 27, 2026. Quotes Exponential View's estimate of industry revenue.
- Epoch AI (2026). [The plunging price of thought](https://epoch.ai/publications/the-plunging-price-of-thought). September 22, 2026.
- European Commission (2016). [State aid: Irish tax treatment of Apple is illegal](https://ec.europa.eu/commission/presscorner/detail/en/ip_16_2923). August 30, 2016.
- EY (2026). [OECD releases 'side-by-side' arrangement exempting US multinationals from most Pillar Two global minimum tax rules](https://taxnews.ey.com/news/2026-0115-breaking-tax-news-oecd-releases-side-by-side-arrangement-exempting-us-multinationals-from-most-pillar-two-global-minimum-tax-rules). January 5, 2026.
- *Florida v. Mellon*, [273 U.S. 12](https://www.law.cornell.edu/supremecourt/text/273/12) (1927).
- Federal Aviation Administration (1998). [Final policy on Part 150 approval of noise mitigation measures](https://www.faa.gov/sites/faa.gov/files/airports/resources/federal_register_notices/environmental_63fr16409.pdf). *Federal Register*, vol. 63, p. 16409, April 3, 1998.
- Fox Business (2025). [Federal budget deficit grows \$92B to nearly \$2T](https://www.foxbusiness.com/politics/federal-budget-deficit-grows-92b-nearly-2-trillion-even-trump-tariffs-increase-revenue). September 12, 2025. Reports CBO's 11-month FY2025 payroll tax total.
- George Mason University (2025). [Study: home prices are higher when the house is near a data center](https://schar.gmu.edu/news/2025-11/study-home-prices-are-higher-when-house-near-data-center). November 10, 2025.
- ICCT. [Practical lessons in vehicle efficiency policy: the 10-year evolution of France's CO2-based bonus-malus (feebate) system](https://theicct.org/practical-lessons-in-vehicle-efficiency-policy-the-10-year-evolution-of-frances-co2-based-bonus-malus-feebate-system/).
- Internal Revenue Service. [Topic no. 751, Social Security and Medicare withholding rates](https://www.irs.gov/taxtopics/tc751).
- Kaplan, J. et al. (2020). [Scaling laws for neural language models](https://arxiv.org/abs/2001.08361). arXiv:2001.08361.
- Korinek, A. and Lockwood, L. M. (2026). [The future of tax policy: a public finance framework for the age of AI](https://www.brookings.edu/articles/future-tax-policy-a-public-finance-framework-for-the-age-of-ai/). Brookings, January 8, 2026.
- Leahey, A. (2026). [Taxing AI to help workers sounds good, but public deserves more](https://news.bloomberglaw.com/tax-insights-and-commentary/taxing-ai-to-help-workers-sounds-good-but-public-deserves-more). Bloomberg Law, August 18, 2026.
- Loudoun County, Virginia. [Data center dashboard](https://www.loudoun.gov/6439/Data-Center-Dashboard) and [Data centers: the Loudoun story](https://www.loudoun.gov/6408/Data-Centers-The-Loudoun-Story). Accessed December 2026.
- Maryland Matters (2026). [Digital ad sales tax struck down by court](https://marylandmatters.org/2026/08/14/digital-ad-sales-tax-struck-down/). August 14, 2026. The [appeal](https://marylandmatters.org/2026/09/15/state-appeals-tax-court-ruling-that-struck-down-digital-ad-tax/) was reported on September 15, 2026.
- Metropolitan Airports Commission (2019). [2019 report, noise mitigation page](https://metroairports.org/flipbook/2019/inc/html/14.html).
- Metropolitan Airports Commission (2026). [MSP 2025 annual noise contour report](https://www.lrl.mn.gov/docs/2026/other/261018.pdf).
- Minnesota House Research. Michael, J. (2006). [State estate, inheritance, and gift taxes five years after EGTRRA](https://www.house.mn.gov/hrd/issinfo/stn_estate.pdf). *State Tax Notes*, December 25, 2006.
- Nolette, V. (2026). [Community benefits agreements and data center development](https://blogs.law.columbia.edu/climatechange/2026/05/28/community-benefits-agreements-and-data-center-development/). Columbia Law School Climate Law Blog, May 28, 2026.
- Nomani, A. Q. (2026). [Proposal would pay homeowners 'data center dividends' to counter growing backlash](https://www.foxnews.com/politics/proposal-would-pay-homeowners-data-center-dividends-counter-growing-backlash). Fox News, September 9, 2026. Reports a Bitcoin Policy Institute report.
- Ohio Department of Taxation (2009). [Municipal income tax](https://dam.assets.ohio.gov/image/upload/tax.ohio.gov/communications/publications/brief_summaries/2009_brief_summary/municipal_income_tax.pdf). Brief summary of major state and local taxes.
- OpenAI. [What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them). Accessed December 2026.
- Parry, H. (2026). [Article on home values near AI data centers](https://www.newsweek.com/ai-politics/ai-data-center-property-value-communities-at-risk-12580464). Newsweek, October 19, 2026. Reports the Loudoun County study and housing density near data centers.
- Patel, E. S. and Mathur, A. (2026). [Taxing artificial intelligence](https://taxpolicycenter.org/briefs/taxing-artificial-intelligence). Tax Policy Center, October 27, 2026.
- Petrov, A. et al. (2023). [Language model tokenizers introduce unfairness between languages](https://arxiv.org/abs/2305.15425). arXiv:2305.15425.
- Pew Research Center (2026). [Americans' views of data centers have turned more negative](https://www.pewresearch.org/short-reads/2026/09/22/americans-views-of-data-centers-have-turned-more-negative/). September 22, 2026.
- Price, C. C. and Suresh, A. (2026). [Federal revenue when AI replaces labor](https://www.rand.org/pubs/research_reports/RRA4980-1.html). RAND RR-A4980-1, August 25, 2026.
- Realtor.com (2026). [Americans aren't moving toward data centers, data centers are coming to them](https://www.prnewswire.com/news-releases/americans-arent-moving-toward-data-centers-data-centers-are-coming-to-them-realtorcom-report-finds-302847528.html). Press release, August 11, 2026.
- Schlauch, G. and Greenhill, S. (2026). [Data centers lower nearby housing values](https://escholarship.org/uc/item/2z83c21b). Energy Institute at Haas, Working Paper 366, September 2026. Not peer reviewed.
- Senate Finance Committee, Ranking Member Wyden (2026). [Data center tax package: one-pager and technical summary](https://www.finance.senate.gov/wp-content/uploads/2026/10/102326_data_center_tax_package_one-pager__technical_summary.pdf). October 2026.
- Statehouse News Bureau (2026). [How every data center-related ballot measure fared in Ohio](https://www.statenews.org/section/the-ohio-newsroom/2026-11-10/heres-how-every-data-center-related-ballot-measure-fared-in-ohio). November 10, 2026.
- *Steward Machine Co. v. Davis*, [301 U.S. 548](https://www.law.cornell.edu/supremecourt/text/301/548) (1937).
- Tanenbaum, M. (2026). [Article on a developer's payment offer to Hazle Township households](https://www.phillyvoice.com/data-centers-pennsylvania-poconos-payments-northpoint/). PhillyVoice, September 29, 2026.
- Tax Foundation (2026). [Property taxes by state and county, 2026](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/). March 2026.
- TechTimes (2026). [Casar's AI token tax would end payroll subsidy for automation, fund new WPA](https://www.techtimes.com/articles/324177/20260812/casars-ai-token-tax-would-end-payroll-subsidy-automation-fund-new-wpa.htm). August 12, 2026.
- TechTimes (2026). [Palm Beach rejects 600 MW AI campus, forcing investors to rethink Sunbelt bet](https://www.techtimes.com/articles/320963/20260719/palm-beach-rejects-600-mw-ai-campus-forcing-investors-rethink-sunbelt-bet.htm). July 19, 2026.
- Texas Comptroller of Public Accounts. [Natural gas production tax](https://comptroller.texas.gov/taxes/natural-gas/).
- UK Department for Energy Security and Net Zero (2026). [Bill discounts for new transmission network infrastructure: scheme design update](https://www.gov.uk/government/publications/bill-discounts-for-transmission-network-infrastructure-scheme-design-update/scheme-design-for-bill-discounts-for-new-transmission-network-infrastructure-update). July 27, 2026.
- UK Department for Energy Security and Net Zero (2026). [Bill discounts for transmission network infrastructure: government response](https://www.gov.uk/government/consultations/scheme-design-for-bill-discounts-for-new-transmission-network-infrastructure/outcome/scheme-design-for-bill-discounts-for-transmission-network-infrastructure-government-response-accessible-webpage). Updated March 24, 2026.
- *United States v. International Business Machines Corp.*, [517 U.S. 843](https://www.law.cornell.edu/supremecourt/text/517/843) (1996).
- US Code. [26 U.S.C. § 901(i)](https://www.law.cornell.edu/uscode/text/26/901), taxes used to provide subsidies, and [26 U.S.C. § 3302(b)](https://www.law.cornell.edu/uscode/text/26/3302), additional credit for unemployment tax.
- US Department of the Interior (2009). [Salazar ends controversial Royalty in Kind program](https://www.doi.gov/news/pressreleases/Salazar-Ends-Controversial-Royalty-in-Kind-Program). September 16, 2009.
- Vanderbilt Policy Accelerator (2026). [34 ways to tax AI](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/412/2026/10/21184136/34-Ways-to-Tax-AI.pdf). October 2026.
- Warren, E., Blunt Rochester, L. and Schneider, B. (2026). [Tax AI Data Centers Act: press release](https://www.warren.senate.gov/newsroom/press-releases/warren-blunt-rochester-schneider-introduce-bill-to-tax-ai-data-centers/). December 15, 2026.
- West Virginia Legislature. [W. Va. Code § 11-15B-35, Local rate and boundary changes](https://code.wvlegislature.gov/11-15B-35/). Accessed December 2026.
- World Oil (2026). [Diamondback, Vistra, Helix to power West Texas AI data center with Permian gas](https://worldoil.com/news/2026/12/2/diamondback-vistra-helix-to-power-west-texas-ai-data-center-with-permian-gas/). December 2, 2026.
