# In-depth summary: "Competition in Generative AI: Evidence from Consumer Demand"

Mark Egan (HBS & NBER), Dominic Russel and Claire Shi (HBS / Harvard Economics), Vincent Yao (Georgia State). HBS Working Paper 27-037 / NBER w35953, dated October 16, 2026. *Read from the full PDF.*

*Reading time: about 13 minutes.*

---

## The one-paragraph version

Card data on 174 million Americans shows that paying for AI is still niche. In April 2026, 2.9% of consumers paid for ChatGPT, Claude, Gemini or Grok. Those who pay are on entry-level $20–30 plans, and they churn far faster than they do from Netflix or Spotify. Many paid for two services at once, but that is fading, and people jump to whichever provider just shipped a better model. A structural demand model explains why. People differ a lot in how much they want AI, but someone who values ChatGPT almost always values Claude too (correlation 0.89). The services have turned from complements into substitutes, and demand is very price-elastic (about −4.6). Unless one provider pulls clearly ahead on quality, consumers, not providers, keep most of the value. Small rivals matter too: Anthropic, with a 0.5% share, measurably restrains OpenAI's pricing.

---

## 1. The research question

**As the consumer AI market matures, can providers sustain market power?**

The answer depends on demand: how differentiated consumers think the services are, and how readily they switch. The authors break that into concrete questions. Who pays? How long do they stay? Are the services substitutes or complements? How sensitive are consumers to price and quality? And who captures the surplus?

**The conceptual knot the paper unties.** Many people pay for both ChatGPT and Claude. There are two very different reasons that could happen:
- **Correlated tastes:** some people just love AI and buy everything, even though the products are substitutes.
- **Complementarity:** Claude is genuinely more valuable *because* you also have ChatGPT (e.g., one for code, one for writing).

Complementarity softens competition and supports higher prices. Correlated tastes with substitutability intensifies it. Telling them apart is the paper's main technical contribution, and it is what drives the competition conclusions.

**Why it matters.** Valuations, antitrust and every AI firm's business model depend on whether this market looks like search (winner takes most) or like a commodity. The prior evidence was surveys (about half of U.S. adults have *used* gen AI) and API-side data (Demirer et al. 2025 on OpenRouter/Azure, showing falling prices and turnover). This is the first revealed-preference panel of *paid consumer* choices across providers.

---

## 2. Method and data

### Data

- **Fiserv** de-identified card transactions: **January 2021 to April 2026**, 114 billion transactions, 719 million cards, **174 million consumers**. The baseline restricts to consumer-months with at least 20 transactions (likely primary cards), leaving **82 million consumers**.
- Each transaction has its date, amount, merchant, and anonymized card and person IDs. Demographics are age, income group and ZIP code.
- **AI payments** are identified from merchant names, for four providers: **OpenAI, Anthropic, Google, xAI**.
- **Benchmarks** in the same data: Netflix, Spotify, NYT, Grammarly, Chegg, Midjourney, Adobe.
- **Model quality:** the **Epoch Capabilities Index (ECI)** for each provider's frontier model by month.
- **Prices** from announcements and archived pages. Entry-level plans are **$19.99–$30** throughout.
- **Excluded by design:** free accounts and **enterprise accounts**. Consumer subscriptions are still a large business: about **75% of OpenAI's revenue in 2024 and 60% in early 2026**, and about **20% of Anthropic's**. The authors also note that consumer use matters for model improvement, because providers generally don't train on enterprise data.
- **Disclosure:** Yao is a paid Fiserv consultant, and Yao and Egan sit on Fiserv's (unpaid) advisory council.

### Descriptive measures

- **Multihoming index:** the log-odds ratio of joint use, log[(both × neither)/(only A × only B)]. Zero means independent adoption.
- **Retention:** the share still paying *k* months after a first purchase (transactions under $50, to drop annual plans).
- **Switching around releases:** the share of last month's Anthropic-only payers who pay for OpenAI this month (and vice versa), regressed on indicators for a frontier-ECI improvement in the current and prior two months.

### The structural model

- **Demand (Gentzkow 2007, with BLP-style heterogeneity).** Each quarter, each consumer chooses a **bundle**: nothing, one of the four services, or any pair (10 non-empty bundles; fewer than 0.05% ever use three or more). Utility is the sum of:
  - a provider-quarter mean utility (δ);
  - a persistent consumer-specific taste for each provider (θ), **multivariate normal with an unrestricted covariance**, which is where "people who like ChatGPT also like Claude" lives;
  - a bundle term (Γ), positive for complements and negative for substitutes, **varying by quarter**, plus consumer-specific dispersion (γ);
  - a logit shock.
