---
course: Advanced Programming in Java
session: 7
title: Exceptions and Static Elements
subtitle: Throwing and catching · checked and unchecked · own exceptions · static members · modelling a scenario
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

# Exceptions and Static Elements {.title}

::: notes
Time plan for today (3 h): recap 10 min · exceptions (input + demos) 35 min · exceptions exercises 30 min · break 10 min · static elements + exercises 35 min · modelling a scenario (groups of three) 35 min · wrap-up 5 min · ~10 min buffer.
The modelling task is the first rehearsal of the oral exam part: groups of three, one model, one person presents. Git › Update Project first (modules exceptions and statics).
:::

---

# Today's Agenda

1. Recap: streams and lambdas
2. When things go wrong: exceptions
3. Checked and unchecked, throwing and catching, own exception types
4. Static fields and methods, factories and utility classes
5. Modelling a scenario as a class model — exam rehearsal

::: notes
Time and format guide (not shown to students):
0:00 Recap (pairs) · 0:10 Exceptions (input + demos 1–3) · 0:45 Exercises 1–4 · 1:15 Break · 1:25 Static elements (input + demos 4–5 + exercises 5–6) · 2:00 Modelling (groups of three, then two groups present) · 2:45 Wrap-up · ~10 min buffer.
:::

---

# Recap: Read the Pipeline

```java
List<String> result = board.stream()
        .filter(d -> d.getDestination().startsWith("K"))
        .sorted(Comparator.comparing(Departure::getDelay))
        .map(d -> d.getTrain() + " +" + d.getDelay())
        .toList();
```

::: callout
Explain each line in one sentence: source, intermediate or terminal? Which functional interface does each lambda implement?
:::

::: notes
filter: Predicate<Departure>; comparing takes a Function<Departure, Integer>; map: Function<Departure, String>; toList is the terminal operation. With the board from the session 6 demo: departures to Karlsruhe Hbf and Kaiserslautern, sorted by delay.
:::

---

# Exceptions {.section}

---

# The Happy Path and Reality

::: columns
**Happy path**

- The file is there
- The network works
- The passenger inserts enough money
- The platform number is a number
|||
**Reality**

- Files are missing or broken
- Connections time out
- Users enter `"abc"`, `-5`, nothing
- Your own code has bugs
:::

::: callout
An exception is an object that describes an error. It interrupts the normal flow and travels up the call stack until somebody catches it — or the program stops.
:::

::: source
Adapted from Eckstein (2026); Bloch (2018, Chapter 10).
:::

::: notes
Ask: what should a ticket machine do if the passenger inserts too little money? Crash? Show an error? Ask for more? That is the decision exception handling is about.
:::

---

# The Exception Hierarchy

```text
Throwable
├── Error                 OutOfMemoryError, StackOverflowError …   → do not catch
└── Exception             IOException, own CapacityExceededException … → CHECKED
    └── RuntimeException  IllegalArgumentException, NullPointerException,
                          ClassCastException …                      → UNCHECKED
```

| | Checked (`Exception`) | Unchecked (`RuntimeException`) |
|---|---|---|
| Compiler | forces `catch` or `throws` | does not force anything |
| Typical for | expected problems the caller can handle | programming errors |
| Examples | file missing, payment too low | `null` passed, index out of range |

::: source
Gosling et al. (2025, Chapter 11); Bloch (2018, Item 70); adapted from Eckstein (2026).
:::

::: notes
Errors (OutOfMemoryError, StackOverflowError) mean the JVM is in trouble — do not catch them. The checked/unchecked decision is a design decision: "can the caller reasonably recover?" → checked; "the caller made a mistake" → unchecked.
:::

---

# Throwing and Catching

::: columns
**Throwing**

```java
public void board(int count)
        throws CapacityExceededException {
    if (count <= 0) {
        throw new IllegalArgumentException(
            "count must be positive");
    }
    if (count > free) {
        throw new CapacityExceededException(
            "Only " + free + " seats free",
            count - free);
    }
    passengers += count;
}
```
|||
**Catching**

```java
try {
    wagon.board(5);
} catch (CapacityExceededException e) {
    display.show(e.getMessage());
} finally {
    doors.close();     // always runs
}
```

- `throws` in the signature: "this can happen"
- `throw` creates and raises the exception
- `catch` handles it; `finally` runs in every case
:::

::: source
Gosling et al. (2025, Sections 14.18 and 14.20); course project, module `exceptions` (demo 1).
:::

::: notes
Demo 1: the log shows the order of execution — the line after the failing call is never reached, finally always runs. Validate before changing state: the failed boarding changes nothing.
:::

---

# Own Exceptions and Good Practice

::: columns
**An own exception type**

```java
public class CapacityExceededException
        extends Exception {
    private final int rejected;

    public CapacityExceededException(
            String message, int rejected) {
        super(message);
        this.rejected = rejected;
    }
    public int getRejected() { return rejected; }
}
```
|||
**Good practice**

- Use a meaningful message — with the values
- Catch specific types, not `Exception`
- Never swallow: an empty `catch` or only `printStackTrace()` hides the problem
- Wrap low-level exceptions and keep the **cause**: `new IllegalArgumentException(msg, e)`
- Close resources with **try-with-resources**
:::

