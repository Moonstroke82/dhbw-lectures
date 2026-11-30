---
course: Advanced Programming in Java
session: 9
title: Polymorphism and Exam Preparation
subtitle: Dynamic binding · programming against abstractions · course review · mock exam in groups of three
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

# Polymorphism and Exam Preparation {.title}

::: notes
Time plan for today (3 h): polymorphism (input + demos) 25 min · polymorphism exercise 25 min · course review 20 min · break 10 min · mock exam in groups of three 70 min (oral part 15 min per group in rotation while the others code; or all groups code 30 min, then two groups present) · exam questions and FAQ 20 min · ~10 min buffer.
Git › Update Project first (modules polymorphism and exam-practice). Remind students that the mock exam is practice — the real exam tasks are different.
:::

---

# Today's Agenda

1. Polymorphism: one call, many behaviours
2. Exercise: a fleet with maintenance intervals
3. Course review: the big picture
4. The exam: format and what is expected
5. Mock exam in groups of three
6. Questions and answers

::: notes
Time and format guide (not shown to students):
0:00 Polymorphism (input + demos 1–2) · 0:25 Exercise · 0:50 Course review · 1:10 Break · 1:20 Mock exam · 2:30 Q&A · ~10 min buffer.
:::

---

# Polymorphism {.section}

---

# One Call, Many Behaviours

```java
public abstract class Ticket {
    public abstract int priceCents();
}
class SingleTicket extends Ticket { public int priceCents() { return km * 20; } }
class ChildTicket extends SingleTicket { public int priceCents() { return super.priceCents() / 2; } }
class DayTicket extends Ticket { public int priceCents() { return 2490; } }

int sum = 0;
for (Ticket t : basket) {
    sum += t.priceCents();       // which version runs is decided by each object at runtime
}
```

- **Polymorphism** ("many forms"): a variable of a supertype can refer to objects of any subtype
- **Dynamic binding:** the JVM calls the method of the actual object — not of the variable type
- Works with superclasses (sessions 2, 5) and interfaces (session 3)

::: source
Gosling et al. (2025, Section 15.12.4.4); adapted from Eckstein (2026); course project, module `polymorphism` (demos 1–2).
:::

::: notes
This connects overriding (session 5), abstract classes and interfaces (session 3) and upcasting (session 2). Demo 1: the same variable t, two objects, two prices.
:::

---

# Why Polymorphism? Replace Type Checks

::: columns
**Without polymorphism**

```java
if (t instanceof ChildTicket) {
    sum += t.getDistanceKm() * 10;
} else if (t instanceof SingleTicket) {
    sum += t.getDistanceKm() * 20;
} else if (t instanceof DayTicket) {
    sum += 2490;
}
```

- Every new ticket type → change here (and in every similar place)
- Order of the checks matters — a classic bug
|||
**With polymorphism**

```java
sum += t.priceCents();
```

- New ticket type → one new class, no change in the cashier
- The knowledge about the price lives in the ticket
- **Open for extension, closed for modification**
:::

::: source
Martin (2003); Bloch (2018, Item 23); course project, module `polymorphism` (demo `Cashier`).
:::

::: notes
Question for the class: why must ChildTicket be checked before SingleTicket in the instanceof version? (ChildTicket is a SingleTicket — the first branch would catch it.) The template method in Ticket.receipt() is another pattern: the fixed steps in the superclass, the varying step overridden.
:::

---

# Exercise: Maintenance in a Fleet {.exercise}

In module `polymorphism`, make `PolymorphismExerciseTest` green:

- **Exercise 1** `Locomotive`, `PassengerCoach`, `FreightWagon` — each returns its own `maintenanceIntervalKm()`; coaches with a dining area need maintenance earlier
- **Exercise 2** `Fleet` — the vehicles due for maintenance and the shortest interval, **without** `instanceof`, `getClass()` or a `switch` on the type

::: callout
`isDueForMaintenance()` is implemented once in `RollingStock` — and still gives a different answer for each type. Why?
:::

::: notes
Answer: isDueForMaintenance() calls the abstract maintenanceIntervalKm(), and dynamic binding picks the subclass implementation (template method). Fleet with streams: filter(RollingStock::isDueForMaintenance), mapToInt(...).min().orElse(0).
:::

---

# Course Review {.section}

---

# The Big Picture

| Part | Sessions | Key ideas |
|---|---|---|
| A · Object-oriented foundations | 1–3 | types and casting · tests first · classes, constructors, inheritance · visibility and encapsulation · interfaces and abstract classes |
| B · Working with the class library | 4–6 | `List`, `Set`, `Map`, `Queue` · `switch` and loops · overloading vs. overriding · associations · enums · generics · lambdas and streams |
| C · Robust code | 7–9 | checked vs. unchecked exceptions · `static` · `equals`/`hashCode` · records · polymorphism |

