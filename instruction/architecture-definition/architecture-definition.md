# Architecture definition

In the previous module, you explored the messy, experimental world of prototyping. You used "burn-it-down" milestones and intentional language dissonance to ensure your research prototypes didn't accidentally become the foundation of your production system. Now that you have validated your core logic and identified how users like nurses or field workers interact with your system, it is time to build the actual foundation. 

Architecture definition is the process of mapping out the structural design of your software system. It is the bridge between the conceptual domain—the actors and objects in the real world—and the technical implementation. In the context of SE Studio, this means creating a blueprint that is robust enough to handle enterprise-grade requirements while remaining flexible enough to adapt to humanitarian needs.

## From Domain to Architecture

Every great architecture begins with a deep understanding of the domain. If you are building a system for tracking vaccine distribution in rural clinics, your architecture must be centered on the reality of those clinics, the health workers (actors), the vaccine vials (objects), and the delivery schedules (interactions).

By grounding the design in the domain definition, you ensure that the technical components reflect the actual problem space. Instead of building a generic "User Management" system, you build a "Clinic Staff Identity Provider." This domain-centric approach prevents technical debt by ensuring the software’s structure mirrors the business logic it supports.

## The 10,000 Foot View

Before diving into lines of code, we must visualize the system as a whole. A high-level architectural diagram identifies the top-level components and the primary ways they interact. This view ignores the "how" (the specific database queries or UI frameworks) and focuses on the "what" (the functional blocks of the system).

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    Client[Presentation Layer: Mobile/Web App]
    Gateway[API Gateway / Load Balancer]
    Auth[Identity Service]
    Core[Business Logic: Resource Management]
    Notify[Notification Service]
    DB[(Persistence Layer: Primary Database)]
    Cache[(Caching Layer: Redis)]

    Client <--> Gateway
    Gateway <--> Auth
    Gateway <--> Core
    Core <--> Notify
    Core <--> DB
    Core <--> Cache
