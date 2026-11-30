---
course: Advanced Programming in Java
session: 3
title: Visibility, Interfaces and Abstract Classes
subtitle: Access modifiers · encapsulation · interfaces · abstract classes · a wagon model
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

# Visibility, Interfaces and Abstract Classes {.title}

::: notes
Time plan for today (3 h): recap 10 min · visibility and encapsulation + exercises 1–2 50 min · break 10 min · interfaces 30 min · abstract classes 25 min · wagon model exercise 40 min · wrap-up 5 min · ~10 min buffer.
Before starting: Git › Update Project (modules visibility and interfaces). Quick feedback round on the pace of sessions 1–2 if not done yet.
:::

---

# Today's Agenda

1. Recap: constructors and inheritance
2. Visibility: `public`, `protected`, package, `private`
3. Encapsulation: hide the data, protect the rules
4. Interfaces: contracts for classes
5. Abstract classes: half-finished superclasses
6. Exercise: a wagon model with all three

::: notes
Time and format guide (not shown to students):
0:00 Recap (pairs) · 0:10 Visibility (input + demo) · 0:30 Encapsulation (input + exercises 1–2) · 1:00 Break · 1:10 Interfaces (input + demo) · 1:40 Abstract classes (input + demo) · 2:05 Wagon model (exercise 3 + discussion) · 2:45 Wrap-up · ~10 min buffer.
:::

---

# Recap: What Is Wrong?

```java
public class Train {
    private String number;
    public Train(String number) { this.number = number; }
}

public class RegionalTrain extends Train {
    private String zone;
    public RegionalTrain(String number, String zone) {
        this.zone = zone;
        super(number);
    }
}
```

::: callout
Find the problem and fix it. Then: why does `RegionalTrain` need `super(...)` at all?
:::

::: notes
Classic rule: super(...) must be the first statement of the constructor (newer Java versions allow some statements before super(...) as long as they do not use this — mention only if a student asks). Without an explicit super(...), Java would call super() — but Train has no constructor without parameters, so the call is mandatory.
:::

---

# Visibility {.section}

---

# Four Access Levels

| Modifier | Same class | Same package | Subclass (other package) | Everywhere |
|---|---|---|---|---|
| `public` | ✓ | ✓ | ✓ | ✓ |
| `protected` | ✓ | ✓ | ✓ | — |
| *(none)* — package-private | ✓ | ✓ | — | — |
| `private` | ✓ | — | — | — |

::: columns
- Applies to fields, constructors and methods
- Top-level classes are `public` or package-private
|||
- Rule of thumb: **as restrictive as possible**
- Fields `private`, methods `public` only if others need them
:::

::: source
Gosling et al. (2025, Section 6.6); Oracle (n.d.-a); adapted from Eckstein (2026).
:::

::: notes
Demo: VisibilityDemoTest (same package) and OtherPackageDemoTest (other package, plus a subclass). Uncomment the lines and show the compiler messages. Package-private is the default when no keyword is written — a frequent source of "why can't I access this?" questions.
:::

---

# Encapsulation: Hide the Data, Protect the Rules

```java
public class Ticket {
    private int priceCents;                       // nobody outside can set it directly

    public int getPriceCents() {                  // getter: read access
        return priceCents;
    }

    public void setPriceCents(int priceCents) {   // setter: write access with a check
        if (priceCents >= 0) {
            this.priceCents = priceCents;
        }
    }
}
```

- **Information hiding:** other classes use the methods, not the fields — the inside can change without breaking them
- **Invariants:** rules that must always hold (no negative price) are checked in one place
- **Immutable objects:** `private final` fields and no setters — the object never changes after construction

::: source
Bloch (2018, Items 15–17); course project, module `visibility` (demo `Ticket`).
:::

