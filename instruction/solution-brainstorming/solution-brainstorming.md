# Solution brainstorming ⭐

![Solution Brainstorming comic](../../comic/solution-brainstorming.jpg)

The first step toward becoming an engineer capable of building the software the world needs is discovering a real societal need. This transitions software engineering students from simply writing code to identifying problems worth solving and designing systems that can endure beyond the classroom. In the context of SE Studio, brainstorming a solution is an exercise in alignment. You are not just looking for a "cool" app or a technical challenge; you are seeking a project that intersects with the mission of Brigham Young University—to provide service to the world—while adhering to the rigorous disciplinary patterns of enterprise software engineering.

Finding a project that fits this niche requires a balance of passion and pragmatism. You are working within a substantial cohort of 12 to 50 engineers. While the collective brainpower is significant, the fact that each individual contributes roughly 10 hours per week creates a unique resource profile: high headcount but fragmented time. This profile demands a specific architectural and organizational approach.

## The Four Pillars of a Quality Project ⭐

![solutionFit.jpg](solutionFit.jpg)

When evaluating your initial ideas, use these four criteria as a filter. A project that fails to meet any of these may suffer from low motivation, result in a redundant product, or face technical failure due to resource constraints.

1.  **Addressing a Significant Societal Need**
    The core of SE Studio is humanitarian. We aim to build software that improves the human condition. This might include tools for literacy, platforms for disaster relief coordination, systems for managing local food banks, or privacy-preserving healthcare trackers. If a project's primary goal is commercial profit or entertainment without a social mission, it is not a fit for this studio.

2.  **Identifying the Gap in Existing Solutions**
    If a successful, accessible solution already exists, your efforts are better spent elsewhere. We look for "white space"—areas where commercial interests have ignored a demographic because it isn't profitable, or where existing open-source tools have become bloated, expensive, or abandoned. Your solution should offer a unique value proposition currently missing from the ecosystem.

3.  **Community and Non-Profit Fit**
    Some problems are best solved by a community rather than a corporation. Corporations are beholden to shareholders and must prioritize monetization, which often leads to "vendor lock-in" or data harvesting. A grassroots, open-source project is beholden only to its users. We prefer solutions that empower end-users and communities to own their data and their tools.

4.  **Appropriate Scope for the Cohort**
    A team of 50 people can accomplish incredible things over a year, but only if the project is broken down into modular, parallelizable components. A project that requires a single "hero" developer to hold the entire architecture in their head will fail in a studio environment. The project must be large enough to engage the whole team but modular enough to survive the 10-hour-per-week constraint.

## Technical Philosophy: Lean and Accessible

In SE Studio, we prioritize sustainability. High centralized cloud costs are the death of non-profit software. If a project requires a $500 per month AWS bill to function, it will likely disappear once the semester ends.

### Decentralization and Low Overhead

