# Domain definition

![Domain Definition comic](../../comic/01-10-domain-definition.jpg)

To build software that truly serves a humanitarian purpose, a developer must first understand the world in which that software lives. Before a single line of code is written or a database schema is finalized, we must engage in domain definition. This is the process of mapping out the primary entities, data objects, and workflows that constitute the problem space. In the context of the SE Studio, domain definition transforms a vague "problem" into a structured landscape that engineers can navigate, ensuring that the final product is not just technically sound, but contextually relevant.

A well-defined domain serves as the "source of truth" for the project. It prevents the common pitfall of building features that no one needs or failing to account for critical real-world constraints. By abstracting the domain into its essential details, we create a blueprint that supports both the immediate solution and future enhancements.

![goodDefinition.jpg](goodDefinition.jpg)
## The Value of Mapping the Domain

Software engineering is often an exercise in translation. We translate human needs into digital logic. Mapping the domain is the bridge in this translation process. Without it, developers risk building "anemic" models—systems that store data but do not understand the rules or relationships governing that data.

Mapping provides three primary benefits:
1.  **Clarity and Consensus:** It ensures that stakeholders (the humanitarian partners) and the development team share a "Ubiquitous Language." If a partner says `Distribution`, the engineers must know exactly what that means in terms of data and process.
2.  **Boundary Discovery:** It helps identify where the system ends and where external processes begin. This prevents scope creep by focusing on the core domain.
3.  **Risk Mitigation:** By identifying complex workflows early, teams can spot logic gaps that would be much more expensive to fix during the deployment phase.

## A Formal Process for Entity Collection

To represent a domain accurately, you must follow a disciplined approach to gathering information. This isn't just about listing things; it is about discovering the "Nouns" and "Verbs" of the solution.

### Step 1: Narrative Extraction
Begin by analyzing the evidence gathered during the customer identification and evidence-gathering phases. Read through interview transcripts or project descriptions and highlight the "Nouns." For a humanitarian project focused on medical supply chains, these might be `Clinic`, `Vaccine`, `Batch`, or `RefrigerationUnit`. These are your candidate entities.

### Step 2: Defining Relationships
Once you have a list of entities, determine how they relate to one another. Use cardinality to define these connections. For example, a `Clinic` might have a `1:N` (one-to-many) relationship with `MedicalOrder`, while a `Volunteer` might have a `N:M` (many-to-many) relationship with `TrainingSession`. 

### Step 3: Workflow Mapping
Entities do not sit still; they move through a lifecycle. Identify the "Verbs" that act upon your entities. A `Donation` is `Received`, then `Sorted`, then `Allocated`, and finally `Delivered`. This lifecycle defines the workflows that your software must automate or track.

## Visualizing the Domain

Visual representations allow the team to see the "big picture" without getting bogged down in implementation details like specific programming languages or database flavors. The goal is to create a model that is robust enough to guide development but high-level enough to be understood by non-technical partners.

### The Domain Model
A domain model focuses on the conceptual entities and their relationships. Unlike a database schema, which includes technical artifacts like primary keys and indexes, a domain model focuses on logic and structure.
![exampleVisualization.jpg](exampleVisualization.jpg)

In the diagram above, we see the essential flow of a generic humanitarian service. By keeping the diagram focused on these high-level connections, we ensure the solution remains extensible. If we later need to add a `Grant` entity, we can see exactly where it fits—likely connecting to `Agency` and `Resource`—without breaking the existing logic.

For complex organizations, it is essential that you create visualizations that can help you understand the complexity of the problems you are trying to address. For example, the United States Congress can take the appearance of a chaotic swarm of debating legislators. 

![congress.png](congress.png)

However, when you map the domain model the details become clearer and you can discover paths to a viable solution.

![congressMap.png](congressMap.png)

## Designing for Extensibility

A common mistake in domain definition is "over-modeling"—trying to account for every possible edge case on day one. This leads to rigid systems that are hard to change. To keep a solution extensible:

*   **Focus on Core Entities:** Identify the entities that are least likely to change. In a school management system, `Student` and `Course` are core. `RemoteLearningModule` might be a peripheral detail that can be added later.
*   **Use Composition over Rigid Hierarchy:** Instead of creating complex inheritance trees (e.g., `PartTimeVolunteer` inherits from `Volunteer`), consider using attributes or components that can be toggled. This makes the system more adaptable to new types of users or data.
*   **Abstract the "How":** Define the *what* first. If the domain requires a `Notification` entity, don't define it specifically as an `Email`. Define it as a generic communication that can be extended to `SMS`, `WhatsApp`, or `PushNotification` in the future.

## Common Challenges and Solutions

**Challenge: The "Kitchen Sink" Problem**
Teams often try to model the entire organization instead of the specific problem domain. This leads to overwhelming complexity.
>   **Solution:** Use "Bounded Contexts." Explicitly define the boundaries of your system. If your software handles inventory, don't try to build a full human resources module unless it is strictly necessary for the core humanitarian mission.

**Challenge: Conflicting Terminology**
Different stakeholders might use the same word for different things. To one person, a `Case` might be a person; to another, it's a folder of documents.
>   **Solution:** Create a Project Glossary. Standardize the terms used in your diagrams and code to match the most common usage among the primary users.

**Challenge: Modeling the "As-Is" instead of the "To-Be"**
Students often model a broken manual process instead of the improved digital one.
>   **Solution:** Map the current workflow to understand the pain points, then create a second "To-Be" domain map that reflects how the software will streamline those interactions.

## Summary

Domain definition is the foundational step of the "Frame" module. By identifying the primary entities, establishing a ubiquitous language, and visualizing workflows through diagrams, you create a stable foundation for your software project. This process ensures that the humanitarian solution is not just a collection of features, but a meaningful reflection of the real-world needs it aims to address.

For further reading on how to structure these domains effectively, students are encouraged to explore **Domain-Driven Design (DDD)** principles, specifically the concepts of *Entities*, *Value Objects*, and *Aggregates*.

### Engagement Activity

```masteryls
{"id":"9bfc283d-1d91-4803-b179-631b949f5611", "title":"Identifying entities", "type":"essay" }
Look at your current project problem statement. Identify the three most important "Nouns" (Entities) and the three most important "Verbs" (Actions/Workflows). If you were to add a new feature six months from now, which of these entities would be most affected? Reflect on how your current domain map accommodates that change.
```
