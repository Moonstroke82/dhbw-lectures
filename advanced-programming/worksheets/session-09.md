---
course: Advanced Programming in Java
session: 9
title: Polymorphism and Exam Preparation
subtitle: Practice tasks for dynamic binding and a review across the whole course
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

This worksheet lets you practise polymorphism and review the whole course. All tasks can be done on paper; check your answers afterwards in IntelliJ. The programming exercises of the session (the fleet and the mock exam `ReservationSystem`) are in the course project and are not repeated here. These are practice tasks — the real exam tasks are different. The terms follow the session slides, which are based on Bloch (2018), Martin (2003) and the Java Language Specification (Gosling et al., 2025).

## Which method runs?

```java
class Announcement {
    String text() { return "Attention"; }
    String full() { return text() + "!"; }
}
class Delay extends Announcement {
    @Override String text() { return "Delay"; }
}
class Platform extends Delay {
    @Override String full() { return "[" + super.full() + "]"; }
}
static String show(Announcement a) { return "A:" + a.text(); }
static String show(Delay d)        { return "D:" + d.text(); }

Announcement a = new Delay();
Delay d = new Platform();
Announcement p = new Platform();
```

What do these return? (a) `a.full()` (b) `d.full()` (c) `p.text()` (d) `show(a)` (e) `show(d)` (f) `show((Delay) a)`

::: answer lines=6
:::

::: solution
(a) `Delay!` (b) `[Delay!]` (c) `Delay` (d) `A:Delay` (e) `D:Delay` (f) `D:Delay`.
Overridden methods (`text`, `full`) are chosen at **runtime** by the object (dynamic binding): `full()` in `Announcement` calls the `text()` of the actual object. Overloaded methods (`show`) are chosen at **compile time** by the variable type: `a` has the type `Announcement`, so `show(Announcement)` is called in (d) — even though the object is a `Delay`. The cast in (f) changes the compile-time type.
:::

## Replace the type checks

Refactor this method so that it works with polymorphism. Which classes get which method? What happens when a new type `NightTrain` (sleeper surcharge 30 euros) is added — before and after?

```java
int surchargeCents(Train t) {
    if (t instanceof HighSpeedTrain) return 500;
    if (t instanceof RegionalTrain) return 0;
    if (t instanceof Intercity) return 200;
    return 0;
}
```

::: answer lines=8
:::

::: solution
Add an abstract (or overridable) method `int surchargeCents()` to `Train`; each subclass returns its value (`HighSpeedTrain` 500, `RegionalTrain` 0, `Intercity` 200). The calling code becomes `t.surchargeCents()`.
Before: adding `NightTrain` means changing `surchargeCents(Train)` and every other method with a similar `instanceof` chain — easy to forget one, and the method silently returns 0. After: a new class `NightTrain` with `surchargeCents()` returning 3000; no existing code changes (open for extension, closed for modification). If the method is abstract, the compiler even forces every new type to define its surcharge.
:::

## Find the concepts

Name **six** concepts from the course that appear in this code, with the line or element where you see each.

```java
public record Delay(String train, int minutes) implements Comparable<Delay> {
    public Delay {
        if (minutes < 0) throw new IllegalArgumentException("minutes < 0");
    }
    @Override
    public int compareTo(Delay other) {
        return Integer.compare(minutes, other.minutes);
    }
}

Map<String, List<Delay>> byTrain = delays.stream()
        .filter(d -> d.minutes() > 5)
        .collect(Collectors.groupingBy(Delay::train));
```

::: answer lines=7
:::

::: solution
For example: **record** (`Delay`, generated equals/hashCode/toString, immutability); **compact constructor** with validation; **unchecked exception** (`IllegalArgumentException` for invalid input); **interface implementation** (`implements Comparable<Delay>`); **generics** (`Comparable<Delay>`, `Map<String, List<Delay>>`); **overriding** (`@Override compareTo`); **collections** (`Map`, `List`); **streams** (`stream`, `filter`, `collect`); **lambda** (`d -> d.minutes() > 5`, a `Predicate`); **method reference** (`Delay::train`, a `Function`); **static method** (`Integer.compare`, `Collectors.groupingBy`). Any six with a correct location.
:::

## True or false?

Decide and give a one-sentence reason.

1. An interface can have a constructor.
2. `List<Integer>` is a subtype of `List<Number>`.
3. A `finally` block runs even if the `try` block returns.
4. Two objects that are equal according to `equals` may have different hash codes.
5. A static method can call an instance method of the same class without an object.
6. `switch` expressions with the arrow syntax have no fall-through.
7. A record's fields can be changed with setters.
8. `&&` evaluates the right side only if the left side is `true`.

::: answer lines=8
:::

::: solution
1. False — interfaces have no constructors (no state to initialise).
2. False — otherwise you could add a `Double` to a list of Integers; use `List<? extends Number>`.
3. True — `finally` runs in every case (except when the JVM stops).
4. False — the contract requires equal hash codes for equal objects.
5. False — without an object there is no `this`; it needs a reference to an object.
6. True — each `case ->` is separate; no `break` needed.
7. False — record fields are final; "changes" create a new record.
8. True — short-circuit evaluation.
:::

## Model a scenario

*Long-distance trains offer bike spaces. Each train has a number of bike spaces; a passenger can book one bike space for a journey. Bike spaces are only available in some wagons. A booking can be cancelled up to one hour before departure; later cancellations are refused.*

Sketch the classes (fields), their relationships with cardinalities, one enum, and the signature of the method `cancel` including its exception. Justify two decisions.

::: answer lines=10
:::

::: solution
One possible model: `Train` (number, `List<Wagon>`; composition) — `Wagon` (number, `int bikeSpaces`; only some wagons have > 0) — `Journey` (train, date, departure time) — `Passenger` (customer number; entity) — `BikeBooking` as association class between `Passenger` and `Journey` (booking number, wagon, `BookingStatus`); enum `BookingStatus { ACTIVE, CANCELLED }`.
`void cancel(String bookingNumber, LocalDateTime now) throws CancellationTooLateException` — checked, because a late cancellation is an expected business situation the caller can explain to the passenger; an unknown booking number could be an `IllegalArgumentException`.
Justifications, e.g.: `BikeBooking` is an association class because the booking has its own data (status, wagon); `Passenger` and `BikeBooking` are entities and compare by their numbers; the time is passed in as a parameter so that the rule can be tested.
:::

## Exam-style task

Coding part, on paper or at the computer (15 minutes): extend the `ReservationSystem` of the mock exam with a method that returns, for each wagon, the number of free seats, sorted by wagon number — e.g. `{1=2, 2=1, 3=1}`. Use a stream. Then explain your choice of collection for the result.

::: answer lines=8
:::

::: solution
```java
public Map<Integer, Long> freeSeatsPerWagon() {
    return seats.stream()
            .filter(s -> !reservations.containsKey(s))
            .collect(Collectors.groupingBy(Seat::wagon, TreeMap::new, Collectors.counting()));
}
```
A `TreeMap` sorts the keys (wagon numbers); `groupingBy` with a map factory and `counting()` counts per wagon. A `HashMap` would give the right counts but no guaranteed order. Note that wagons without free seats do not appear — if they should (with 0), start from all wagon numbers.
Marking hint: correct filter on free seats, grouping by wagon, counting, sorted result with a justified collection; a loop solution with `TreeMap` and `merge`/`getOrDefault` is also fine if a stream was not required.
:::

## References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Martin, R. C. (2003). *Agile software development: Principles, patterns, and practices*. Prentice Hall.