::: notes
Ask: why not just a public field and "everybody promises not to set a negative price"? Because the compiler does not enforce promises, and the rule would have to be checked everywhere. Ignoring an invalid value is the simplest reaction for now; in session 7 we throw an exception instead, which is usually better.
Getters and setters are not automatically good: only add a setter if the value really may change.
:::

---

# Exercise: Passengers and Reservations {.exercise}

In module `visibility`, implement the two classes in `exercise/` until `VisibilityExerciseTest` is green:

1. `Passenger` — name and age, **private** fields, getters and setters that keep the rules (no blank name, age 0–120), and `isChild()`
2. `SeatReservation` — **immutable**: `private final` fields, getters, no setters, and a `label()` for the ticket

::: callout
Some tests inspect your class itself: they fail if a field is not `private` or a reservation has a setter.
:::

::: notes
The tests use reflection (Field, Modifier) — no need to explain it in detail; it is the test checking the design. Discussion question: which fields of Passenger should be final? (Probably none — names and ages change; but a passenger ID would be final.)
:::

---

# Interfaces {.section}

---

# An Interface Is a Contract

```java
public interface Vehicle {
    String id();                          // WHAT every vehicle offers ...
    int maxSpeedKmh();

    default String describe() {           // ... optionally with a default behaviour
        return id() + " (max. " + maxSpeedKmh() + " km/h)";
    }
}

public class Train implements Vehicle {   // ... and HOW a train does it
    @Override public String id() { return number; }
    @Override public int maxSpeedKmh() { return maxSpeedKmh; }
}
```

- An interface describes **what** a class can do, not **how** — it cannot be instantiated
- A class **implements** an interface and must provide all abstract methods
- A class can implement **several** interfaces — but extend only one class

::: source
Gosling et al. (2025, Chapter 9); course project, module `interfaces` (demo `Vehicle`); adapted from Eckstein (2026).
:::

::: notes
In a railway system, a rail replacement bus is not a train, but for the passenger information it is a vehicle with an ID and a speed — the interface lets both be treated the same way. Demo: InterfaceDemoTest, demo 5.
:::

---

# What Can Go into an Interface?

::: columns
**Allowed**

- Abstract methods (implicitly `public abstract`)
- Constants (implicitly `public static final`)
- `default` methods with a body
- `static` methods
- `private` helper methods
|||
**Not allowed**

- Instance fields (state)
- Constructors
- `protected` or `final` methods
:::

::: callout
Well-known interfaces from the class library: `Comparable` (sort order), `Runnable` (a task), `List` and `Map` (session 4).
:::

::: source
Gosling et al. (2025, Sections 9.3 and 9.4); adapted from Eckstein (2026).
:::

::: notes
Default methods exist since Java 8 so that interfaces can be extended without breaking existing implementations. Private interface methods since Java 9. Keep the focus on abstract methods: that is the contract.
:::

---

# Why Interfaces?

::: cards
### Program against the contract
Code that uses `Vehicle` works with every vehicle — today's train, tomorrow's bus — without change.

### Several roles
A passenger wagon can be a `Wagon` and `Bookable` at the same time.

### Exchangeable parts
Tests can use a simple stand-in implementation; the real one comes later.

### Clear API
The interface is the agreed boundary between teams: who provides, who uses.
:::

::: source
Adapted from Eckstein (2026); Oracle (n.d.-b).
:::

::: notes
API = application programming interface. Ask students for APIs they know from W4WI_103 or work (REST APIs, SAP BAPIs). The Java interface is the same idea at code level.
:::

---

# Abstract Classes {.section}

---

# A Half-Finished Superclass

```java
public abstract class RollingStock {
    private final String number;                  // state shared by all subclasses

    protected RollingStock(String number) { this.number = number; }

    public String getNumber() { return number; }  // finished method

    public abstract double weightTons();          // no body: subclasses must implement it

    public String label() {                       // finished method using the abstract one
        return number + " (" + weightTons() + " t)";
    }
}
```

