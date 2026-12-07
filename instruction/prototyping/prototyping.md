# Prototyping

In the previous topic, **Technology Probing**, you focused on the granular level of software engineering—testing specific libraries, APIs, and frameworks to see if they are functional and secure. Prototyping moves the research lens back to a wider angle. Now that you know the individual parts work, you must determine if they can be assembled into a cohesive system that solves the problem. 

In the Software Engineering Studio, prototyping is not about building the final product; it is a research method used to prove the flow of data and the viability of user interactions. We use prototypes to answer high-level questions: Can we actually execute a data ETL (Extract, Transform, Load) process from the source to the reporting dashboard? Will a user in a high-stress humanitarian environment comprehend a complex UI interaction? By building quick, low-fidelity versions of these systems, we reduce uncertainty before we commit to the rigorous standards of enterprise production.

### Prototyping as a Research Tool

A research prototype is a "disposable" experiment designed to test a specific hypothesis. While technology probing asks, "Does this database support offline sync?", prototyping asks, "Does the offline sync workflow feel intuitive to a nurse who only has five minutes to input data?"

At the research level, your prototypes should focus on two primary domains:

*   **Data Integrity and Flow:** Proving that data can move through the entire pipeline without corruption or loss. This involves testing the "plumbing" of your application, ensuring that normalization logic is sound and that various system components communicate effectively.
*   **Interaction Viability:** Proving that the human element of the system is functional. This isn't about the color of the buttons; it's about whether the sequence of actions required to complete a task makes sense to the user.

### Examples of Research-Level Prototypes

Depending on the uncertainty you are trying to resolve, your prototype might take several forms:

*   **The ETL Skeleton:** If your humanitarian project involves migrating legacy health records into a new system, you might build a script-heavy prototype that pulls `10,000` records, transforms them into a new schema, and loads them into a temporary database. The goal is to identify `O(n)` bottlenecks or data cleaning issues that weren't apparent during initial data collection.
*   **The "Wizard of Oz" Interaction:** To test a complex AI-driven diagnostic tool, you might build a UI that looks functional but is actually controlled by a human "behind the curtain." This allows you to research how users react to the feedback and guidance provided by the system before you spend weeks building the actual logic.
*   **The Integration Spike:** When combining multiple third-party APIs (identified during Technology Probing), an integration prototype ensures they work together under load. For instance, can the SMS gateway handle the volume of data being pushed by the reporting engine?

### Avoiding the Production Trap

One of the greatest risks in software engineering is the "dirty" prototype that accidentally becomes the production foundation. Because research prototypes are built quickly and often ignore edge cases, security protocols, and scalability, they are "technical debt" by definition. If you simply keep building on top of a prototype, you are building on a fractured foundation.

To ensure your research prototypes stay in the lab and out of the product, consider these techniques:

*   **Intentional Language/Framework Dissonance:** Build your prototype in a different language or framework than your intended production stack. If you plan to use React for production, build the interaction prototype in a rapid tool like Streamlit or even basic HTML/jQuery. This creates a physical barrier that prevents "copy-pasting" code into the final repo.
*   **The "Burn-it-Down" Milestone:** Schedule a mandatory "deletion date" for the prototype code. Once the research question is answered (e.g., "Yes, the data flow works"), the team must document the *findings* in the research log and then delete the repository or archive it as read-only.
*   **Visual Distinctions:** Use "ugly" styling intentionally. Use a standard, unstyled CSS framework or bright, neon colors for layout components. This serves as a constant visual reminder to stakeholders and developers that this is not the final product.
*   **Feature Flagging and Mocking:** Instead of building real database connections, use hard-coded JSON files. This proves the logic works without creating the complex infrastructure that often tempts teams to "just keep using it."

### Leveraging AI for Large-Scale Prototyping

Generative AI has fundamentally changed the speed and scale at which we can prototype. While earlier research phases used AI to test specific code snippets, at the prototyping phase, we use it to simulate entire environments.

AI can be used to:
*   **Generate Synthetic Data:** If you need to test an ETL process but lack a large enough dataset from your humanitarian partner, AI can generate `100,000` rows of realistic, anonymized data that follows specific constraints (e.g., specific age ranges, geographic markers, or medical histories).
*   **Scaffold UI Shells:** You can prompt AI to generate "the logic for a multi-step form that handles offline state management in a service worker." This allows you to test the interaction flow in hours rather than days.
*   **Simulate Edge Cases:** Ask AI to "stress test" your prototype logic by suggesting 50 ways the data flow might fail (e.g., "What happens if the power cuts out exactly during the `commit` phase?").

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    A[Research Question] --> B{Choose Prototype Type}
    B --> C[Data Flow Prototype]
    B --> D[Interaction Prototype]
    C --> E[Use AI for Synthetic Data]
    D --> F[Use AI for UI Scaffolding]
    E --> G[Evaluate Findings]
    F --> G
    G --> H[Document in Research Log]
    H --> I[Delete or Archive Prototype]
    I --> J[Move to Design/Development]
```

### Rapid Deployment with Vercel and Similar Systems

In a research context, a prototype that only lives on your "local machine" is a bottleneck. Rapid deployment systems like Vercel, Netlify, or Railway allow you to push code and get a live URL in seconds. This is invaluable for research because:

1.  **Stakeholder Validation:** You can send a link to a humanitarian worker in a different time zone and ask, "Does this flow make sense?" without them needing to install anything.
2.  **Environmental Testing:** It moves the prototype off your high-end development machine and onto the open web, where you can test it on the actual devices (low-end smartphones, tablets) that will be used in the field.
3.  **Branch-Based Experiments:** These systems allow for "Preview Deployments." Each time you try a different approach to solving a constraint, you get a unique URL. This allows the team to compare `approach-a.vercel.app` with `approach-b.vercel.app` side-by-side.

### Common Challenges and Solutions

*   **Challenge: Scope Creep.** You start testing a data flow and end up trying to make the login page look perfect.
    *   **Solution:** Set a time-box (e.g., "We will only spend 6 hours on this prototype"). Focus strictly on the "Research Question" identified at the start.
*   **Challenge: The "Oracle Fallacy" with AI.** Relying on AI-generated code to prove a technology works without verifying if that code is actually performant or secure.
    *   **Solution:** Use AI for the *structure* of the prototype, but manually review the *logic* that relates to your core research question.
*   **Challenge: Confusion from Stakeholders.** Non-technical partners see a working prototype and assume the project is 90% finished.
    *   **Solution:** Use the "ugly styling" technique mentioned earlier. Always preface demonstrations with a clear statement: "This is a disposable experiment to test X; it will be destroyed after this meeting."

### Summary

Prototyping in the Research phase is the bridge between "knowing the technology" and "building the solution." It is a disciplined, often messy process of creating disposable systems to prove that data can flow correctly and users can interact meaningfully with the software. By leveraging AI for scale and rapid deployment systems for feedback, you can fail fast and learn quickly. However, the true skill of an engineer lies in the ability to learn from the "dirty" prototype and then have the courage to throw it away, ensuring that the final production system is built on validated insights rather than hacked-together experiments.