- **Estimation:** simulated maximum likelihood on the quarterly panel, **2024Q1–2026Q1**, for consumers active in all nine quarters. That is 96 parameters, estimated by L-BFGS.
- **Identification intuition:**
  - Persistence in one person's choices identifies taste dispersion.
  - Co-adoption across providers identifies taste correlation.
  - **Complementarity vs. correlated tastes:** if two products are complements, the same person buys *both or neither* in the same periods. If it's correlated taste, a high-AI person stays in the market but **flips between single- and multi-homing as relative quality changes**, e.g. around releases.
- **Price and quality sensitivity (second stage).** The authors regress the recovered mean utilities on price and ECI quality. **OpenAI, Anthropic and Google never changed their entry price in the sample**, so the only within-provider price variation is **xAI's** increases (Premium+ $16 → $22 in Dec 2024, then SuperGrok at $30 in Feb 2025). They instrument price with an xAI-post-2025Q1 dummy. *This is the paper's thinnest point. Keep it in mind for the −4.6.*
- **Supply:** differentiated-products **Bertrand–Nash pricing**, where firms know consumers buy bundles. Marginal costs are backed out from the first-order conditions. A **dynamic extension** adds learning by doing: more users today means better models tomorrow, which justifies lower prices now.

---

## 3. Key results

### 3a. Adoption is small, rich, young, coastal

- **2.9%** of consumers paid for at least one of the four in April 2026. Scaled to U.S. cardholders, that is **over 6 million people**, about the WSJ and The Economist combined, or two-thirds of YouTube TV.
- **OpenAI 2.4%**, **Anthropic 0.5%**. Anthropic's paying share **tripled between January and April 2026**, after Claude 4.6 (the authors also credit Claude Code).
- People earning over $200K are **1.7×** as likely to pay as those under $50K. **3.5%** of under-55s pay vs. **1.9%** of over-55s. In the top quartile of ZIP codes by college attainment, 4.3% pay, vs. under 2% in the bottom quartile.
- Geography: highest in California, Washington, Florida, the Mid-Atlantic, and metros like SF, DC and Austin. The ZIP code containing HBS reaches **38%**.

### 3b. Multihoming is high but falling

- Share of Anthropic payers who also pay OpenAI: **44% (June 2024) → 28% (April 2026)**. OpenAI payers who also pay Anthropic: about 6%.
- The multihoming index for OpenAI–Anthropic fell from **5.2 to 2.9**, meaning joint use went from about **181×** to **18×** what independent adoption would predict. Other pairs show the same direction.
- The authors' reading: as each product became general-purpose, people stopped needing two.

### 3c. Churn is high

- **Retention after first purchase:** OpenAI 77% at one month, 65% at three, 55% at six, and **about 45% at 12**. Anthropic and xAI are about 65/50/40 at 1/3/6 months, and Anthropic **about 30% at 12**. Google is the lowest.
- **Benchmarks in the same data:** Netflix and Spotify have **about 70%** annual retention and over 80% at three months. NYT is 70% at three months.
- **Month-to-month retention, all payers (April 2026):** OpenAI 87%, Anthropic and Google 78%, xAI 66%. Netflix and Spotify are about 95%.

### 3d. Releases move customers

- A frontier-ECI improvement raises switching to or adding that provider by **0.69 pp in the release month (+25%)** and **0.63 pp the next month (+23%)**, with nothing by month two. Bigger capability jumps go with more switching.
- Side evidence: **Chegg collapsed** after ChatGPT, and Midjourney fell after ChatGPT added image generation. Grammarly and Adobe held up.

### 3e. Structural estimates

- **Price elasticity about −4.6** (price coefficient −0.22): a 10% price rise cuts demand by 46%.
- **Quality matters:** going from GPT-4 (Mar 2023) to GPT-5.5 (Apr 2026) is worth about **$25/month** to the average consumer.
- **Vertical gap:** the average consumer would pay a **$10/month premium for OpenAI over Anthropic** (2026Q1).
- **Big heterogeneity in *wanting AI*:** the top vs. bottom quartile of ChatGPT taste differ by **$37/month**.
- **Little heterogeneity in *which AI*:** taste correlation **OpenAI–Anthropic 0.89**, with the lowest pair (OpenAI–Google) still **0.55**. xAI and Google users look like somewhat separate segments. Gemini is often bundled with Google One.
- **Complements → substitutes:** OpenAI–Google began as complements and became substitutes. OpenAI–Anthropic were **always substitutes, and increasingly so** (Γ = −6.44, vs. −0.90 for OpenAI–Google). Holding tastes fixed, the probability that a Claude user also has ChatGPT **fell 83%** over the sample. **Multihoming was correlated taste, not complementarity.**

