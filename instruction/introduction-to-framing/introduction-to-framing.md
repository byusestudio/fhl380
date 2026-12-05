# Introduction to framing

In the world of software engineering, there is a powerful temptation to begin every project by discussing technologies. We want to talk about which language to use, which database is most scalable, or which cloud provider offers the best credits. However, in the context of the SE Studio, where we build software for humanitarian purposes, the most critical activity happens before a single line of code is written or an architecture is debated. This activity is framing.

Framing is the process of defining the boundaries, the perspective, and the underlying "truth" of the problem you intend to solve. It is the act of drawing a mental map of the territory you are about to enter. Without a clear frame, a team is likely to build a "perfect" solution for a problem that does not exist or a solution that the intended users cannot actually use.

![framing.jpg](framing.jpg)

## Defining the Problem Space

To frame a problem is to describe the gap between the current state of the world and a desired future state. In a humanitarian context, this gap often involves significant human stakes. Framing requires us to resist the urge to see the world through the lens of a "solution space" (the tools we use) and instead immerse ourselves in the "problem space" (the reality of the user).

When we frame a problem, we are not just identifying it; we are giving it a specific shape. This shape dictates what is "in scope" and what is "out of scope." If you frame a problem too broadly, your team will be overwhelmed by complexity. If you frame it too narrowly, you may solve a symptom while leaving the actual disease untreated.

## User Perspective vs. Technical Perspective

The core requirement of effective framing is shifting the perspective from the developer to the user. Technical perspectives focus on implementation details, while user perspectives focus on needs, constraints, and outcomes.

Consider the difference in these two ways of describing a project:

*   **Technical Frame:** "We need to build a distributed `NoSQL` database system with a mobile front-end that supports offline synchronization using `service-workers`."
*   **User Frame:** "A field nurse in a remote region needs to record patient data during power outages and ensure that the information eventually reaches the central hospital to trigger a resupply of essential medicines."

The technical frame is prescriptive; it decides the solution before fully understanding the need. The user frame is descriptive; it defines the success criteria based on human impact. By focusing on the nurse’s need, the team remains open to the most effective solution, which might not even involve a `NoSQL` database once the constraints of the local infrastructure are fully understood.

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    A[Raw Observation] --> B{Framing Process}
    B --> C[User Perspective: The 'Why' & 'What']
    B --> D[Technical Perspective: The 'How']
    C --> E[Problem Defined]
    D --> F[Premature Optimization]
    E --> G[Creative Engineering]
    F --> H[Product/Need Mismatch]
```

## Why Framing Must Be Done First

Framing is the foundation upon which all other activities in the SE Studio are built. There are three primary reasons why this must be the first step:

### Avoiding "Solutioneering"
Solutioneering is the habit of falling in love with a specific technology or feature and then hunting for a problem to justify it. When you frame first, you ensure that the problem drives the technology, not the other way around. In humanitarian work, resources are scarce. Building the wrong thing is not just a technical failure; it is an ethical one, as it wastes time and capital that could have saved lives or improved conditions.

### Establishing Success Metrics
You cannot measure progress if you haven't defined what "better" looks like. A well-framed problem includes a clear understanding of the user's current pain points. If the frame is "the manual reporting process takes four days and results in a `20%` error rate," then the success of the software is easily measured by the reduction of those two variables.

### Aligning the Team
In a multi-semester program like SE Studio, team members will change, and project scopes will evolve. A strong initial frame acts as a "North Star." It provides a shared language for the team, ensuring that the developers, stakeholders, and humanitarian partners are all talking about the same reality.

## The Humanitarian Context

In humanitarian software engineering, the cost of a poor frame is high. Our users are often in high-stress environments with limited digital literacy, poor connectivity, or limited physical resources.

If we frame our problem as "digitizing records," we might fail. If we frame it as "reducing the cognitive load on a volunteer during a disaster response," we are forced to consider the environment, the UI/UX simplicity, and the reliability of the system. Framing allows us to account for the human dignity of the people we are serving.

## Common Challenges in Framing

Framing is deceptively difficult. It requires a level of empathy and patience that many engineers find frustrating.

*   **The Technical Bias:** Engineers often feel that they aren't "working" unless they are coding. This leads to rushing the framing process. *Solution:* Treat framing as a formal engineering requirement, much like a schema design or a security audit.
*   **Vague Scoping:** Frames that are too generic (e.g., "Helping people in poverty") are useless. *Solution:* Use specific customer identification and domain definition to narrow the scope until the problem is actionable.
*   **Confusing Symptoms with Problems:** A user saying "the website is slow" is a symptom. The problem might be that "the slow load times prevent farmers from checking crop prices before the market closes." *Solution:* Use the "Five Whys" technique to dig beneath the surface of technical complaints.

## Summary

Framing is the intentional act of defining a problem through the eyes of the user before committing to a technical path. It shifts the focus from `How do we build this?` to `What needs to change in the user's world?` By framing early and accurately, we avoid the waste of solutioneering, align our team's efforts, and ensure that our software provides genuine humanitarian value. In the following topics—Problem Identification, Customer Identification, and Evidence Gathering—we will explore the specific tools used to construct these frames, ensuring our software engineering efforts are both defensible and impactful.