# Publish kit: Post 2 (consulting pricing)

Text: `review.md` (Claude's first draft, 2026-12-25, for Tom to edit). Sources and derivation: `notes.md`.

## Title options
- **Who gets credit for the outcome?** AI is pushing consulting toward paying for results. Proving who caused them is the hard part. (used in the draft)
- **What is proof worth in consulting?** AI makes hours meaningless and results measurable. Credit is still up for debate.
- **Paying consultants for results is harder than it looks.** A Stanford pricing map, and the piece it leaves open.

## Charts
| Chart | Place | Alt text |
|---|---|---|
| `1-strategy-map.png` | [CHART 1] | Two-by-two map. Input cost observability on the vertical axis, outcome observability on the horizontal. Top row, conventional consulting: time-based (left), project-based (right). Bottom row: access-based retainer (left), outcome-based (right). Hybrid in the center. |
| `2-ai-shifts.png` | [CHART 2] | The same map with two arrows. Augmentation points down. Productization points right and stops at a dashed attribution limit before the outcome-based corner. A hybrid box sits between them. |
| `3-attribution-value.png` | In "What is attribution worth?" | Table. A project worth $1M with perfect signals. Hourly before AI: noise 0.25, $800K created, $200K lost. Hourly after AI: noise 4, $200K created, $800K lost. Outcome-based with weak attribution: noise 1, $500K and $500K. Outcome-based with strong attribution: noise 0.25, $800K and $200K. |

## What is Claude's, not the paper's
- The "third" and "half" figures. Loss = 1 - 1/(1 + r·k·Σ), Σ = σ²_y·σ²_c/(σ²_y + σ²_c), with r·k = 1, attribution noise = 1, no measurement noise. Cost noise = 1 gives 1/3; cost noise very large gives 1/2. Productivity is held fixed, so this is only the cost of the lost signal, not a verdict on AI.
- Consultants may underinvest in attribution because clients keep the gain. Follows from the baseline and Proposition 4; assumes the consultant pays. "Many consultants never build the capability" is Tom's observation from his notes, not a statistic. The paper separately notes a consultant with private cost knowledge earns a rent even with no bargaining power.
- The support-ticket example and the long-time client are made up for illustration.
- Trust standing in for proof: Claude's counterpoint, resting on the paper's statement that reputation and repeat interaction are not modeled.
- "Split the cost of measuring" and staged rollout: suggestions, not from the energy source.