### 3f. Welfare and margins

- Consumer surplus from paid AI: **$1.09 per consumer per quarter** (up **five-fold** in two years). Among payers that is **$35/quarter**, of which $26 comes from OpenAI and $4 from Anthropic. **The top decile of OpenAI taste captures over 97% of surplus.**
- **Markups (static):** OpenAI about **$12/month (Lerner 59%)**, Anthropic about **$9**. Across products, Lerner ranges 19–59%.
- **Markups (dynamic, learning by doing):** OpenAI falls to about **$4/month**. Marginal costs are about **70–80% of revenue**. That is before fixed costs and R&D, so it is an upper bound on profitability.

### 3g. Counterfactuals

- **No substitutability (Γ = 0):** prices rise for everyone. **Anthropic would go from $20 to $26 and its share would still nearly double (0.50% → 0.96%).** If services were complements, prices would rise $6–12/month.
- **Uncorrelated tastes** (more differentiation): prices up 2–10%. Anthropic's and xAI's shares rise about 29%.
- **Remove Anthropic:** OpenAI raises its price 2.0%, **and its share *falls* 0.7%**, because the price increase outweighs the customers it inherits. xAI gains 17%, and Google *cuts* its price 4.4%. Counting rivals' price responses raises the welfare value of Anthropic's presence by 21%, to **$5.05 per AI user per quarter**.

---

## 4. Main implications

### What the authors conclude

The demand side **won't support durable market power** unless frontier quality diverges. Three forces push markups down: little horizontal differentiation, strong switching on quality, and declining value from a second subscription. A small but close substitute disciplines the leader. That bears directly on valuations across the industry.

### The weak points

- **The elasticity rests on one firm's price changes.** Three of four providers never changed their entry price, so −4.6 is identified from xAI's increases, whose users the paper itself describes as a distinct segment. Treat it as indicative.
- **Consumer-only by design.** It excludes enterprise seats, API and free use. Bundled access such as Gemini in Google One and Copilot in Microsoft 365 is likely missed or mismeasured, and app-store billing isn't discussed.
- **Sample-window artefacts.** The structural window is 2024Q1–2026Q1 for consumers active in all nine quarters. Anthropic's surge (Jan–Apr 2026) falls mostly after it.
- **Quality as one index.** The ECI compresses capability into one number. Coding vs. writing strengths, which drove early complementarity, sit in the residual.

### The enterprise read (your lens)

1. **Substitution is a property of the models, and that carries over.** If even consumers now treat ChatGPT and Claude as interchangeable, enterprise buyers, who run evaluations, certainly can. Expect model choice inside firms to follow the release cycle too.
2. **Switching costs don't carry over, and that's the point.** The consumer market shows what AI looks like *without* integration: 30–45% annual retention. Enterprises sit at SaaS-like retention because prompts, evaluations, data connections, guardrails, compliance approval and trained people are built around a model. **Durable value in enterprise AI lives in the integration layer, not the model.**
3. **Keep the model swappable.** A buyer who builds model-agnostic evaluations and routing captures the consumer's bargaining power: the next frontier release becomes an option, not a migration.
4. **Small challengers discipline the leader.** In consumer markets, Anthropic at 0.5% restrains OpenAI's pricing. In enterprise procurement, a credible second vendor in the evaluation does the same.
5. **Thin margins push providers toward enterprise and bundles.** With marginal costs at 70–80% of consumer revenue, the economics of the $20 plan are weak. Expect providers to push harder on enterprise contracts and on default placement in other products, which are exactly the channels this paper can't see.

---

## Three questions to think about before the review

1. If people treat the models as substitutes, why does OpenAI keep a $10/month premium? Is it brand, habit, or features beyond the model (memory, apps, image generation)?
2. Do enterprise switching costs reflect real lock-in, or friction that model-agnostic tooling will erode the way multihoming fell for consumers?
3. If 97% of consumer surplus goes to the top decile of AI enthusiasts, is the "consumer market" mostly a market of professionals paying out of pocket for work?

---

**Source:** Egan, Russel, Shi & Yao, [HBS WP 27-037](https://www.hbs.edu/faculty/Pages/item.aspx?num=69649) / [NBER w35953](https://www.nber.org/papers/w35953), Oct 2026.
