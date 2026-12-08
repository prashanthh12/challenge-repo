# SOLID Principles

## Overview

SOLID is a collection of five object-oriented design principles popularized by Robert C. Martin (Uncle Bob). They help developers write maintainable, extensible, loosely coupled and testable software.

| Letter | Principle | Core idea |
| --- | --- | --- |
| S | Single Responsibility Principle (SRP) | One reason to change |
| O | Open/Closed Principle (OCP) | Open for extension, closed for modification |
| L | Liskov Substitution Principle (LSP) | Subtypes must preserve their parent's contract |
| I | Interface Segregation Principle (ISP) | Prefer small, focused interfaces |
| D | Dependency Inversion Principle (DIP) | Depend on abstractions, not concrete implementations |

## 1. Single Responsibility Principle (SRP)

**A class should have only one reason to change.**

A class should focus on one responsibility instead of combining unrelated tasks.

- **Violation:** An `Employee` class calculates salaries, saves data and generates reports.
- **Solution:** Separate these responsibilities into dedicated classes.

```java
class SalaryCalculator {
    void calculateSalary() { /* Salary logic */ }
}

class EmployeeRepository {
    void saveEmployee() { /* Database logic */ }
}

class ReportGenerator {
    void generateReport() { /* Report logic */ }
}
```

**Benefit:** Easier maintenance, debugging and testing.

## 2. Open/Closed Principle (OCP)

**Software entities should be open for extension but closed for modification.**

New functionality should be introduced without unnecessarily modifying existing, working code.

- **Violation:** A payment service uses an expanding chain of `if-else` statements for every payment type.
- **Solution:** Define a common payment interface and implement each payment method separately.

```java
interface Payment {
    void pay();
}

class UPIPayment implements Payment {
    public void pay() {
        System.out.println("UPI payment");
    }
}

class CardPayment implements Payment {
    public void pay() {
        System.out.println("Card payment");
    }
}

class PaymentService {
    void process(Payment payment) {
        payment.pay();
    }
}
```

A new `CashPayment` implementation can be added without changing `PaymentService`.

**Benefit:** Extensibility and reduced regression risk.

## 3. Liskov Substitution Principle (LSP)

**Objects of a parent type should be replaceable with objects of its subtypes without breaking expected behaviour.**

Subclasses must respect the behavioural contracts of their parent classes.

- **Violation:** A `Penguin` extends `Bird` but throws an exception when the inherited `fly()` method is called.
- **Solution:** Separate flying behaviour from the general bird abstraction.

```java
class Bird {
    void eat() {
        System.out.println("Eating");
    }
}

class FlyingBird extends Bird {
    void fly() {
        System.out.println("Flying");
    }
}

class Sparrow extends FlyingBird { }
class Penguin extends Bird { }
```

A `Penguin` can substitute for a `Bird` without violating its contract. It is not required to support flying.

**Benefit:** Predictable inheritance and reliable polymorphism.

## 4. Interface Segregation Principle (ISP)

**Clients should not be forced to depend on methods they do not use.**

Split large interfaces into smaller, focused interfaces based on client needs.

- **Violation:** A `Worker` interface requires both `work()` and `eat()`, forcing a robot to implement `eat()`.
- **Solution:** Separate working and eating into independent interfaces.

```java
interface Workable {
    void work();
}

interface Eatable {
    void eat();
}

class Human implements Workable, Eatable {
    public void work() { System.out.println("Working"); }
    public void eat() { System.out.println("Eating"); }
}

class Robot implements Workable {
    public void work() { System.out.println("Working"); }
}
```

**Benefit:** Fewer unnecessary dependencies and more flexible interfaces.

## 5. Dependency Inversion Principle (DIP)

**High-level and low-level modules should both depend on abstractions. Abstractions should not depend on details; details should depend on abstractions.**

Business logic should not be tightly coupled to specific infrastructure implementations.

- **Violation:** `UserService` directly creates and depends on `MySQLDatabase`.
- **Solution:** Depend on a `Database` interface and supply an implementation through constructor injection.

```java
interface Database {
    void save();
}

class MySQLDatabase implements Database {
    public void save() { System.out.println("Saved to MySQL"); }
}

class PostgreSQLDatabase implements Database {
    public void save() { System.out.println("Saved to PostgreSQL"); }
}

class UserService {
    private final Database db;

    UserService(Database db) {
        this.db = db;
    }

    void saveUser() {
        db.save();
    }
}
```

Usage:

```java
UserService service = new UserService(new PostgreSQLDatabase());
service.saveUser();
```

**Benefit:** Loose coupling, interchangeable implementations and easier unit testing.

## Practical Application: Pet Pulse

Possible design improvements in a pet rescue and adoption application:

| Principle | Example |
| --- | --- |
| SRP | Separate authentication, rescue, adoption and notification services. |
| OCP | Add SMS or push notifications through new implementations. |
| LSP | Ensure notification implementations fulfil the same behavioural contract. |
| ISP | Separate reporting, rescue management and adoption interfaces according to client needs. |
| DIP | Depend on a rescue repository abstraction instead of directly coupling business logic to Firebase. |

## Interview Revision

- **SRP vs ISP:** SRP focuses on reasons to change; ISP focuses on client-facing interface dependencies.
- **OCP vs LSP:** OCP focuses on extensibility; LSP ensures safe subtype substitution.
- **DIP vs DI:** Dependency Inversion is a design principle; Dependency Injection is a technique for providing dependencies.
- **Advantages of SOLID:** Maintainability, extensibility, testability, loose coupling and clearer responsibilities.

## Interview-ready Answer

SOLID is a set of five object-oriented design principles that improve software maintainability, extensibility and testability. It encourages separation of responsibilities, safe extension, correct inheritance, focused interfaces and dependency on abstractions rather than concrete implementations.

> SOLID principles are design guidelines, not rigid rules. Apply them where they improve the design without introducing unnecessary complexity.
