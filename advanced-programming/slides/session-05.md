---
course: Advanced Programming in Java
session: 5
title: Overloading and Overriding, Associations, Enums
subtitle: Static and dynamic polymorphism · relationships between classes · coupling and cohesion · enums
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

# Overloading and Overriding, Associations, Enums {.title}

::: notes
Time plan for today (3 h): recap 10 min · overloading and overriding + exercises 1–2 35 min · associations 30 min · break 10 min · depot exercise 25 min · enums + exercises 4–5 45 min · wrap-up 5 min · ~10 min buffer.
Git › Update Project first (modules associations and enums).
:::

---

# Today's Agenda

1. Recap: collections
2. Overloading and overriding
3. Associations: "has a" — cardinality, aggregation, composition, navigability
4. Coupling and cohesion
5. Enums: a fixed set of values
6. Exercises: fares, announcements, a depot, train states and seat classes

::: notes
Time and format guide (not shown to students):
0:00 Recap (pairs) · 0:10 Overloading and overriding (input + demos 1–2 + exercises 1–2) · 0:45 Associations (input + demos 3–4) · 1:15 Break · 1:25 Coupling and cohesion (short input) · 1:35 Depot exercise · 2:00 Enums (input + demos 5–7 + exercises 4–5) · 2:45 Wrap-up · ~10 min buffer.
:::

---

# Recap: Which Collection — and What Is Printed?

```java
Map<String, Integer> seats = new TreeMap<>();
seats.put("W3", 64);
seats.put("W1", 80);
seats.put("W3", 60);
System.out.println(seats);

Set<String> lines = new LinkedHashSet<>(List.of("S 2", "S 1", "S 2"));
System.out.println(lines);
```

::: notes
Answers: {W1=80, W3=60} — TreeMap sorts by key, the second put replaces the value. [S 2, S 1] — no duplicates, insertion order.
:::

---

# Overloading and Overriding {.section}

---

# Overloading: Same Name, Different Parameters

```java
public class PlatformDisplay {
    public String show(String trainNumber) { … }
    public String show(String trainNumber, int delayMinutes) { … }
    public String show(Journey journey) { … }
}

display.show("S 1");          // first method
display.show("S 1", 4);       // second method
```

- Methods in the **same class** (or inherited) with the same name but a different **parameter list** — number, types or order
- The **compiler** chooses the method from the argument types: *static* polymorphism
- The return type alone does not distinguish overloads

::: source
Gosling et al. (2025, Section 8.4.9); adapted from Eckstein (2026).
:::

::: notes
Demo 1. Constructors are overloaded all the time (Train(String) and Train(String, int) in session 2). Ask: would int price(int km) and double price(int km) compile together? No — same parameter list.
:::

---

# Overriding: Same Signature, New Behaviour

```java
public class Announcement {
    public String text() { return "Attention please: " + trainNumber; }
}

public class DelayAnnouncement extends Announcement {
    @Override
    public String text() {
        return super.text() + " is delayed by about " + minutes + " minutes.";
    }
}

Announcement a = new DelayAnnouncement("ICE 75", 10);
a.text();                     // DelayAnnouncement.text() runs
```

- A **subclass** replaces an inherited method with the **same signature**
- The **object** decides at runtime which version runs: *dynamic* polymorphism
- `@Override` lets the compiler check that you really override; `super.text()` reuses the old version

::: source
Gosling et al. (2025, Section 8.4.8.1); adapted from Eckstein (2026).
:::

::: notes
Demo 2. The variable type is Announcement, but the DelayAnnouncement version runs — this is the key point and comes back in session 9 (polymorphism). Without @Override, a typo (txt()) would silently create a new method.
:::

---

# Overloading vs. Overriding

| | Overloading | Overriding |
|---|---|---|
| Where | same class (or subclass) | subclass |
| Signature | same name, **different** parameters | same name, **same** parameters |
| Decided by | the compiler (static) | the object at runtime (dynamic) |
| Typical use | convenient variants of a method | specialised behaviour in a subclass |
| Marker | — | `@Override` |

::: callout
Exam favourite: explain the difference with an example from the course.
:::

