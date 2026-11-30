---
course: Advanced Programming in Java
session: 5
title: Overloading and Overriding, Associations, Enums
subtitle: Practice tasks for method selection, relationships between classes and enums
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

This worksheet lets you practise the concepts of session 5 on your own. All tasks can be done on paper; check your answers afterwards in IntelliJ. The programming exercises of the session (`FareCalculator`, `CancellationAnnouncement`, `Depot`, `TrainState`, `SeatClass`) are in the course project and are not repeated here. The terms follow the session slides, which are based on the Java Language Specification (Gosling et al., 2025), Larman (2004) and Bloch (2018).

## Which method runs?

```java
class Printer {
    String print(int x)    { return "int"; }
    String print(long x)   { return "long"; }
    String print(double x) { return "double"; }
    String print(Object o) { return "Object"; }
}
Printer p = new Printer();
byte b = 1;
```

What do these calls return? Give the rule that decides.
(a) `p.print(5)` (b) `p.print(5L)` (c) `p.print(b)` (d) `p.print(5.0f)` (e) `p.print("5")` (f) `p.print('A')`

::: answer lines=5
:::

::: solution
(a) `int` (b) `long` (c) `int` (d) `double` (e) `Object` (f) `int`.
Rule: overloading is decided by the compiler from the argument types. An exact match wins; otherwise the closest **widening** conversion (session 1) is chosen: `byte → int`, `char → int`, `float → double`. A `String` matches no primitive parameter, but is an `Object`.
:::

## Overload or override?

```java
class Vehicle {
    String sound() { return "..."; }
    String info()  { return "Vehicle " + sound(); }
}
class Train extends Vehicle {
    @Override String sound() { return "tuut"; }
    String info(String extra) { return "Train " + extra; }
}
Vehicle v = new Train();
```

1. Which method in `Train` overrides, which overloads?
2. What do `v.info()`, `v.sound()` and `((Train) v).info("x")` return? Why does `v.info("x")` not compile?

::: answer lines=6
:::

::: solution
1. `sound()` **overrides** `Vehicle.sound()` (same signature); `info(String)` **overloads** `info()` (same name, different parameters).
2. `v.info()` → `"Vehicle tuut"`: `info()` is inherited, but the `sound()` it calls is chosen by the object — the `Train` version. `v.sound()` → `"tuut"`. `((Train) v).info("x")` → `"Train x"`. `v.info("x")` does not compile because the compiler only looks at the variable type `Vehicle`, which has no `info(String)`.
:::

## Classify the relationships

For each pair: inheritance or association? If association: cardinality, and aggregation or composition (or neither)? Give a one-line reason.

1. `Timetable` – `Journey`
2. `Ticket` – `TicketPrice` (a price object created for each ticket)
3. `Passenger` – `Journey`
4. `RegionalTrain` – `Train`
5. `Station` – `Platform`

::: answer lines=6
:::

::: solution
1. Association 1:n, **aggregation**: a timetable contains journeys; a journey can exist (e.g. as a special train) without a particular timetable.
2. Association 1:1, **composition**: the price object is created for the ticket and has no meaning without it.
3. Association **n:m**: a passenger takes many journeys, a journey has many passengers — usually with an association class (`Booking`, `Ticket`) that holds the seat.
4. **Inheritance**: a regional train is a train.
5. Association 1:n, **composition**: a platform belongs to exactly one station and does not exist without it.
(Other well-argued answers are fine — aggregation vs. composition is a modelling decision.)
:::

## Find the bug

The test below fails. Find the cause in `Line` and fix it.

```java
public class Line {                       // e.g. "S 1"
    private final List<Stop> stops = new ArrayList<>();
    public void add(Stop stop) { stops.add(stop); }
    public List<Stop> getStops() { return stops; }
}
public class Stop {
    private Line line;
    public Line getLine() { return line; }
    public void setLine(Line line) { this.line = line; }
}

// test
Line s1 = new Line();
Stop weinheim = new Stop();
s1.add(weinheim);
assertSame(s1, weinheim.getLine());       // fails: was null
```

::: answer lines=6
:::

::: solution
The association is bidirectional, but `add` only updates one side: the stop is in the list, but its `line` field stays `null`. Fix: update both sides in one place, e.g.
```java
public void add(Stop stop) {
    stops.add(stop);
    stop.setLine(this);
}
```
Better still: make `setLine` package-private so that only `Line` can change the link, and return an unmodifiable list from `getStops()` — otherwise callers can add stops to the list without setting the line.
:::

## Write an enum

Write an enum `Platform` with the constants `PLATFORM_1` to `PLATFORM_3`. Each has a length in metres (210, 400, 400) and a flag whether it is barrier-free (true, true, false). Add a method `fits(int trainLengthMetres)`. What does `Platform.valueOf("PLATFORM_4")` do?

::: answer lines=10
:::

::: solution
```java
public enum Platform {
    PLATFORM_1(210, true), PLATFORM_2(400, true), PLATFORM_3(400, false);

    private final int lengthMetres;
    private final boolean barrierFree;

    Platform(int lengthMetres, boolean barrierFree) {
        this.lengthMetres = lengthMetres;
        this.barrierFree = barrierFree;
    }

    public boolean isBarrierFree() { return barrierFree; }

    public boolean fits(int trainLengthMetres) {
        return trainLengthMetres <= lengthMetres;
    }
}
```
`valueOf("PLATFORM_4")` throws an `IllegalArgumentException`: there is no such constant.
:::

## Optional challenge: coupling {.optional}

Look at this line in a class `PassengerInformation`:
`String p = journey.getTrain().getConsist().getWagons().get(0).getPlatformSection();`
What does it tell you about the coupling of `PassengerInformation`? How could you reduce it?

::: answer lines=5
:::

::: solution
`PassengerInformation` knows the internal structure of four other classes (journey → train → consist → wagons → section). Any change in that chain breaks it: strong coupling. Better: ask the object that has the knowledge, e.g. `journey.frontSection()` — `Journey` delegates internally. This "tell, don't ask" / "talk only to your direct neighbours" style (Law of Demeter) reduces coupling.
:::

## Exam-style task

In the oral exam: *"Explain the difference between overloading and overriding to your group, with one example each from the railway case. Which of the two is decided by the compiler?"*

Write down what you would say (5–6 sentences).

::: answer lines=7
:::

::: solution
Overloading means several methods with the same name but different parameter lists, usually in the same class — e.g. `price(int km)`, `price(int km, boolean firstClass)` and `price(int km, int passengers)` in a fare calculator. The compiler chooses the method from the types of the arguments, so overloading is decided at compile time (static polymorphism). Overriding means a subclass replaces an inherited method with the same signature — e.g. `DelayAnnouncement` overrides `text()` of `Announcement`. Which version runs is decided at runtime by the actual object, even if the variable has the superclass type (dynamic polymorphism). `@Override` lets the compiler check that a method really overrides.
Marking hint: both definitions, one fitting example each, and the assignment compile time ↔ overloading, runtime ↔ overriding.
:::

## References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Larman, C. (2004). *Applying UML and patterns: An introduction to object-oriented analysis and design and iterative development* (3rd ed.). Prentice Hall.
