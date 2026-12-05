# Previous solutions

In the context of Software Engineering Studio, the goal is not merely to build software, but to build sustainable, enterprise-quality solutions for humanitarian needs. One of the most common pitfalls in software engineering is the "Not Invented Here" (NIH) syndrome—the tendency to reject existing solutions in favor of building something from scratch. This topic focuses on the critical research phase of identifying, evaluating, and documenting previous solutions. By analyzing what has come before, we ensure that our engineering efforts are additive rather than redundant.

Reviewing previous solutions is a foundational element of the research module. It requires a disciplined approach to searching through existing codebases, architectural diagrams, and post-mortem reports. Whether these solutions originated within your own organization or are part of the broader open-source community, they provide a roadmap of what is possible and, more importantly, what is practical.

### The Value of Intentional Reuse

The primary motivation for studying previous solutions is efficiency. In a multi-semester program, time is a finite resource. You don't want to repeat work that has already been done. By conducting a thorough review, you can discover components, services, and algorithms that you can reuse directly or adapt to your current needs.

Reusing a tested component—such as a specific encryption library or a data normalization script—reduces the surface area for bugs. For instance, if a previous team spent months optimizing an algorithm to run in `O(n log n)` time to handle large datasets of humanitarian aid records, implementing a fresh `O(n^2)` solution is a step backward in both performance and professional practice.

### Learning from Failure

While it is natural to gravitate toward successful projects, learning from previous failures is sometimes more important than learning from previous successes. A failed project is often a rich source of "negative knowledge." It tells you which architectural patterns failed under load, which third-party APIs proved unreliable, or which user interfaces were rejected by the end users in the field.

When you encounter a documented failure, treat it as a technical post-mortem. Ask specific questions:
*   Was the failure due to a technical limitation of the time?
*   Did the solution fail because the underlying technology was too immature?
*   Was the failure a result of "marketing hype" where the tool promised more than it could deliver?

Documentation of these failures prevents your team from falling into the same traps, saving weeks or even months of development time.

### Evaluating Technology: Hype vs. Reality

A significant challenge in software research is the rapid pace of technological change. Care must be taken to avoid buying into marketing hype, unproven new technologies, or old technologies which are no longer relevant. Every solution you evaluate should be viewed through a lens of long-term maintainability.

When assessing a previous solution, consider the following decision-making process:

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    A[Identify Previous Solution] --> B{Is it technically viable?}
    B -- No --> C[Document as Obsolete]
    B -- Yes --> D{Is it still supported?}
    D -- No --> E[Document as High Risk]
    D -- Yes --> F{Does it fit the current scale?}
    F -- No --> G[Document Lessons Learned]
    F -- Yes --> H[Integrate/Reuse]
```

A solution that used a cutting-edge JavaScript framework three years ago might now be considered "legacy" or "deprecated." Conversely, a robust SQL schema from a decade ago might still be the most efficient way to handle structured humanitarian data today. Your goal is to find the "Goldilocks" zone: technology that is modern enough to be supported but mature enough to be stable.

### Organizing the Repository

To maintain clarity, the file system of a Solution Repository should be intuitive. A well-organized repository allows future developers to find your research easily, ensuring the cycle of learning continues beyond your tenure in the studio. Below is an example of a standard directory structure designed for scalability and reproducibility:

*   `research/`
    *   `previous_solutions/`
        *   `internal/` (Solutions developed within the program)
            *   `project_alpha_2022/`
            *   `mobile_offline_sync_v2/`
        *   `external/` (Third-party or open-source solutions)
            *   `rapidpro_sms_integration/`
            *   `dhis2_data_model/`
        *   `obsolete/` (Techniques or tools proven ineffective)
            *   `deprecated_auth_flow/`

Within each of these directories, you should include a `README.md` that summarizes the solution, the `git` hash or version analyzed, and a clear "Pros vs. Cons" list regarding its potential reuse.

### Practical Example: Offline Data Entry

Imagine you are tasked with building a mobile application for health workers in rural areas with limited connectivity. Before designing a new sync protocol, you research "Previous solutions."

You find an internal project from two years ago that used `PouchDB` for local storage. Upon review, you see notes indicating that while `PouchDB` worked well for small datasets, it caused significant memory leaks on low-end Android devices. 

By analyzing this previous solution, you decide to move toward a more lightweight `SQLite` implementation with a custom synchronization logic. You didn't just "find a solution"; you used a previous failure to narrow your architectural choices and avoid a known performance bottleneck.

### Common Challenges and Solutions

| Challenge | Mitigation Strategy |
| :--- | :--- |
| **Lack of Documentation** | Reach out to previous contributors or perform a "code archaeology" session to infer the logic from the source. |
| **Outdated Dependencies** | Use tools like `npm audit` or `Snyk` to check if a previous solution's libraries have critical security vulnerabilities. |
| **The "Shiny Object" Syndrome** | Require a formal comparison document that weighs a new, trendy technology against a proven previous solution. |

### Summary

The study of previous solutions is an exercise in humility and professional responsibility. By organizing your research into a clear repository structure and critically evaluating both the successes and failures of those who came before you, you build a stronger foundation for your own work. Remember that in software engineering, the most elegant code is often the code you didn't have to write because a viable solution already existed. 

As you move forward, always ask: *Has this problem been solved before, and if so, what can I learn from how they did it?*