::: source
Adapted from Eckstein (2026).
:::

---

# Exercise: Fares and Announcements {.exercise}

In module `associations`, make exercises 1 and 2 in `AssociationsExerciseTest` green:

1. `FareCalculator` — three **overloads** of `price`: per km; with a first-class flag (+50 %); for a group (10 % off from 5 passengers). Reuse `price(int)`.
2. `CancellationAnnouncement` — **override** `text()` and reuse the superclass text with `super.text()`

::: notes
Exercise 1: price(100, true) and price(100, 5) — the compiler picks by type (boolean vs. int). Exercise 2: forgetting super.text() leads to duplicated text logic.
:::

---

# Associations {.section}

---

# Relationships Between Classes

::: columns
**is a — inheritance**

```java
class RegionalTrain extends Train
```

- Fixed at compile time
- Session 2
|||
**has a — association**

```java
class Train {
    private Locomotive locomotive;
    private List<Wagon> wagons;
}
```

- A field refers to another object (or a collection of objects)
:::

::: callout
Cardinality: how many objects take part — 1:1 (train – locomotive), 1:n (route – stations), n:m (passengers – journeys).
:::

::: source
Adapted from Eckstein (2026); Larman (2004).
:::

::: notes
In code, "has many" means a collection field (session 4). There are also "uses" relationships (a method parameter or local variable) — weaker dependencies.
:::

---

# Aggregation and Composition

::: columns
**Aggregation — "part of", parts live on**

- A route consists of stations
- A station exists on its own and belongs to many routes
- Parts are created **outside** and passed in

```java
route.addStation(heidelberg);
```
|||
**Composition — parts depend on the whole**

- A train object has its own locomotive object
- The part is created **by** the whole and not shared
- Without the whole, the part makes no sense

```java
this.locomotive = new Locomotive(powerKw);
```
:::

::: source
Larman (2004); course project, module `associations` (demo 3); adapted from Eckstein (2026).
:::

::: notes
The difference is in the meaning (lifecycle), Java has no keyword for it. Clues in code: composition parts are created in the constructor of the whole and never handed out for reuse. Whether a real locomotive "belongs" to one train is a modelling decision — in our model the train owns its locomotive object.
:::

---

# n:m Relationships and Navigability

::: columns
**n:m with an association class**

- A passenger books many journeys; a journey has many passengers
- The booking itself has data: the seat
- → a class `Booking` with references to both sides

```java
new Booking("Aylin", s1, "12");
```
|||
**Navigability**

- **Unidirectional:** `Journey` knows its `Route`, not the other way round
- **Bidirectional:** `Depot` knows its locomotives **and** each `Locomotive` knows its depot
- Bidirectional is convenient, but both sides must always be kept consistent
:::

::: source
Larman (2004); course project, module `associations` (demo 4).
:::

::: notes
Demo 4 uses a stream to filter bookings — streams are next session, just read it as "count the bookings of Aylin". Bidirectional associations are a classic source of bugs: one side updated, the other forgotten. The depot exercise practises exactly this.
:::

---

# Coupling and Cohesion

::: columns
**Coupling — between classes**

- How strongly classes depend on each other
- Many references, knowledge of internals → strong coupling → changes ripple through
- Goal: **loose coupling** — depend on interfaces, few and clear relationships
|||
**Cohesion — within a class or package**

- How closely the parts belong to one purpose
- A class `Train` that also prints tickets and sends e-mails → low cohesion
- Goal: **high cohesion** — one clear responsibility
:::

::: callout
"Loosely coupled, highly cohesive": the course project itself is built this way — one module per topic, no dependencies between modules.
:::

::: source
Larman (2004); adapted from Eckstein (2026).
:::

::: notes
Ask: how do you recognise strong coupling in code? Long import lists, chains like train.getRoute().getStations().get(0).getPlatform(), changes in one class that force changes in many others.
:::

---

# Exercise: A Depot with Locomotives {.exercise}

Implement `Depot` and `Locomotive` in module `associations` until exercise 3 is green:

- A depot has **many** locomotives; a locomotive knows **its** depot — bidirectional 1:n
- `station(loco)` moves a locomotive here: remove it from the old depot, add it here, set its depot
- `release(loco)` removes it; afterwards it has no depot
- `locomotives()` is read-only

::: callout
`Locomotive.setDepot` is package-private: only `Depot` should change the link — why?
:::

::: notes
Answer: if everybody could call setDepot, the locomotive could claim a depot whose list does not contain it. Keeping the update in one place (Depot.station/release) keeps both sides consistent. Good oral-exam material: explain the invariant "loco.getDepot() == d ⇔ d.locomotives() contains loco".
:::

---

# Enums {.section}

---

# Enums: A Fixed Set of Values

```java
public enum TrainCategory {
    ICE("Intercity-Express", 300), IC("Intercity", 200), RE("Regional-Express", 160);

    private final String label;
    private final int maxSpeedKmh;

    TrainCategory(String label, int maxSpeedKmh) {   // constructor is always private
        this.label = label;
        this.maxSpeedKmh = maxSpeedKmh;
    }

    public String getLabel() { return label; }
}
```

- An enum is a class with a **fixed set of instances** — one object per constant
- Type-safe: a method that takes a `TrainCategory` can never get `"ICEE"`
- Constants can have fields, constructors and methods

::: source
Gosling et al. (2025, Section 8.9); Bloch (2018, Item 34); adapted from Eckstein (2026).
:::

::: notes
Compare with the String-based TrainStatus of session 2: typos, unknown values and "unknown" fallbacks disappear. Every enum extends java.lang.Enum implicitly, so it cannot extend another class (but can implement interfaces).
:::

---

# Working with Enums

| Operation | Code | Result |
|---|---|---|
| Name | `TrainCategory.RE.name()` | `"RE"` |
| Position | `TrainCategory.RE.ordinal()` | `2` |
| All constants | `TrainCategory.values()` | array in declaration order |
| From text | `TrainCategory.valueOf("ICE")` | `ICE` — or `IllegalArgumentException` |
| Compare | `c == TrainCategory.RE` | `==` is safe: one object per constant |

```java
String hint = switch (category) {       // no default needed: the compiler knows all constants
    case ICE, IC -> "Seat reservation recommended";
    case RE, RB, S -> "No reservation possible";
};
```

::: source
Gosling et al. (2025, Section 8.9.3); course project, module `enums` (demos 5–7).
:::

::: notes
Do not store ordinal() in databases or use it for logic — inserting a constant changes all positions (Bloch, Item 35). EnumMap/EnumSet (demo 7) are efficient collections for enum keys.
:::

---

# Exercise: Train States and Seat Classes {.exercise}

In module `enums`, make `EnumsExerciseTest` green:

- **Exercise 4** `TrainState` — `next()` with a `switch` expression over `this`; `isMoving()`
- **Exercise 5** `SeatClass` — add the fields `code` and `factorPercent` with a constructor and give each constant its values; `price(base)`; a static `fromCode(code)` that searches `values()`

::: callout
Compare `TrainState` with the `TrainStatus` of session 2, which used Strings. What does the enum improve?
:::

::: notes
Expected discussion: no typos, no unknown states, the switch is checked for completeness, autocompletion in the IDE. fromCode: loop over values() and compare codes; return SECOND as fallback (the test demands it).
:::

---

# Wrap-up and Outlook

::: columns
**Today**

- Overloading (compiler) vs. overriding (object at runtime)
- Associations: cardinality, aggregation, composition, navigability
- Loose coupling, high cohesion
- Enums with fields, methods and `switch`
|||
**Next session: generics and functional programming**

- Generic classes and methods: `Timetable<T>`
- Lambdas and functional interfaces
- Streams: filter, map, sort, collect
:::

::: callout
Before next session: finish the exercises, try worksheet 5, and run **Git › Update Project**.
:::

---

# References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Eckstein, T. (2026). *Programmierung II mit Java* [Unpublished course material]. DHBW Mannheim.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Larman, C. (2004). *Applying UML and patterns: An introduction to object-oriented analysis and design and iterative development* (3rd ed.). Prentice Hall.
