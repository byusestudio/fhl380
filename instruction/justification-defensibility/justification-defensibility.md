# Justification & defensibility

In the wake of identifying a compelling problem, the natural impulse of a software engineer is to begin architecting a solution immediately. However, in the context of the SE Studio and high-stakes humanitarian work, identifying a real problem is only the beginning. The world is full of real problems, many of which are painful and valid. But as President Dallin H. Oaks famously elaborated on a principle often taught by President Nelson, we must distinguish between that which is [Good, Better, and Best](https://www.churchofjesuschrist.org/study/ensign/2011/09/general-conference-no-ordinary-blessing/good-better-best).

Justification and defensibility represent the rigorous process of proving that a specific problem is the *best* use of our limited resources and that our proposed solution is the most viable path forward. This stage requires us to step back from our technical enthusiasm and look objectively at the evidence, the costs, and the competitive landscape to ensure our contribution is both necessary and sustainable.

## The Hierarchy of Problem Selection

We operate in an environment of scarcity. Whether it is developer hours, compute budget, or the attention span of our humanitarian partners, every resource spent on one problem is a resource denied to another. To justify a project, we must move beyond the "it works" or "it helps" phase and into a strategic evaluation of impact.

*   **Good:** A solution that addresses a real need and provides some benefit to a user group.
*   **Better:** A solution that addresses a significant pain point and offers a measurable improvement over current manual or inefficient processes.
*   **Best:** A solution that addresses a critical bottleneck in a humanitarian mission, where the return on investment is high, the cost is manageable, and—crucially—where we are uniquely positioned to solve it.

The "Best" problems are those where our intervention is the catalyst for a change that wouldn't happen otherwise. If we are merely recreating a tool that already exists or solving a problem that a commercial entity will solve next year, we are not pursuing the "Best."

## The Justification Equation

To move from intuition to evidence, we use a basic equation to balance the factors of project viability. While this isn't a rigid mathematical formula, it serves as a mental framework for defensibility:

`Value = (Need * Return) / (Cost * Risk)`

### Need and Return
The `Need` represents the depth and breadth of the problem. How many people are affected? How severe is the impact? The `Return` is the outcome of your solution. Does it save lives? Does it save thousands of man-hours for a non-profit? In software engineering, return is often measured in `O(n)` improvements to efficiency or data accuracy.

### Cost and Risk
`Cost` includes the immediate development time and the long-term maintenance of the software. If a solution requires a `m_1` level of effort but only yields a `m_2` level of benefit where `m_1 > m_2`, the project is indefensible. `Risk` accounts for technical debt, integration failures, or the possibility that the partner organization cannot sustain the technology after the students graduate.

### The Uniqueness Factor
A critical component of defensibility is the likelihood that we are the only ones who will address the problem. If a commercial SaaS product or a large-scale government initiative is already tackling the issue, our justification weakens. We seek the "white space"—the gaps in the humanitarian sector where enterprise-quality software is desperately needed but commercially unattractive.

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    A[Identify Problem] --> B{Is it a 'Best' Problem?}
    B -- No --> C[Re-evaluate or Pivot]
    B -- Yes --> D[Evaluate Cost vs. Return]
    D --> E{Is ROI Positive?}
    E -- No --> C
    E -- Yes --> F[Assess Uniqueness]
    F --> G{Are others solving this?}
    G -- Yes --> C
    G -- No --> H[Project Justified]
```

## Justifying Without Bias

The greatest threat to defensibility is confirmation bias. As builders, we want our ideas to be right. This often leads to "cherry-picking" data that supports our solution while ignoring evidence that the problem is shrinking or that the cost is too high.

To justify without bias, you must adopt the mindset of a "friendly skeptic." Instead of asking "How can I prove this is a good idea?" ask "What evidence would prove this is a waste of time?" 

1.  **Seek Disconfirming Evidence:** Talk to stakeholders specifically about why previous attempts failed. 
2.  **Quantify the Pain:** Avoid vague statements like "the users are frustrated." Instead, use metrics like "the current process takes `72` hours and has a `15%` error rate."
3.  **The "Null Hypothesis":** Consider the cost of doing nothing. If the situation remains the same for another two years, what is the actual fallout? If the answer is "not much," your justification is weak.

## Defensibility Against Existing Solutions

Defensibility also refers to why your solution is better than what currently exists or what could be easily copied. In software, "better" is often a trap. A solution that is only 10% better than a spreadsheet is rarely worth the cost of development and training. 

To be defensibly better, a solution should offer:
*   **Order of Magnitude Improvements:** A change that moves a process from `O(n^2)` to `O(log n)` or automates a manual task entirely.
*   **Domain Integration:** Your solution is defensible if it integrates deeply with the specific, messy reality of the humanitarian partner in a way that generic "off-the-shelf" software cannot.
*   **Sustainability:** A defensible solution is one that the partner can actually afford to run. If your architecture costs `$500` a month in cloud credits for a non-profit with a `$1000` annual budget, it is not a viable solution, regardless of how well the code works.

## Practical Example: Refugee Coordination App

Imagine a team wants to build an app to help coordinate supply drops for refugee camps.

*   **Problem Identification:** "Coordinating supplies is hard." (This is a real problem).
*   **Justification:** "Currently, coordinators use WhatsApp threads and paper ledgers. This leads to a `20%` spoilage rate of perishable medicine because of communication lags." (This quantifies the need).
*   **Defensibility:** "While WhatsApp is free, it lacks data persistence and structured reporting. A custom lightweight PWA (Progressive Web App) can work offline in low-bandwidth areas, which generic project management tools like Trello or Asana cannot do. By reducing spoilage by half, we save the partner organization `$40,000` per year, which is `10x` the cost of our annual hosting."

In this example, the team has moved from a "Good" idea to a "Best" justification by focusing on specific metrics, unique technical requirements (offline capabilities), and a clear return on investment.

## Common Challenges and Solutions

**Challenge: The "Not Invented Here" Syndrome**
Teams often want to build everything from scratch to prove their engineering prowess. This makes a project hard to justify when a library or a low-code tool could solve 90% of the problem.
*   *Solution:* Always start the justification process by evaluating "Buy vs. Build." If you choose to build, your defensibility must center on why "Buy" is impossible or insufficient.

**Challenge: Overestimating User Adoption**
A solution is only viable if people use it. Engineers often justify a project based on technical elegance while ignoring the human element.
*   *Solution:* Include a "Social Viability" section in your justification. Provide evidence that the end-users have the technical literacy and the desire to transition to your proposed tool.

**Challenge: Sunk Cost Fallacy**
After spending weeks on a project, it is hard to admit the justification has shifted (e.g., the partner found another tool).
*   *Solution:* Perform "Justification Checkpoints" every sprint. Ask, "If we were starting today with what we know now, would we still choose this problem?"

## Summary

Justification and defensibility are the guardrails of impactful software engineering. By filtering our projects through the "Good, Better, Best" lens and balancing the equation of need, cost, and uniqueness, we ensure that our efforts in the SE Studio produce more than just code—they produce meaningful, sustainable change. To defend your solution, you must be its harshest critic, ensuring that the evidence for its necessity is as robust as the architecture of the software itself.

### External Resources
*   *Good, Better, Best* by Dallin H. Oaks (Ensign, Nov 2007) - For deeper philosophical context on prioritization.
*   *The Lean Startup* by Eric Ries - For frameworks on validated learning and avoiding building things nobody wants.
*   *Technological Sustainability in the Humanitarian Sector* (ALNAP or Nethope resources) - For understanding long-term viability in non-profit contexts.