- `abstract` classes **cannot be instantiated**; they exist to be extended
- A class with an abstract method must itself be abstract
- A subclass implements **all** abstract methods — or is abstract too

::: source
Gosling et al. (2025, Sections 8.1.1.1 and 8.4.3.1); course project, module `interfaces` (demo `RollingStock`).
:::

::: notes
Demo: InterfaceDemoTest, demo 6 (Locomotive and CoachWagon). label() calls weightTons() — which implementation runs depends on the object: a preview of polymorphism (session 9). Note the floating-point delta in assertEquals for doubles.
:::

---

# Interface or Abstract Class?

| | Interface | Abstract class |
|---|---|---|
| State (fields) | No (only constants) | Yes |
| Constructors | No | Yes |
| Finished methods | `default` methods | Any |
| How many per class? | Any number (`implements`) | One (`extends`) |
| Typical use | A role or ability: *can be booked* | A common base with shared code: *every wagon has a position* |

::: callout
Often both: an interface as the contract, an abstract class implementing the common part, concrete classes for the rest.
:::

::: source
Bloch (2018, Item 20); adapted from Eckstein (2026).
:::

::: notes
This is exactly the structure of the wagon exercise: interface Wagon (contract), abstract DefaultWagon (position — shared code), PassengerWagon and FreightWagon (load), and the role interface Bookable for passenger wagons only. Good oral-exam question: "When would you choose an interface, when an abstract class?"
:::

---

# Exercise: The Wagon Model {.exercise}

| Type | Kind | Relation | Responsible for |
|---|---|---|---|
| `Wagon` | interface (given) | — | `getPosition`, `setPosition`, `loadDescription` |
| `Bookable` | interface (given) | — | `book`, `freeSeats` |
| `DefaultWagon` | abstract class | `implements Wagon` | the position — shared by all wagons |
| `PassengerWagon` | class | `extends DefaultWagon implements Bookable` | seats, bookings, "64 seats" |
| `FreightWagon` | class | `extends DefaultWagon` | maximum load, "60 t" |

Implement `DefaultWagon`, `PassengerWagon` and `FreightWagon` in module `interfaces` until `InterfacesExerciseTest` is green. The interfaces are given.

::: notes
Order: DefaultWagon first (position), then FreightWagon (simplest), then PassengerWagon with booking. Discussion: why is DefaultWagon abstract? (It does not implement loadDescription — it cannot know the load.) Why is Bookable a separate interface and not part of Wagon? (Freight wagons cannot be booked — interface segregation.) A failed booking must change nothing.
:::

---

# Optional: Model It with AI — and Check It {.exercise .optional}

1. Ask an AI tool: *"Create a Java class hierarchy for railway wagons with one interface, one abstract class and two concrete classes."*
2. Compare with our model: what is in the interface, what in the abstract class?
3. Check visibility: are the fields `private`? Are there setters that should not exist?

::: notes
Typical findings: public or protected fields in the abstract class, getters and setters for everything, the interface duplicating every method of the abstract class, no reason given why something is abstract. Good preparation for the oral exam: justify each design decision.
:::

---

# Wrap-up and Outlook

::: columns
**Today**

- Four access levels; as restrictive as possible
- Encapsulation: private fields, methods that keep the rules, immutable objects
- Interfaces: contracts, several per class, default methods
- Abstract classes: shared state and code, abstract methods
|||
**Next session: collections, control structures and operators**

- `List`, `Set`, `Map` and `Queue`
- Loops and `switch` expressions
- Logical operators
- A train as a list of wagons
:::

::: callout
Before next session: finish the exercises, try worksheet 3, and run **Git › Update Project**.
:::

---

# References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Eckstein, T. (2026). *Programmierung II mit Java* [Unpublished course material]. DHBW Mannheim.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Oracle. (n.d.-a). *Controlling access to members of a class*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html
- Oracle. (n.d.-b). *Interfaces and inheritance*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/java/IandI/index.html