The ideal solution minimizes centralized compute and storage. We prefer peer-to-peer (P2P) architectures, local-first data storage (where data lives on the user's phone or laptop), or "edge" computing. By leveraging the hardware that users already own, we ensure the longevity of the project.

### The "One-Script" Deployment Goal

For a humanitarian tool to be truly useful, it must be deployable by people who are not software engineers. We aim for a deployment process that is entirely automated. A non-technical administrator should be able to:

1.  Create a free account on a platform like Supabase or GitHub.
2.  Run a provided script or GitHub Action.
3.  Provide the necessary access tokens when prompted.

If the setup requires manual configuration of complex VPCs, database migrations, or manual SSL certificate management, the barrier to entry is too high for the communities we serve.

## Comparative Examples of Potential Projects ⭐

To help you understand the types of projects that thrive in this environment, consider the following examples. Each targets a humanitarian need while adhering to our constraints of low cost and high scalability.

| Project Idea | Societal Need | Infrastructure Strategy | Deployment Difficulty | Community Fit |
| :--- | :--- | :--- | :--- | :--- |
| **Local Food Pantry Network** | Managing inventory and distribution for small, unlinked food banks. | Supabase (Free Tier) + PWA (Progressive Web App). | **Low:** Single script to set up DB schema and host on GitHub Pages. | **High:** Local non-profits often lack tech budgets. |
| **Offline Medical Reference** | Providing rural health workers access to vital medical docs without internet. | Local-first storage (IndexedDB) + P2P syncing via local mesh. | **Medium:** Requires specific mobile build scripts. | **High:** Critical for areas with zero connectivity. |
| **Micro-Grant Transparency Ledger** | Tracking exactly how donation funds are spent at the street level. | Simple git-based public ledger or lightweight public blockchain. | **Low:** Automated GitHub Action to update a static site. | **High:** Increases trust for grassroots organizations. |
| **Neighborhood Emergency Mesh** | Communication platform for neighbors during disasters when cell towers are down. | P2P over Bluetooth/Wi-Fi Direct via mobile devices. | **High:** Requires low-level networking code. | **High:** Purely community-driven resilience. |
| **Kinship Connection** | Family reunion planning and resource sharing integrated with FamilySearch data. | PWA + Supabase + FamilySearch API integration. | **Low:** Automated script for API configuration and hosting. | **High:** Protects family privacy from social media giants. |
| **Global Truth Lens** | Unbiased news synthesis using AI to uncover global patterns and minimize bias. | GitHub Actions (scraping) + LLM analysis + Static site hosting. | **Medium:** Requires configuration of AI provider tokens. | **High:** Provides a community-driven alternative to mainstream media. |
| **Community Legal Aid** | Connecting individuals to pro-bono help and local legislative tracking. | Supabase + Vector database for searchable local codes. | **Low:** Scripted database setup and static frontend deployment. | **High:** Bridges the "justice gap" for low-income citizens. |
| **Small Town Admin Suite** | All-in-one portal for town hall scheduling, payroll, and notifications. | Supabase (multi-tenant) + React. | **Low:** One-script deployment to a free-tier hosting provider. | **High:** Towns can avoid expensive municipal software. |
| **Total Health Tracker** | Privacy-first health tracking with peer encouragement groups. | Local-first encrypted storage + P2P sync for support groups. | **Low:** Simple PWA deployment via GitHub Pages. | **High:** Moves sensitive health data out of corporate clouds. |
| **Youth League Manager** | Streamlining sign-ups and schedules for local volunteer sports. | Supabase + PWA. | **Low:** Automated script to initialize schema and hosting. | **High:** Replaces fragmented spreadsheets for volunteer coaches. |
| **OpenTrails P2P** | A community-owned, peer-to-peer alternative to commercial trail mapping. | P2P data synchronization + MapLibre + local-first map tiles. | **Medium:** Requires managing decentralized geospatial data. | **High:** Keeps outdoor recreation data free and community-sourced. |

## Utilizing AI in the Brainstorming Process ⭐

With a cohort of your size, AI is a mandatory multiplier, not an optional tool. During the brainstorming and initial design phases, use Large Language Models (LLMs) to:

*   **Analyze existing solutions:** Feed the AI a description of your idea and ask it to find competitors or existing GitHub repositories that attempt the same thing.
*   **Architectural drafting:** Ask for a modular breakdown of a project idea to see if it can support dozens of developers working simultaneously.
*   **Cost Estimation:** Ask the AI to estimate the monthly cost of a proposed architecture at a scale of 1,000 users, and challenge it to find a cheaper, more decentralized way to achieve the same goal.

## Navigating Common Challenges

### The "Not Invented Here" Syndrome
It is tempting to build everything from scratch. However, your time is better spent on the unique logic of your humanitarian mission. If a library exists that handles P2P syncing or authentication, use it. Your goal is a working solution, not a custom-built engine for its own sake.

### Scope Creep
With 50 engineers, it is easy to think you can build "the Facebook of [X]." You cannot. Fragmented time (10 hours/week) means high context-switching costs. Keep the core feature set small and high-quality. Aim for a Minimum Viable Product (MVP) that effectively solves the problem before expanding.

### Technical Debt in AI Generation
Extensive use of AI can lead to a codebase that no single person fully understands. Ensure that your brainstorming includes a plan for rigorous documentation and code review patterns. If the code is easy to deploy, it must also be easy to read and maintain.

## Summary

Successful solution brainstorming for SE Studio requires looking beyond technical novelty. You are searching for a project that demands a large, collaborative team but functions on a shoestring budget. By prioritizing societal needs, open-source community values, and low-cost decentralized architectures, you set the stage for a project that is not only a great learning experience but a lasting contribution to the world. Focus on modularity, ease of deployment, and the unique constraints of your cohort to ensure your idea can survive the journey from a whiteboard concept to a deployed, enterprise-quality system.