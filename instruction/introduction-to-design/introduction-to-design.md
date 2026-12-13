# Introduction to design

Having completed the framing, research, and initial cost estimations, we now move into the design phase. In the context of SE Studio, design is not an exercise in creating an exhaustive blueprint that accounts for every line of code before a single keyboard is touched. Instead, the goal is to create a solution design that provides just enough detail for teams to work independently and incrementally. This design serves as a "living" bridge between the abstract needs of a humanitarian partner and the concrete implementation of a Minimum Viable Product (MVP).

Good design provides the foundation for the upcoming architecture definition. It ensures that the software we build is not just a collection of features, but a coherent system centered on the reality of the actors, objects, and interactions identified during your domain research.

## From Domain to Architecture

The design process begins by revisiting the domain definition. In the previous phase, you identified the "actors" (who uses the system), the "objects" (the things they interact with), and the "processes" (the actions they take). To turn this into a full architectural definition, we map these real-world entities directly into software components.

If your domain research identified a "Field Health Worker" as an actor and a "Patient Record" as an object, your design foundation should reflect these as primary entities. This alignment ensures that as the solution evolves, the software remains intuitive to those who understand the problem space. We are essentially translating the "language of the problem" into the "language of the solution."

## The 10,000-Foot Diagram

Before diving into the minutiae of code, we must establish a high-level visual representation of the system. This 10,000-foot diagram identifies the top-level components and how data flows between them. It typically includes the user interface, the primary backend services, and the external integrations or databases.

For a typical SE Studio humanitarian project, this might look like a client application (web or mobile) communicating with a central API, which in turn interacts with a database and perhaps a third-party SMS gateway for field notifications.

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
graph LR
    User((User)) --> Client[Presentation Layer\nWeb/Mobile App]
    Client --> API[Business Logic Layer\nREST/GraphQL API]
    API --> DB[(Persistence Layer\nDatabase)]
    API --> External[External Services\nSMS/Email/Maps]
```

## Component Decomposition

Once the high-level view is established, we decompose those components. Decomposition is the process of breaking a large system into smaller, more manageable pieces. During this phase, we look for shared functionality and aim to identify the single responsibility of each module.

For example, if both the "Inventory Management" and "Order Processing" modules need to verify user permissions, we might decompose that shared functionality into a standalone "Authentication and Authorization" service. This prevents code duplication and ensures that a change in how we handle security only needs to be made in one place.

## Core Engineering Principles

To ensure our design is robust and maintainable, we apply several foundational software engineering principles. In SE Studio, we use these principles as a "litmus test" for our design decisions.

### Object-Oriented Principles

*   **Abstraction:** We hide the complex implementation details of a component and only show the necessary features to the outside world. If you are building a module to process payments for a humanitarian clinic, the rest of the system should only know how to `process(amount)`, not how the specific banking API works.
*   **Encapsulation:** We bundle the data and the methods that operate on that data into a single unit (like a class) and restrict access to some of the object's components. This prevents external code from accidentally corrupting the internal state of an object.
*   **Inheritance:** This allows a new class to absorb the attributes and behaviors of an existing class. For instance, a `StaffMember` and a `Volunteer` might both inherit from a base `User` class.
*   **Polymorphism:** This allows different classes to be treated as instances of the same class through inheritance, specifically by overriding methods. A `Notification` service might call `.send()` on an object, regardless of whether that object is an `EmailNotification` or an `SMSNotification`.
*   **Aggregation:** This represents a "has-a" relationship where the child can exist independently of the parent. A `Hospital` has a collection of `Doctors`. If the hospital closes, the doctors still exist as independent entities.

### SOLID and Design Quality

*   **Single Responsibility Principle (SRP):** A class or module should have one, and only one, reason to change. If a class handles both database persistence and PDF generation, it should be split.
*   **Open/Closed Principle (OCP):** Software entities should be open for extension but closed for modification. You should be able to add new features without rewriting existing, tested code.
*   **Liskov Substitution Principle (LSP):** Objects of a superclass should be replaceable with objects of its subclasses without breaking the application.
*   **Interface Segregation Principle (ISP):** Clients should not be forced to depend on interfaces they do not use. It is better to have many small, specific interfaces than one large, "fat" interface.
*   **Dependency Inversion (DIP):** High-level modules should not depend on low-level modules; both should depend on abstractions. This makes the system easier to test and modify.

### System Health Principles

*   **Cohesion:** This measures how closely related the responsibilities of a single module are. We strive for high cohesion, where everything inside a module "belongs" together.
*   **Coupling:** This measures how much one module relies on another. We strive for low coupling. If changing the database schema requires you to rewrite your UI code, your system is "tightly coupled," which is a significant design flaw.
*   **Immutability:** This is the practice of ensuring that once an object is created, its state cannot be changed. This is particularly useful in multi-threaded environments or when tracking historical data (like a patient's medical history).

## Expressing the Architecture

Communication is the most critical part of design. To share your vision with the team, we use standardized diagrams.

*   **Class Diagrams:** These show the static structure of the system, including classes, attributes, methods, and the relationships between objects.
*   **Sequence Diagrams:** These illustrate how objects interact over time. They are excellent for mapping out a specific use case, such as "A user submits a disaster relief request."
*   **Entity-Relationship (ER) Diagrams:** These focus on the data layer, defining the tables, columns, and relationships (one-to-one, one-to-many) in your database.

## Architectural Boundaries

A well-designed system maintains clear boundaries between its primary layers. This separation of concerns allows different sub-teams to work on different parts of the stack simultaneously.

1.  **Presentation (Client):** The "front end" that the user interacts with. Its primary job is to gather input and display data. It should contain minimal business logic.
2.  **Business Logic (Server):** The "brain" of the application. This layer enforces rules (e.g., "A volunteer cannot be assigned more than three tasks per day").
3.  **Persistence (Database):** The "memory" of the application. It handles the long-term storage and retrieval of information.

### Network Protocols and Caching

Communication between these layers typically happens over network protocols. Most modern web applications use `HTTPS` with `REST` or `GraphQL` for data exchange. 

To improve performance, we implement **caching layers**. A cache stores copies of frequently accessed data in a fast-access location (like memory). For example, if your app displays a list of humanitarian aid categories that rarely changes, you might cache that list in `Redis` on the server or in the browser's `LocalStorage` to avoid unnecessary database queries or network requests.

## SPA vs. SSR Tradeoffs

When designing the presentation layer, you must choose between a Single Page Application (SPA) and Server-Side Rendering (SSR).

| Feature | Single Page Application (SPA) | Server-Side Rendering (SSR) |
| :--- | :--- | :--- |
| **User Experience** | Fluid, app-like transitions after initial load. | Page reloads on navigation, but faster first "meaningful" paint. |
| **Development** | Separate Frontend/Backend teams (API-first). | Logic is often more coupled with the server. |
| **SEO** | Harder to optimize (requires hydration). | Excellent "out of the box" SEO. |
| **Offline Capability** | Better suited for "offline-first" via Service Workers. | Difficult to implement without a constant connection. |

For many humanitarian projects where internet connectivity is intermittent (the "disconnected" or "low-bandwidth" scenario), an SPA with robust local caching is often the preferred design choice.

## Summary

The design phase is where we turn our research into a structured plan. By decomposing our domain into components and applying engineering principles like SRP and low coupling, we create a system that is maintainable and scalable. We use diagrams to communicate these ideas clearly, ensuring that everyone on the team understands the boundaries between the presentation, business logic, and persistence layers.

In the next section, we will take these design concepts and apply them to specific **Architecture Definitions**, where we map out the exact structural components and their technical interactions.