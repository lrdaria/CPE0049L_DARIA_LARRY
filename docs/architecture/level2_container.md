# Level 2: Container Diagram

```mermaid
graph TD

User((Student))

subgraph Course Enrollment Platform

Gateway[API Gateway]

Course[Course Service]

Enrollment[Enrollment Service]

Auth[Authentication Service]

DB[(Course Database)]

end

User -->|HTTPS| Gateway

Gateway --> Course

Gateway --> Enrollment

Gateway --> Auth

Course --> DB

Enrollment --> DB

Auth --> DB
```