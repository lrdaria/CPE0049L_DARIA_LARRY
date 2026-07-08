# Legacy System Code Smells

## 1. Hardcoded Database

### Description
The application stores all course information inside a Python dictionary within `CourseModel`.

### Problem
- Data is lost when the application stops.
- Difficult to scale.
- Cannot connect to a real database.

### Recommendation
Replace the in-memory dictionary with a database such as PostgreSQL or SQLite.

---

## 2. Tight Coupling

### Description
`AppController` directly creates instances of `CourseModel` and `ConsoleView`.

```python
self.model = CourseModel()
self.view = ConsoleView()
```

### Problem
- Difficult to test.
- Difficult to replace implementations.

### Recommendation
Use the Factory Pattern or Dependency Injection.

---

## 3. Mixed Responsibilities

### Description
`CourseModel` is responsible for storing data and handling enrollment logic.

### Problem
Violates the Single Responsibility Principle.

### Recommendation
Separate the repository layer from the business logic layer.