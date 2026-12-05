# Problem identification

Before a single line of code is written or a database schema is designed, the most critical task of a software engineer is to understand the "why." In the context of the SE Studio, where we aim to address humanitarian and societal challenges, this stage is not merely a formality—it is the foundation of ethical and impactful engineering. Problem identification is the process of stripping away assumptions to reveal the core friction in a system, ensuring that the software we build serves a genuine human need rather than just satisfying a technical curiosity.

![problemSolving.jpg](problemSolving.jpg)

In humanitarian work, the cost of solving the wrong problem is exceptionally high. It wastes precious resources, ignores the voices of the marginalized, and can even introduce new harms. By mastering problem identification, you transition from being a "coder" to being a "problem solver," a distinction that aligns with the BYU mission of serving a world in need through professional excellence.

## The Solution-First Fallacy

A common pitfall for engineers is the tendency to jump straight into solutioning. We see a vague issue and immediately think in terms of `React` components, `NoSQL` databases, or `REST` APIs. This "solution-first" mindset often leads to "solutions in search of a problem." 

To identify a problem effectively, we must practice "problem lingering." This involves resisting the urge to design the system until the problem space is so well understood that the solution begins to suggest itself. We must distinguish between the "Symptom" (the visible pain) and the "Root Cause" (the underlying structural or social issue). For example, if a non-profit reports that their data entry is too slow, the problem might not be the speed of the interface; it might be a redundant data collection process that shouldn't exist in the first place.

## Understanding the Humanitarian Context

In this course, your laboratory is the world. Identifying a problem in a humanitarian context requires a high degree of cultural humility and empathy. You cannot identify a problem from behind a screen alone; you must engage with the context of the end users. 

When beginning your identification process, consider the following dimensions:

*   **Stakeholders:** Who is affected by the problem? Who benefits if it is solved? Who might be negatively impacted by a digital intervention?
*   **Constraints:** What are the environmental realities? Does the user have consistent internet access? What is their level of digital literacy? 
*   **Existing Workarounds:** Humans are creative. How are people currently solving this problem without your software? These workarounds often reveal the true requirements of the system.

## The Process of Identification

Problem identification is an iterative cycle of observation, inquiry, and synthesis. It is rarely a linear path. The following diagram illustrates the workflow of moving from a broad observation to a validated problem definition.

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    A[Broad Observation] --> B[Stakeholder Interviews]
    B --> C[Root Cause Analysis]
    C --> D{Is the problem clear?}
    D -- No --> B
    D -- Yes --> E[Draft Problem Statement]
    E --> F[Validation with Partners]
    F --> G[Final Problem Definition]
```

### Root Cause Analysis: The 5 Whys

One of the most effective tools for problem identification is the **5 Whys** technique. By repeatedly asking "Why?" you can peel back the layers of an issue to find the source.

**Observation:** The rural clinic is losing patient records.

2.  **Why?** Because the paper files are often misfiled or damaged by humidity.
3.  **Why?** Because there is no standardized filing system or climate-controlled storage.
4.  **Why?** Because the staff is overwhelmed and lacks administrative training.
5.  **Why?** Because the current workflow requires duplicate data entry across three different government forms.
6.  **Why? (Root Cause)** Because the reporting infrastructure was designed for central data aggregation without considering the operational constraints and storage realities of rural clinical environments.

By the fifth "why," we realize the problem isn't just "paper is bad," but that "uncoordinated reporting requirements create administrative overhead that leads to systemic data loss."

## Crafting the Problem Statement

A well-identified problem culminates in a formal problem statement. This statement acts as the North Star for your entire project. A strong problem statement should follow this logic:

`[Stakeholder Group]` is experiencing `[Specific Pain/Friction]` because of `[Root Cause]`, resulting in `[Measurable Negative Impact]`.

**Example:**
"Volunteer coordinators at the local food bank are spending 10 hours a week manually reconciling Excel sheets because the donation tracking system does not sync with the volunteer schedule, resulting in frequent food waste and missed delivery windows."

This statement is powerful because it does not mention software. It focuses on the people, the cause, and the impact. It creates a metric for success: if we reduce those 10 hours or eliminate the waste, we have solved the problem.

## Practical Example: Literacy Training

Imagine you are asked to help an NGO that provides literacy training in remote villages. They ask for an "educational app."

Through problem identification, you discover:
*   The actual "problem" isn't a lack of content; the NGO has plenty of books.
*   The problem is that teachers in remote areas feel isolated and don't know if they are teaching the curriculum correctly.
*   The root cause is a lack of a feedback loop between the central office and the field teachers.

Instead of a "literacy app" for kids (a solution-first approach), your problem identification leads you to design a "teacher support and synchronization tool." This shift ensures your engineering efforts are directed where they will actually make a difference.

## Common Challenges and Solutions

**Challenge: The "Kitchen Sink" Problem**
Sometimes, you identify so many problems that the scope becomes unmanageable. This is often called scope creep at the identification stage.
>   **Solution:** Prioritize the "Critical Path." Ask, "Which problem, if solved, makes the other problems easier or irrelevant?"

**Challenge: Confirmation Bias**
You might go into an interview looking for a reason to use a specific technology (e.g., "I really want to use blockchain").
>   **Solution:** Practice active listening. Record interviews and have a peer review them to see if you led the witness toward your preferred solution.

**Challenge: Access to End Users**
In humanitarian software, your users might be on the other side of the world.
>   **Solution:** Utilize proxies. Talk to field workers, NGO directors, or subject matter experts who have "boots on the ground" experience. Use existing research papers and case studies from organizations like `USAID` or `UNICEF`.

## Summary

Problem identification is the most significant "Frame" activity in software engineering. It requires moving from a technical mindset to a human-centric one. By focusing on the root cause, engaging with stakeholders, and crafting a precise problem statement, you ensure that the enterprise-quality software you build in this studio is not just functional, but meaningful. 

To dive deeper into the mindsets required for this phase, you may explore resources on **Design Thinking** from the IDEO Design Kit or the **Double Diamond** model of innovation. Remember, in SE Studio, we measure success not by the complexity of the code, but by the resolution of the identified human challenge.