::: source
Bloch (2018, Items 72–77); course project, module `exceptions` (demos 1 and 3); adapted from Eckstein (2026).
:::

::: notes
Demo 3: try (BufferedReader reader = …) closes the reader automatically; multi-catch with |; the cause is kept so the stack trace shows the original NumberFormatException. Anti-pattern from the previous course: catch (Exception e) { e.printStackTrace(); } — the program continues as if nothing happened.
:::

---

# Exercise: The Ticket Machine {.exercise}

In module `exceptions`, make `ExceptionsExerciseTest` green:

- **Exercise 1** `InsufficientPaymentException` — a checked exception with the missing amount and the message "Please insert 250 more cents"
- **Exercise 2** `TicketMachine.pay` — return the change; throw the checked exception if the money is not enough, and an `IllegalArgumentException` for invalid input
- **Exercise 3** `TicketMachine.display` — call `pay` and **catch** the exception
- **Exercise 4** `PlatformParser.parse` — wrap the `NumberFormatException` and keep it as the cause

::: callout
Why is "too little money" checked, but "negative price" unchecked?
:::

::: notes
Answer: too little money is an expected situation the caller (the display) can handle — it asks for more money. A negative price is a bug in the calling code; no sensible recovery exists, so unchecked. Exercise 1: call super(message) in the constructor.
:::

---

# Static Elements {.section}

---

# Static: Belongs to the Class, Not to an Object

```java
public class Train {
    public static final int MAX_WAGONS = 16;   // constant
    private static int created;                // one counter for all trains
    private final String number;               // one value per train

    private Train(String number) { this.number = number; created++; }

    public static Train regional(int line) {   // static factory method
        return new Train("RE " + line);
    }
    public static int getCreated() { return created; }
}

Train re4 = Train.regional(4);                 // called on the class
```

- Static members exist **once**, without any object; call them through the class name
- Static methods cannot use instance fields or `this` — there is no object
- Typical uses: constants, factory methods, utility classes (`Math`, `List.of`)

::: source
Gosling et al. (2025, Sections 8.3.1.1 and 8.4.3.2); Bloch (2018, Items 1 and 4); course project, module `statics` (demos 4–5).
:::

::: notes
Static factory methods (Bloch, Item 1) have names (regional, longDistance), can return cached objects or subclasses, and allow a private constructor. Utility classes: final, private constructor, only static methods (Units, Math). Warn about mutable static state: it is shared by everything and makes testing hard (that is why TicketIds needs reset()).
:::

---

# Exercise: Ticket IDs and Tickets {.exercise}

In module `statics`, make `StaticsExerciseTest` green:

- **Exercise 5** `TicketIds` — a static counter that produces "T-0001", "T-0002", …, and `reset()`
- **Exercise 6** `Ticket` — a private constructor and two static factory methods `single(route, price)` and `day(route)`; each ticket gets the next ID

::: notes
String.format("T-%04d", n) pads with zeros. The test checks with reflection that the constructor stays private. Discussion: what happens to the IDs if two tests run in parallel? (Shared static state — a reason to prefer objects in bigger systems.)
:::

---

# Modelling a Scenario {.section}

---

# Rehearsal for the Oral Exam: A Model in 25 Minutes {.exercise}

*A regional rail operator wants a seat reservation system. A journey (train number, date, route) has wagons with numbered seats. Passengers reserve one or more seats for a section of the route (from station to station). A seat cannot be reserved twice for overlapping sections. Reservations can be cancelled. First-class seats cost more.*

In groups of three, on paper:

1. Classes with their most important fields — which are enums?
2. Relationships with cardinality — aggregation or composition? Any association class?
3. One method that can fail: signature and exception type (checked or unchecked?)
4. One person presents the model in 3 minutes; the others ask questions

::: notes
Expected elements: Journey (number, date, Route), Route with an ordered list of Station (aggregation), Wagon (composition with Journey or Train), Seat (number, SeatClass enum FIRST/SECOND), Passenger, Reservation as association class (passenger, seat, from, to, status) with ReservationStatus enum (ACTIVE, CANCELLED). Method: reserve(passenger, seat, from, to) throws SeatAlreadyReservedException (checked — the caller can offer another seat); IllegalArgumentException if from is after to (programming error).
Give feedback on the presentation, not only the model: did they explain why, not just what? This is what the oral exam asks for.
:::

---

# Wrap-up and Outlook

::: columns
**Today**

- Exceptions: hierarchy, checked vs. unchecked
- `throw`, `throws`, `try`/`catch`/`finally`, try-with-resources
- Own exceptions, causes, no swallowing
- `static`: constants, counters, factories, utility classes
- A class model for a scenario
|||
**Next session: the Object contract and records**

- Reference vs. value: `==` or `equals`?
- `equals`, `hashCode`, `toString`
- Records: immutable data carriers in one line
:::

::: callout
Before next session: finish the exercises, try worksheet 7, and run **Git › Update Project**.
:::

---

# References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Eckstein, T. (2026). *Programmierung II mit Java* [Unpublished course material]. DHBW Mannheim.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Oracle. (n.d.). *Exceptions*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/essential/exceptions/index.html
