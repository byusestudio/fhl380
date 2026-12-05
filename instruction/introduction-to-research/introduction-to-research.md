# Introduction to research

In the context of the Software Engineering Studio, research is not merely an academic exercise or a precursor to writing code; it is the systematic process of reducing uncertainty. When we embark on a humanitarian project, we often start with a "framing"—a high-level understanding of a need. However, framing is only the beginning. Research is the deep dive into the problem space to understand the nuances of the environment, the history of previous attempts, and the technical and non-technical constraints that will define the success or failure of our intervention.

Effective research allows us to map the landscape before we begin building. It helps us identify what has already been done, what worked, what failed, and—most importantly—why. By investigating the "why," we avoid repeating the mistakes of our predecessors and can stand on the shoulders of those who have already explored this territory.

## Understanding the Problem Space

Before writing a single line of code, we must achieve a granular understanding of the problem space. This involves identifying the stakeholders, the current workflows (no matter how "broken" they seem), and the specific pain points. In humanitarian software, the problem space is often complicated by limited infrastructure, varying levels of digital literacy, or precarious social conditions.

Researching the problem space means looking for the "invisible" details. If we are building a tool for rural healthcare clinics, we need to know more than just the medical requirements. We need to know:
- Does the clinic have consistent electricity?
- Is there a culture of trust regarding digital record-keeping?
- Who are the gatekeepers of information in this community?

By exploring these details, we ensure that our technical solution addresses the actual problem rather than a perceived one.

## The Goal: Fail Fast

In software engineering, the most expensive mistake you can make is building the wrong thing perfectly. The primary goal of early-stage research is to **fail fast**. If a solution is unviable—whether due to technical limitations, user rejection, or prohibitive costs—we want to discover that immediately.

Filing fast is a strategic victory. It allows the team to pivot or abandon a concept before significant resources, time, and emotional energy are invested. This "fail fast" mentality shifts the focus from "proving our idea is good" to "stress-testing our assumptions."

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    A[Initial Assumption] --> B[Rapid Research/Prototyping]
    B --> C{Does it hold?}
    C -- No --> D[Fail Fast & Pivot]
    C -- Yes --> E[Deepen Development]
    D --> A
```

## Technical Validation without Production Scale

One of the greatest challenges in research is testing high-potential technologies without the overhead of a full production deployment. We often ask: "Will this machine learning model work on low-power mobile devices?" or "Can this database handle the specific concurrency patterns of our humanitarian partners?"

To answer these questions, we use:
- **Proof of Concepts (PoC):** Small, isolated experiments designed to test a single technical assumption.
- **Simulations:** Modeling user behavior or data loads using scripts to see how an architecture reacts under stress.
- **Static Analysis:** Researching the performance characteristics and known limitations of libraries or APIs (e.g., analyzing the `O(n log n)` complexity of an algorithm relative to the expected data size `n`).

The objective is to gather enough data to gain confidence in the technology stack without spending weeks on infrastructure setup.

## The Blindside: Non-Technical Issues

Engineers often fall into the trap of believing that a superior technical product will naturally succeed. History suggests otherwise. Research must include an investigation into the social, legislative, and cultural factors surrounding the problem.

Consider the case of **Uber**. When they launched, they viewed their challenge through a purely technical lens: using GPS, real-time data, and mobile interfaces to provide a more efficient taxi alternative. They were mathematically and technically correct—the solution was more efficient. However, they were completely blindsided by the scale of non-technical resistance. They found themselves spending an enormous amount of time and capital swaying public opinion and fighting legislative battles in cities worldwide. They realized too late that they weren't just a tech company; they were a disruptive force in a heavily regulated social ecosystem.

In humanitarian software, non-technical issues might include:
- **Regulatory Compliance:** Laws regarding data privacy (like GDPR or local equivalents) in the countries where your software will operate.
- **Cultural Adoption:** A community might prefer a manual process because it facilitates social interaction that your digital tool inadvertently removes.
- **Sustainability:** Who will maintain the software once the initial development team moves on? If there is no local "ownership," the project will fail regardless of code quality.

## Common Challenges and Solutions

**Challenge: Information Overload**
Research can feel like a rabbit hole. You may find hundreds of conflicting papers or tools.
*Solution:* Set "Time Boxes" for research. Give yourself two days to find the best three alternatives, then move to the testing phase.

**Challenge: Confirmation Bias**
It is natural to look only for data that supports your favorite solution.
*Solution:* Assign a "Devil’s Advocate" in your team whose job is to find reasons why the proposed solution will fail.

**Challenge: The "Not Invented Here" Syndrome**
Teams often ignore existing solutions because they want to build something "better" from scratch.
*Solution:* Evaluate the "Buy vs. Build" cost. Researching existing open-source projects can save months of work, even if the existing tool is only an `80%` match for your needs.

## Summary

Research is the foundation of the Software Engineering Studio's engagement pattern. By deeply investigating the problem space, acknowledging the history of what has come before, and validating technical assumptions early, we minimize risk. We must remain vigilant not only of the technical complexity—such as the memory usage of an algorithm or the `m_1` throughput of a server—but also the non-technical hurdles that can sink a project. Remember: the goal of research is to gain the clarity required to build something that truly serves a humanitarian purpose, or to fail fast enough to find a path that does.

### Thought Engagement
As you begin your project research, ask yourself: *What is the one thing we are assuming to be true that, if proven false, would make this entire project impossible?* How can you test that assumption this week?

### External Resources
- **The Lean Startup by Eric Ries:** Excellent insights on the "Build-Measure-Learn" feedback loop and failing fast.
- **Design Thinking for Social Innovation (Stanford d.school):** Resources for understanding the human-centric side of the problem space.
- **The Mythical Man-Month by Fred Brooks:** Classic text on the social and organizational complexities of software engineering.