<!-- Saved from https://tomhsyu.substack.com/p/how-should-applied-ai-services-be on 2026-12-27. Images replaced by [IMAGE]. -->
# How should applied AI services be priced?

*What contract theory says about consulting fees, and why attribution, not measurement, is the real constraint.*

TLDR: A new paper by Brynjolfsson and Petropoulos maps how consulting should be priced based on what clients can observe. AI makes the usual billable hours less informative and outcomes easier to measure, which pushes pricing toward outcome-based fees and hybrids (e.g., a fixed base fee plus a bonus tied to results). But measuring an outcome is not the same as attributing it, and most engagements likely cannot do the attribution cleanly enough to price purely on outcomes.
In "[Pricing Consulting Services in the Age of Agentic AI](https://digitaleconomy.stanford.edu/app/uploads/2026/08/AI_Agents_and_Consulting_Service_Pricing.pdf)", Erik Brynjolfsson and Georgios Petropoulos address how consultancies should price their services using a framework based on [principal-agent contract theory](https://en.wikipedia.org/wiki/Principal%E2%80%93agent_problem). Their answer is a strategy map with two dimensions: 1/ **input cost observability** — “how precisely the client can observe the true cost of the consultant’s inputs” and 2/ **outcome observability** — “how precisely the client can verify the results of the consultant’s work”, which is not only about measurement but also **attribution **(more on this later). Visually: 

[IMAGE]
Simply put, the sensible contract structure depends on where the given engagement falls on the aforementioned two dimensions:

- **Time-based (costs visible, outcomes not):** Bill hours times a rate. The client can verify the hours but cannot tie pay to results, so inputs are the only useful signal.

- **Project-based (both visible):** Charge a fixed fee for a defined scope. The consultant knows the cost well enough to commit to a price, and the client can judge the work by whether the deliverable is satisfactory.

- **Access-based (neither visible):** Charge a flat retainer for being available. 

- **Outcome-based (outcomes visible, costs not):** Tie the fee to results, such as cost savings or revenue lift. The consultant takes on more risk, as its comp is directly tied to realized performance. 

- **Hybrid (the middle):** Combine a base fee with pay tied to inputs, outcomes, or both, with more weight on the cleaner signal. 

Effect of AI: Augmentation and ProductizationSo how does AI affect the pricing on this strategy map? Brynjolfsson and Petropoulos focus on the following two aspects:

- **Augmentation**: consultants use AI in their own work. While the form of deliverables remains the same (e.g., clients get the same decks, dashboards, etc.), the effort required to produce them drastically changes, which is largely invisible to clients (i.e., the input cost observability decreases). *“This directional shift implies that in the post-augmentation era, **optimal pricing increasingly looks like a hybrid scheme** that combines a base fixed fee, tied to access or to project-specific arrangements, with outcome-linked bonuses”* (p. 14).

- **Productization**: consultants leave AI agents running inside the client. The agents can log what they do, improving outcome measurement, thereby moving pricing to the right (x-axis).

[IMAGE]
But there is an important nuance with the second push from productization. Suppose a consultant deploys a support agent and ticket volume falls 20%. The logs can perfectly record that drop. However, such records alone cannot say how much of it came from the consultant’s agent vs. the product fix that might have shipped the same month. As the authors noted, *"no amount of instrumentation resolves the confound"* (p. 16), and, **more importantly**, **the lack of attribution renders outcome-based pricing infeasible**. After all, no client in their right mind would sign a contract that pays fees on outcomes they cannot cleanly attribute to the consultant’s deliverable. 
Current trends among firms selling AI-based services look broadly consistent with the map. Palantir moved from project work toward a mix of subscription, usage, and, in some contracts, outcome-linked fees. Salesforce prices “Agentforce” as a hybrid of seats and usage credits, with pay-per-resolution for its Help Agent. The paper also notes that McKinsey disclosed [roughly a quarter of its global fees](https://www.aol.com/news/ai-reshaping-mckinsey-makes-money-115132273.html) coming from outcome-based contracts.
It’s the attribution, stupidThat was my first reaction as I read the paper, as I had also naively fixated on measurement/telemetry when it came to outcome observability. Indeed, attribution, not measurement, is more likely to be the binding constraint for unlocking outcome-based pricing. Whether it binds will necessarily depend on the type of engagement.
Take energy contractors, who guarantee a building’s savings and get paid on them. Measuring those savings costs only about 2% of the guaranteed amount across [178 U.S. federal projects](https://www.energy.gov/sites/prod/files/2019/02/f59/business-case-mv-espc_0.pdf). Energy use has a clear baseline (last year’s bill), and few other things that could explain the drop, so charging on outcomes is relatively straightforward.
Advertising is a different story. It has plenty of data and can run controlled experiments, which is more than most consulting engagements can do. Yet when two economists looked at [25 large ad experiments](https://ideas.repec.org/a/oup/qjecon/v130y2015i4p1941-1973.html), the results were usually so imprecise that the advertiser could not tell a campaign that made good money from one that lost it. If attribution is this hard for ads, it is likely harder for most consulting work; an ad campaign can be randomized across thousands of customers, while a strategy project or a company-wide AI rollout usually has one client/rollout without a control group.
That doesn’t mean it is impossible. Consider AI deployed on a narrow, repetitive task. When one software company rolled out an AI assistant to about 5,000 support agents in stages, [researchers](https://www.nber.org/system/files/working_papers/w31161/w31161.pdf) could compare those who had it with those still waiting, and found that issues resolved per hour rose 14%, the incrementality of which was cleanly attributable to the AI assistant. 
So how do you gauge attributability before pricing on outcomes? I would ask four questions:
- **Is there a baseline?** The metric should already be tracked before the work starts, like last year’s energy bill.

- **Is there a comparison group?** Some teams, sites, or customers should go without the tool for a while (jargon = control group).

- **What else is changing?** A product launch, a reorg, or a new pricing plan in the same quarter can move the same metric.

- **Is the expected effect large relative to the metric’s usual swings?** This is where ads struggle: sales move so much on their own that even a good campaign is hard to detect.

If the answers are mostly favorable, tying a large share of the fee to outcomes is reasonable. If they are mixed, a hybrid with a modest bonus could be a safe option. If there is neither a baseline nor a comparison group, stick with a project fee or a retainer. **My conjecture: most consulting engagements land in the last two groups, so “pure” outcome-based pricing will likely remain the Bigfoot of the consulting world: much discussed, rarely seen, leaving hybrids as the more common ones.  **
[Leave a comment](https://tomhsyu.substack.com/p/how-should-applied-ai-services-be/comments)
