# OOP Refresh – Object-Oriented Programming

## Overview

Object-Oriented Programming (OOP) is a programming paradigm
that organizes software into objects containing data and
behaviour. It helps build modular, reusable, maintainable
and extensible software systems.

## 1. Encapsulation

Encapsulation protects an object's internal state by
restricting direct access to its data and providing
controlled access through methods.

Example: A BankAccount class keeps its balance private
and allows modifications through deposit() and withdraw().

Benefits:
- Data protection
- Controlled access
- Prevention of invalid state
- Improved maintainability

## 2. Inheritance vs Composition

### Inheritance (IS-A)

Inheritance allows a child class to extend the properties
and behaviour of a parent class.

Example: Dog extends Animal.

### Composition (HAS-A)

Composition builds functionality by combining objects
and delegating responsibilities to them.

Example: A Car contains an Engine object.

| Inheritance | Composition |
|-------------|-------------|
| IS-A relationship | HAS-A relationship |
| Uses extends | Uses object references |
| Often tightly coupled | Can be loosely coupled |
| Reuses parent behaviour | Reuses component behaviour |
| Less flexible | More flexible with interfaces |

Prefer composition over inheritance when behaviour
needs to change independently.

## 3. Interfaces and Abstract Classes

An interface defines a contract that implementing
classes must follow.

An abstract class provides a common base with shared
state, implemented methods and abstract methods.

- Interface: defines common capabilities.
- Abstract class: shares state and behaviour.
- Java supports implementing multiple interfaces.
- Java allows extending only one class.

## 4. Polymorphism

Polymorphism allows the same operation to behave
differently depending on its implementation.

Types:
- Compile-time: Method overloading.
- Runtime: Method overriding.

Example: Different payment classes implement the
same pay() method with different behaviour.

## 5. Practical Design – Payment System

```java
interface Payment {
    void pay(double amount);
}

class UpiPayment implements Payment {
    public void pay(double amount) {
        System.out.println("UPI: " + amount);
    }
}

class CardPayment implements Payment {
    public void pay(double amount) {
        System.out.println("Card: " + amount);
    }
}

class Checkout {
    private final Payment payment;

    Checkout(Payment payment) {
        this.payment = payment;
    }

    void completeOrder(double amount) {
        payment.pay(amount);
    }
}

public class Main {
    public static void main(String[] args) {
        Checkout order = new Checkout(new UpiPayment());
        order.completeOrder(500);
    }
}
```

### Class Relationship

Checkout
    |
    | HAS-A (delegation)
    v
Payment (Interface)
    |
    |-- UpiPayment
    |-- CardPayment

### Why Composition?

Checkout is not a payment method; it uses a payment
method to complete an order.

Composition allows:
- Interchangeable payment implementations.
- Adding new payment methods without changing Checkout.
- Independent testing of components.
- Reduced coupling between classes.
- Better maintainability and extensibility.

This design demonstrates the Strategy Pattern,
Dependency Injection and the Open/Closed Principle.

## Key Takeaways

- Encapsulation protects internal state.
- Abstraction hides implementation details.
- Inheritance represents an IS-A relationship.
- Composition represents a HAS-A relationship.
- Polymorphism enables interchangeable behaviour.
- Prefer composition when designing flexible systems.

Good object-oriented design focuses on clear
responsibilities, low coupling and high cohesion.