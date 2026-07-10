# MIGRATION REPORT

**Course:** CPE0049L – Software Design  
**Project:** Course Enrollment System Migration  
**Student:** Larry Dean Daria  
**Branch:** final-exam-submission  

---

# 1. Introduction

This report documents the migration of the legacy Course Enrollment System from a monolithic Model-View-Controller (MVC) architecture into a microservice-oriented architecture. The migration was performed as part of the Software Design Final Examination.

The migration also demonstrates the implementation of the Factory Design Pattern and the Strategy Design Pattern while documenting the architectural improvements and manual verification of AI-assisted code generation.

---

# 2. Legacy System Overview

The original system follows the MVC (Model-View-Controller) design pattern.

## Components

### Model

The CourseModel class is responsible for:

- storing course information
- retrieving available courses
- processing student enrollment

The application stores its data using an in-memory Python dictionary.

### View

The ConsoleView class provides a console interface that:

- displays available courses
- displays success/error messages
- accepts user input

### Controller

The AppController coordinates communication between the View and the Model.

Application Flow:

User
↓

Console View
↓

Controller
↓

Course Model
↓

Dictionary Database

---

# 3. C4 Level 2 Container Diagram

The legacy application was redesigned into the following logical containers:

- API Gateway
- Authentication Service
- Course Service
- Enrollment Service
- Course Database

The updated container diagram is documented in:

docs/architecture/level2_container.md

---

# 4. Code Smells Identified

## Code Smell 1 – Hardcoded Database

The application stores all course information inside a Python dictionary.

Problems:

- Data is not persistent.
- Difficult to scale.
- No database abstraction.

Improvement:

Move data storage into a dedicated database service.

---

## Code Smell 2 – Tight Coupling

The controller directly creates instances of CourseModel and ConsoleView.

Example:

```python
self.model = CourseModel()
self.view = ConsoleView()
```

Problems:

- Difficult to test.
- Difficult to replace implementations.

Improvement:

Use the Factory Pattern for dynamic object creation.

---

## Code Smell 3 – Mixed Responsibilities

The CourseModel performs both data storage and business logic.

Problems:

- Violates the Single Responsibility Principle.
- Difficult to maintain.

Improvement:

Separate business logic into dedicated services.

---

# 5. Migration to Microservices

The monolithic MVC application was reorganized into a microservice-oriented structure.

New project structure:

src/

├── api_gateway/

├── auth_service/

├── course_service/

├── enrollment_service/

├── shared/

└── mvc_app/ (Legacy System)

The legacy MVC application was retained for reference while new services were introduced to improve modularity and maintainability.

---

# 6. Factory Pattern Implementation

The Factory Pattern was implemented to provide dynamic service discovery.

Factory Class:

ServiceFactory

Responsibilities:

- Creates Authentication Service
- Creates Course Service
- Creates Enrollment Service

Benefits:

- Reduced coupling
- Easier maintenance
- Easier extension
- Centralized service creation

Testing verified that the factory correctly instantiated:

- AuthService
- CourseService
- EnrollmentService

---

# 7. Strategy Pattern Implementation

The Strategy Pattern was implemented to process the required dataset.

Dataset:

```text
[78, 82, 91, 65, 40, 99, 88]
```

Two strategies were implemented.

## Strategy A

Encryption Strategy

Algorithm:

XOR Encryption

Key:

```text
0x4F
```

Purpose:

Encrypt each value in the dataset.

---

## Strategy B

Compression Strategy

Compression Factor:

```text
0.85
```

Purpose:

Simulate data compression by multiplying each value by the specified factor.

---

The DataProcessor class allows switching strategies dynamically without modifying existing code.

Benefits:

- Extensible
- Reusable
- Follows the Open/Closed Principle

---

# 8. Manual AI Verification and Corrections

AI tools were used to assist during implementation.

All generated code was manually reviewed before integration.

Corrections made include:

- Updated Python import paths to match the project structure.
- Added __init__.py files to convert directories into Python packages.
- Corrected import statements inside ServiceFactory.
- Verified Factory Pattern output using test_factory.py.
- Verified Strategy Pattern output using test_strategy.py.
- Corrected project folder placement of newly created files.

No AI-generated code was used without manual verification.

---

# 9. Testing and Verification

The following components were tested.

## Factory Pattern

Test File:

test_factory.py

Verified:

✓ AuthService

✓ CourseService

✓ EnrollmentService

---

## Strategy Pattern

Test File:

test_strategy.py

Verified:

✓ Encryption Strategy

✓ Compression Strategy

---

All implemented components executed successfully after correcting the Python package imports.

---

# 10. Conclusion

The migration successfully transformed the legacy MVC application into a modular microservice-oriented architecture.

The implementation introduced the Factory Pattern for dynamic service creation and the Strategy Pattern for flexible data processing.

The new architecture improves:

- Maintainability
- Scalability
- Extensibility
- Code organization

# 11. JWT Cryptographic Handshake

The authentication service uses JSON Web Tokens (JWT) with the HS256 signing algorithm.

Authentication Process:

1. The client submits a username and password.
2. The Authentication Service validates the credentials.
3. A JWT is generated and digitally signed using the server's secret key.
4. The signed JWT is returned to the client.
5. The client stores the token.
6. Every protected request includes the token using:

Authorization: Bearer <JWT_TOKEN>

7. The server verifies the JWT signature before allowing access to protected resources.

This provides stateless authentication while ensuring token integrity and authenticity.

All AI-generated code was manually reviewed, corrected when necessary, and tested before inclusion in the project.