```

Once this high-level map is established, we decompose these components. We look for shared functionality and apply the principle of "separation of concerns." If both the Resource Management and Notification services need to calculate delivery distances, we might pull that logic into a shared utility or a dedicated "Geospatial Service" to avoid duplication.

## Core Software Engineering Principles

A well-defined architecture is governed by established engineering principles. In SE Studio, we use these principles to ensure our code is maintainable long after the initial development team moves on.

### The Pillars of Object-Oriented Design

*   **Abstraction**: Hiding complex implementation details and showing only the necessary features of an object. In a humanitarian logistics app, a `Transport` abstraction might hide whether the vehicle is a truck, a drone, or a motorbike.
*   **Encapsulation**: Bundling data and methods that work on that data within a single unit (class) and restricting access to some of the object's components. This prevents external services from accidentally corrupting a `PatientRecord`'s state.
*   **Inheritance**: A mechanism where a new class reaches into an existing class to inherit its properties. A `HighUrgencyAlert` might inherit from a base `Alert` class.
*   **Polymorphism**: The ability of different types to be treated as instances of a common parent class. For example, both `SMSNotifier` and `EmailNotifier` can implement a `send()` method defined in a `Notifier` interface.
*   **Aggregation**: A "has-a" relationship where the child can exist independently of the parent. A `Hospital` has a list of `Doctors`; if the hospital closes, the doctors still exist as entities.

### Structural Quality: Cohesion and Coupling

*   **Cohesion**: Refers to how closely related the responsibilities of a single module are. We strive for high cohesion, where a `BillingModule` only handles billing, not patient diagnostics.
*   **Coupling**: Refers to the degree of direct knowledge that one element has of another. We strive for low coupling; changing the database schema should not require rewriting the UI rendering logic.
*   **Immutability**: The practice of ensuring an object's state cannot be modified after it is created. This is vital in auditing humanitarian aid; once a `Transaction` is logged, it should be immutable to prevent fraud.

### The SOLID Principles

*   **Single Responsibility**: A class should have one, and only one, reason to change. A `ReportGenerator` should not also be responsible for saving reports to the database.
*   **Open/Closed Principle**: Software entities should be open for extension but closed for modification. You should be able to add a new `CurrencyConverter` without changing the existing `PaymentProcessor` code.
*   **Liskov Substitution**: Objects of a superclass should be replaceable with objects of its subclasses without breaking the application.
*   **Interface Segregation**: Clients should not be forced to depend on methods they do not use. Instead of one massive `StaffActions` interface, use smaller interfaces like `CanViewRecords` and `CanPrescribeMedication`.
*   **Dependency Inversion**: High-level modules should not depend on low-level modules; both should depend on abstractions. Your `OrderService` should depend on an `IMailService` interface, not a specific `SendGridLogger` class.

## Documenting the Architecture

Architecture isn't just a mental model; it must be communicated through standardized diagrams.

1.  **Class Diagrams**: These illustrate the static structure of the system, showing classes, attributes, methods, and the relationships between objects.
2.  **Sequence Diagrams**: These map out the dynamic behavior of the system, showing how objects interact over time to fulfill a specific use case (e.g., "How a user registers for a clinic visit").
3.  **ER (Entity-Relationship) Diagrams**: These focus specifically on the data layer, defining the tables, columns, and relationships (one-to-many, many-to-many) in the database.

## System Boundaries and Tiers

A clean architecture defines strict boundaries between layers. This is often represented in a three-tier architecture:

*   **Client (Presentation)**: The UI logic (e.g., React, Flutter). It focuses on user experience and input validation.
*   **Server (Business)**: The "brains" of the system. This layer enforces business rules and processes data.
*   **Database (Persistence)**: Where data lives. This layer ensures data integrity and provides efficient retrieval.

### Network and Performance

Communication between these layers typically happens over **HTTP/HTTPS** using RESTful APIs or WebSockets for real-time updates. To handle scale, especially in regions with intermittent internet, we implement **Caching Layers**. A cache (like Redis) stores frequently accessed data in memory, reducing the load on the primary database and speeding up response times for users.

## SPA vs. SSR: The Architectural Tradeoff

When designing the presentation layer, you must choose between a Single Page Application (SPA) and Server-Side Rendering (SSR).

| Feature | Single Page Application (SPA) | Server-Side Rendering (SSR) |
| :--- | :--- | :--- |
| **Rendering** | Client-side (in the browser). | Server-side (before the page reaches the browser). |
| **Initial Load** | Slower (must download large JS bundles). | Faster (browser receives ready-to-display HTML). |
| **Interactivity** | Very high; feels like a desktop app. | Lower; requires more page refreshes. |
| **SEO** | Challenging (though improving). | Excellent out of the box. |
| **Ideal For** | Complex dashboards, data-heavy tools. | Content-rich sites, public-facing portals. |

In the context of SE Studio, if you are building a data-entry tool for field workers where every millisecond of interaction counts once the app is loaded, an **SPA** is often the right choice. If you are building a public health information portal that needs to be indexed by search engines and work on low-power devices, **SSR** might be superior.

## Common Challenges and Solutions

| Challenge | Description | Solution |
| :--- | :--- | :--- |
| **The "Everything" Class** | A common trap where a single class (like `SystemManager`) handles everything. | Use the Single Responsibility Principle to decompose it into smaller, focused services. |
| **Database Bottlenecks** | As your humanitarian project grows, the database becomes a single point of failure. | Implement read-replicas, use caching layers, and ensure your ER diagram is optimized for the most common query patterns. |
| **Leaky Abstractions** | Implementation details of the database "leak" into the UI. | Use Data Transfer Objects (DTOs) to map internal database models to clean, UI-friendly structures. |

## Summary

Architecture definition is the intentional act of creating order out of the chaos of prototyping. By grounding your design in the domain and adhering to core engineering principles like SOLID and low coupling, you create a system that is resilient, maintainable, and fit for the high-stakes environment of humanitarian software development. Whether you are choosing between an SPA or SSR, or defining how a client interacts with a database, every architectural decision should be a deliberate choice that serves the ultimate goal of the project.