::: callout
One thread through all sessions: **model the domain**, **hide the details**, **program against abstractions**, **prove it with tests**.
:::

::: notes
Ask each group to pick one session and name the one concept from it they would explain in the exam. Collect on the board; fill gaps.
:::

---

# Typical Questions — Can You Answer Them?

::: cards
### Concepts
Interface vs. abstract class? Overloading vs. overriding? Checked vs. unchecked? Value object vs. entity?

### Collections
Which collection for … and why? Why do `equals` and `hashCode` belong together?

### Code reading
What does this print? Why does this not compile? Which method runs?

### Modelling
Model this scenario: classes, relationships, enums, one method that can fail — and justify each decision.
:::

::: notes
These are the kinds of questions from the worksheets (exam-style tasks). Point students to the exam-style task at the end of each worksheet 1–8 as preparation material.
:::

---

# The Exam

::: columns
**Format**

- Joint exam for both parts of the module (Java + algorithms and data structures)
- 60 minutes in groups of three
- **Oral part** (up to 30 min): modelling a scenario or an interview about concepts and code
- **Written part, live at the computer** (up to 30 min): write and change code in the IDE
|||
**Rules and tips**

- IDE auto-completion is allowed; code generation only if the examiners ask for it
- AI tools are not allowed
- Explain **why**, not only **what**
- Run the tests often; a working small step beats an unfinished big one
:::

::: notes
Details (dates, rooms, the exact split of time and the algorithms part) come from the exam office and the second lecturer. Repeat that the worksheets and the mock exam are practice material, not the exam.
:::

---

# Mock Exam {.section}

---

# Mock Exam: Coding Part {.exercise}

Module `exam-practice`: the seat reservation system of one journey (the scenario from the modelling task in session 7).

- `Seat` (record), `SeatClass` (enum) and `SeatAlreadyReservedException` are given
- Implement `ReservationSystem` until `ReservationSystemTest` is green: copy the seat list, reserve (with exceptions), look up, cancel, free seats sorted, occupancy
- **Time box: 30 minutes.** Work in your group of three at one laptop; rotate who types every 10 minutes

::: callout
Afterwards: explain your design in two minutes. Which collection did you choose for the reservations — and why?
:::

::: notes
Expected design: List.copyOf for the seats; Map<Seat, String> for reservations (Seat is a record → equals/hashCode for free); containsKey for the double check; stream with filter + sorted(comparingInt(wagon).thenComparingInt(number)) for the free seats. Ask the groups that used a List<Reservation> instead of a Map what the cost is (searching every time).
:::

---

# Mock Exam: Oral Part {.exercise}

Each group gets one of these questions; prepare 5 minutes, answer in 5 minutes — every member speaks:

1. Extend your reservation model: reservations for **sections** of the route (Mannheim → Heidelberg). What changes?
2. A colleague stores seats as `String` ("3-61") instead of a record. Discuss advantages and risks.
3. Explain the difference between `SeatAlreadyReservedException` (checked) and `IllegalArgumentException` (unchecked) in your code.
4. Where does your solution use polymorphism, generics or lambdas — and what would the code look like without them?

::: notes
Give feedback on: correct use of terms, justification, whether all three members contributed. Question 1: a Reservation association class with from/to stations, overlap check instead of containsKey. Question 2: String is easy but not type-safe (typos, parsing), no seat class; a record gives equals/hashCode/toString and validation. Question 4: Map<Seat, String> and Optional<String> are generic; filter/sorted use lambdas; polymorphism would appear if seat types had different prices.
:::

---

# Wrap-up

::: columns
**This course**

- Object-oriented modelling of a real domain
- The Java class library: collections, generics, streams
- Robust code: exceptions, the Object contract, records
- Tests as a safety net — from session 1
|||
**Preparing for the exam**

- Redo the exercises without looking at your solution
- The exam-style task of each worksheet
- Explain concepts to each other — out loud
- Keep coding: small programs, regularly
:::

::: callout
Thank you — and good luck in the exam!
:::

::: notes
Ask for final feedback on the course (pace, exercises, worksheets) and note it in the private STATUS file.
:::

---

# References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Eckstein, T. (2026). *Programmierung II mit Java* [Unpublished course material]. DHBW Mannheim.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Martin, R. C. (2003). *Agile software development: Principles, patterns, and practices*. Prentice Hall.
