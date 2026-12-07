# Introduction to research

![Introduction to Research comic](../../comic/01-13-introduction-to-research.jpg)

In the context of the Software Engineering Studio, research is not merely an academic exercise or a precursor to writing code; it is the systematic process of reducing uncertainty. When we embark on a humanitarian project, we often start with a "framing"—a high-level understanding of a need. However, framing is only the beginning. Research is the deep dive into the problem space to understand the nuances of the environment, the history of previous attempts, and the technical and non-technical constraints that will define the success or failure of our intervention.

Effective research allows us to map the landscape before we begin building. It helps us identify what has already been done, what worked, what failed, and—most importantly—why. By investigating the "why," we avoid repeating the mistakes of our predecessors and can stand on the shoulders of those who have already explored this territory.

![researchingCongress.jpeg](researchingCongress.jpeg)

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

![failFast.jpg](failFast.jpg)

## Technical Validation without Production Scale

One of the greatest challenges in research is testing high-potential technologies without the overhead of a full production deployment. We often ask: "Will this machine learning model work on low-power mobile devices?" or "Can this database handle the specific concurrency patterns of our humanitarian partners?"

To answer these questions, we use:
- **Proof of Concepts (PoC):** Small, isolated experiments designed to test a single technical assumption.
- **Simulations:** Modeling user behavior or data loads using scripts to see how an architecture reacts under stress.
- **Static Analysis:** Researching the performance characteristics and known limitations of libraries or APIs (e.g., analyzing the `O(n log n)` complexity of an algorithm relative to the expected data size `n`).

The objective is to gather enough data to gain confidence in the technology stack without spending weeks on infrastructure setup.


## Accelerating Research with Generative AI


![aiResearch.jpg](aiResearch.jpg)

In the context of failing fast, Generative AI is a powerful tool for rapid synthesis and hypothesis generation. Rather than spending weeks manually scouring forums and documentation, you can use Large Language Models (LLMs) to identify common pitfalls in specific tech stacks or to simulate how a particular architecture might behave under humanitarian constraints. The goal is not to have the AI do the thinking for you, but to use it to "stress-test" your assumptions at a speed that traditional research cannot match.

### Productive Prompting Patterns

To get high-utility results, you must move beyond simple questions. Effective research prompts often use **Role-Based Framing** and **Constraint Injection**.

*   **Role-Based Prompting:** Instead of asking "How do I use SMS for data?" try: *"Act as a Lead Systems Architect specializing in low-bandwidth environments. Evaluate the trade-offs between using USSD vs. SMS for a health-tracking application in rural Sub-Saharan Africa. Focus specifically on reliability and cost for the end user."*
*   **Edge-Case Discovery:** Use AI to find what you might have missed: *"I am building a web-based inventory system for a clinic with intermittent power. List 10 technical and 5 non-technical ways this system could fail that an engineer might not initially consider."*
*   **Code for Validation, Not Production:** Ask AI to generate scripts for the "Technical Validation" mentioned previously: *"Write a Python script to simulate 1,000 concurrent users performing write operations to a SQLite database, and report the latency percentiles (P50, P95, P99)."*

### Patterns to Avoid and Patterns that Work

While AI accelerates the process, it can also lead you down "hallucinated" rabbit holes. It is vital to distinguish between using AI for *structure* versus using it for *truth*.

| Result | Approach | Why it Works/Fails |
| :--- | :--- | :--- |
| **Works** | **The Synthesis Loop** | Use AI to summarize long technical papers or documentation to decide if they are worth a deep read. |
| **Works** | **Comparative Analysis** | Ask for a table comparing three libraries based on specific criteria (e.g., license, bundle size, community support). |
| **Fails** | **The Oracle Fallacy** | Assuming the AI's "opinion" on a project's viability is a substitute for actual user interviews or local data. |
| **Fails** | **Blind Copy-Paste** | Using AI-generated architecture without understanding the underlying trade-offs it made. |

![aiUseFlow.jpg](aiUseFlow.jpg)

### Organizing Information to Prevent Overload

The sheer volume of information generated by AI and traditional research can quickly become overwhelming. To keep your team aligned:

1.  **Centralized Research Log:** Use a shared document or repository (like a `research/` folder in your Git repo) to store prompts and their resulting insights.
2.  **The "So What?" Summary:** For every AI interaction or paper read, write a one-sentence "So What?"—the specific implication for your project.
3.  **Tagging by Risk Category:** Categorize your findings into *Technical*, *Regulatory*, *Cultural*, or *Financial*. This ensures you don't focus entirely on the code while ignoring the "Uber-style" blindsides.

```masteryls
{"id":"3e6fce19-5c89-4c0d-8f26-25fc4a0b222f","title":"AI in the Research Process","type":"multiple-choice"}
What is the most effective way to use Generative AI to support the "fail fast" mentality in the research phase?

- [ ] Asking the AI to write the final production code for your humanitarian solution to save development time.
  Actually, the goal of research is validation, not production. Generating production code early often leads to "building the wrong thing perfectly." AI should be used for testing assumptions, not bypassing the design process.
- [x] Using AI to generate "adversarial" scenarios and simulations to find flaws in your proposed architecture.
  Correct! By using AI to identify failure modes and simulate stress tests, you can invalidate a poor solution quickly before investing significant resources.
- [ ] Relying on AI to provide definitive legal and cultural advice regarding the specific region you are serving.
  Incorrect. AI models can hallucinate or use outdated data. For social and legislative issues, AI should only be used to generate questions for you to verify with real-world experts.
- [ ] Using AI to generate a high volume of generic documentation so the project looks more professional to stakeholders.
  That's not quite right. Volume does not equal value. High-quality research focuses on reducing uncertainty, and generic documentation often masks a lack of deep understanding of the problem space.
```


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
> **Solution:** Set "Time Boxes" for research. Give yourself two days to find the best three alternatives, then move to the testing phase.

**Challenge: Confirmation Bias**
It is natural to look only for data that supports your favorite solution.
> **Solution:** Assign a "Devil’s Advocate" in your team whose job is to find reasons why the proposed solution will fail.

**Challenge: The "Not Invented Here" Syndrome**
Teams often ignore existing solutions because they want to build something "better" from scratch.
> **Solution:** Evaluate the "Buy vs. Build" cost. Researching existing open-source projects can save months of work, even if the existing tool is only an `80%` match for your needs.

## Summary

Research is the foundation of the Software Engineering Studio's engagement pattern. By deeply investigating the problem space, acknowledging the history of what has come before, and validating technical assumptions early, we minimize risk. We must remain vigilant not only of the technical complexity, such as the memory usage of an algorithm or the `m_1` throughput of a server, but also the non-technical hurdles that can sink a project. Remember: the goal of research is to gain the clarity required to build something that truly serves a humanitarian purpose, or to fail fast enough to find a path that does.

```masteryls
{"id":"6fbe6b02-54f9-40a7-9680-016366548250", "title":"Thought engagement", "type":"essay" }
As you begin your project research, ask yourself:

 **What is the one thing we are assuming to be true that, if proven false, would make this entire project impossible?**

 How can you test that assumption this week?
```


### External Resources
- **The Lean Startup by Eric Ries:** Excellent insights on the "Build-Measure-Learn" feedback loop and failing fast.
- **Design Thinking for Social Innovation (Stanford d.school):** Resources for understanding the human-centric side of the problem space.
- **The Mythical Man-Month by Fred Brooks:** Classic text on the social and organizational complexities of software engineering.