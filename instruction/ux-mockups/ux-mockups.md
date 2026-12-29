# UX mockups

In the preceding topics of the Design module, we moved from abstract domain definitions to a rigorous architectural foundation. We established the structural components of our system, defined how data flows between client and server, and set strict Service Level Objectives (SLOs) to ensure reliability. Now, we transition from the "how it works" to the "how it looks and feels." 

UX mockups are the visual bridge between the technical architecture and the human beings who will use the software. In the context of SE Studio, where we build enterprise-quality software for humanitarian purposes, mockups are not merely aesthetic exercises; they are functional blueprints that validate our architectural assumptions and ensure our solution is accessible to the populations we serve.

## From Architecture to Interface

A common mistake in software engineering is treating user interface (UI) design as a separate, secondary phase. In a well-integrated design process, the UI is the visual manifestation of the architectural boundaries we have already defined. If our architecture identifies a "Client" layer responsible for presentation logic, the mockup defines exactly what that logic must support.

When we look at our class diagrams and sequence diagrams, we see the "bones" of the system. Mockups provide the "skin." For example, if our architecture includes a `UserSession` object with specific attributes, our mockup must provide the visual fields to capture or display those attributes. If our SLOs dictate a high-speed response for data entry, our mockup should favor efficient, keyboard-friendly layouts over heavy, asset-laden graphics that might increase latency.

## The Spectrum of Fidelity

Design is an iterative process that moves from low-fidelity concepts to high-fidelity specifications. Understanding where you are in this spectrum prevents wasted effort.

### Wireframes (Low-Fidelity)
Wireframes are the architectural blueprints of the UI. They focus on layout, information hierarchy, and functionality without getting distracted by colors, typography, or branding. 
- **Purpose:** To validate the flow of the application and the placement of elements.
- **Visuals:** Gray boxes, placeholder text (lorem ipsum), and simple icons.
- **Focus:** Does the user know where to click to submit a report? Is the navigation intuitive?

### Mockups (High-Fidelity)
Mockups are the "pixel-perfect" representations of the final product. They incorporate the design system, brand identity, and actual content.
- **Purpose:** To provide a visual specification for developers and a realistic preview for stakeholders.
- **Visuals:** Exact colors, typography, spacing (e.g., `padding: 16px`), and high-quality imagery.
- **Focus:** Does the interface look professional? Does it meet accessibility standards for contrast and readability?

## The Design Workflow

In the SE Studio environment, we follow a path that ensures our visual designs are grounded in the technical reality of the system.

```mermaid
%%{init: { 'theme': 'neutral', 'themeVariables': { 'mainBkg': '#ffffff', 'lineColor': '#000000', 'primaryTextColor': '#000000', 'actorBorder': '#000000', 'participantBorder': '#000000', 'noteBorderColor': '#000000' } }}%%
flowchart TD
    A[Architecture Definition] --> B[Information Architecture]
    B --> C[Low-Fidelity Wireframes]
    C --> D[User Flow Validation]
    D --> E[High-Fidelity Mockups]
    E --> F[Technical Feasibility Review]
    F --> G[Implementation]
```

This workflow ensures that before a single line of CSS is written, we have verified that the design is both usable for the actor and implementable by the engineer.

## Design Systems and Component Thinking

Modern UI design mirrors modern software architecture through the use of **Component-Based Design**. Just as we use the Single Responsibility Principle to define our backend classes, we use it to define our UI components.

A design system is a collection of reusable components guided by clear standards. Instead of designing every page from scratch, we design a set of primitive components:
- **Atoms:** Buttons, input fields, labels.
- **Molecules:** A search bar (input field + button).
- **Organisms:** A navigation header or a data table.

By creating mockups using a component-based approach, we ensure consistency across the application. If a "Submit" button has a specific `border-radius` and `background-color` in one mockup, it should be identical in every other view. This consistency reduces the cognitive load on the user and simplifies the implementation for the developer.

## Accessibility and Humanitarian Considerations

In SE Studio, our "customers" are often in high-stakes or resource-constrained environments. This adds a layer of responsibility to our mockups:
- **Low Bandwidth:** Does the design rely on massive image assets that will fail to load on a 3G connection?
- **Color Blindness:** Is information conveyed through color alone (e.g., a red border for an error), or are there also icons and text labels?
- **Device Diversity:** Will this layout work on a five-year-old Android phone as well as it does on a high-end MacBook?

We use the Web Content Accessibility Guidelines (WCAG) as our metric. Our mockups should target at least AA compliance, ensuring that font sizes are legible and contrast ratios (often `4.5:1` for standard text) are maintained.

## Technical Constraints and Mockups

A mockup is a promise made by the designer to the user, but it is also a request made to the developer. Effective designers must understand the constraints of the medium:
- **The Box Model:** Everything in web design is a box. Understanding `margin`, `border`, `padding`, and `content` helps in creating realistic layouts.
- **State Representation:** A mockup isn't just a static image; it must account for different states. What does the button look like when it is `disabled`? What does the list look like when it is empty (`null` or `[]`)? What happens during a `loading` state?
- **Responsive Breaks:** How does the `12-column` grid collapse when the viewport width is less than `768px`?

## Common Challenges and Solutions

| Challenge | Description | Solution |
| :--- | :--- | :--- |
| **The "Pretty but Impossible" Trap** | Sometimes a mockup looks beautiful but requires a backend query that would violate our SLOs for latency. | Conduct a "Technical Feasibility Review" early. If a dashboard requires a real-time aggregate of a billion rows, the UI should reflect a cached or "as of" timestamp rather than promising live updates. |
| **Scope Creep through UI** | It is easy to add a "small" button in a mockup that actually requires an entire new microservice to support. | Map every UI element back to the Architecture Definition. If the element doesn't have a corresponding domain object or service, either update the architecture or remove the element. |
| **Ignoring the "Edge" Cases** | Designing for the "happy path" where every user has a short name and a profile picture. | Use "stress-test" data in your mockups. What happens if a user's name is 50 characters long? What if the data hasn't been synced yet? |

## Summary

UX mockups transform our structural architecture into a tangible experience. By moving from low-fidelity wireframes to high-fidelity components, we create a blueprint that respects both the user's needs and the system's technical constraints. In the humanitarian context of SE Studio, these mockups are vital for ensuring that our software is not only functional but accessible and reliable for those who need it most. 

As you move forward, remember that the mockup is a living document. It will evolve as you encounter security requirements and implementation hurdles, but it should always remain grounded in the core domain and architectural principles established at the start of the Design module.
