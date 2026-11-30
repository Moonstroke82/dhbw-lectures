---
course: Advanced Programming in Java
session: 8
title: Reference Semantics, the Object Contract and Records
subtitle: Practice tasks for references, equals and hashCode, value objects and records
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

This worksheet lets you practise the concepts of session 8 on your own. All tasks can be done on paper; check your answers afterwards in IntelliJ. The programming exercises of the session (`SeatId`, `Booking`, `Connection`, `Itinerary`) are in the course project and are not repeated here. The terms follow the session slides, which are based on Bloch (2018), Evans (2004) and the Java Language Specification (Gosling et al., 2025).

## Boxes and arrows

Draw the variables and objects (boxes for objects, arrows for references) after the last line. Then give the printed values.

```java
class Wagon { int seats; Wagon(int s) { seats = s; } }
static void add(Wagon w) { w.seats += 10; }
static void swap(Wagon a, Wagon b) { Wagon t = a; a = b; b = t; }

Wagon a = new Wagon(60), b = a, c = new Wagon(60);
b.seats = 80;
add(c);
swap(a, c);
System.out.println(a.seats + " " + b.seats + " " + c.seats + " " + (a == b) + " " + (a == c));
```

::: answer lines=6
:::

::: solution
Output: `80 80 70 true false`.
Two objects exist: object 1 (referenced by `a` and `b`) and object 2 (referenced by `c`). `b.seats = 80` changes object 1, so `a.seats` is 80 too. `add(c)` receives a copy of the reference and changes object 2 to 70. `swap` only swaps its local copies of the references — the caller's `a` and `c` are unchanged: Java passes references by value.
:::

## `==` or `equals`?

What is printed? Explain the surprising line.

```java
Integer i1 = 127, i2 = 127, i3 = 1000, i4 = 1000;
System.out.println((i1 == i2) + " " + (i3 == i4) + " " + i3.equals(i4));
```

::: answer lines=4
:::

::: solution
`true false true`. `Integer` values are objects; `==` compares references. Java caches the `Integer` objects from −128 to 127, so `i1` and `i2` refer to the same cached object — but 1000 is outside the cache, so `i3` and `i4` are two different objects. `equals` compares the values. Lesson: always use `equals` for objects, even for wrapper types.
:::

## Find the bug

The class below has `equals` and `hashCode`, but the last two results are `false`. Why? Fix it.

```java
class Platform {
    final int number;
    Platform(int number) { this.number = number; }

    public boolean equals(Platform other) {
        return other != null && number == other.number;
    }
    public int hashCode() { return number; }
}

new Platform(3).equals(new Platform(3));                       // true
Object p = new Platform(3);
p.equals(new Platform(3));                                     // false
new HashSet<>(List.of(new Platform(3))).contains(new Platform(3));  // false
```

::: answer lines=7
:::

::: solution
`equals(Platform other)` **overloads** `equals(Object)` instead of overriding it (different parameter type). Through a variable of type `Object`, and inside `HashSet`, `equals(Object)` from `Object` is called — which compares identity. Fix: the correct signature plus `@Override`, which lets the compiler detect the mistake:
```java
@Override
public boolean equals(Object o) {
    if (this == o) return true;
    if (!(o instanceof Platform other)) return false;
    return number == other.number;
}
```
:::

## Value object or entity?

Decide for each class, and say which field(s) `equals` and `hashCode` should use.

1. `Money(int cents, String currency)`
2. `Passenger` with customer number, name, address
3. `TimeOfDay(int hour, int minute)`
4. `Train` set with vehicle number, current position and current speed

::: answer lines=5
:::

::: solution
1. Value object — all fields: `cents` and `currency`. A good candidate for a record.
2. Entity — the customer number only; name and address can change.
3. Value object — `hour` and `minute`; a record.
4. Entity — the vehicle number only; position and speed change all the time and must not be in `hashCode`.
:::

## Write a record

Write a record `Delay(String train, int minutes, String reason)` with these rules: the train must not be blank, the minutes must not be negative, and a missing reason (`null`) is stored as `"unknown"`. Add a method `isSevere()` (more than 30 minutes).

::: answer lines=10
:::

::: solution
```java
public record Delay(String train, int minutes, String reason) {
    public Delay {
        if (train == null || train.isBlank()) {
            throw new IllegalArgumentException("train must not be blank");
        }
        if (minutes < 0) {
            throw new IllegalArgumentException("minutes must not be negative");
        }
        if (reason == null) {
            reason = "unknown";        // allowed: reassign the parameter before the fields are set
        }
    }

    public boolean isSevere() {
        return minutes > 30;
    }
}
```
:::

## Optional challenge: a leaky record {.optional}

What is printed, and why is it a problem? How do you fix the record?

```java
record Leg(String from, List<String> stops) { }

List<String> s = new ArrayList<>(List.of("A"));
Leg leg = new Leg("X", s);
s.add("B");
System.out.println(leg.stops());
```

::: answer lines=5
:::

::: solution
`[A, B]` — the record stores the reference to the caller's list; changing that list changes the "immutable" record (records are only shallowly immutable). Fix: a defensive copy in the compact constructor:
```java
record Leg(String from, List<String> stops) {
    Leg { stops = List.copyOf(stops); }
}
```
:::

## Exam-style task

In the oral exam: *"A colleague overrode `equals` in the class `Ticket` but not `hashCode`. Explain what can go wrong, with an example from a `HashSet`, and state the rule that was broken."*

::: answer lines=7
:::

::: solution
The rule (contract of `hashCode`): objects that are equal according to `equals` must have the same hash code. Without overriding, `hashCode` comes from `Object` and is based on the identity, so two equal tickets usually get different hash codes. A `HashSet` first uses the hash code to find the bucket and only then calls `equals`. Example: `set.add(new Ticket("T-1"))`, then `set.contains(new Ticket("T-1"))` returns `false` — the second object's hash code points to another bucket, so `equals` is never called; duplicates can also be added. Fix: override `hashCode` using the same fields as `equals` (e.g. `Objects.hash(id)`).
Marking hint: the rule, the mechanism (hash code chooses the bucket before equals is called), a concrete consequence (contains false / duplicates), and the fix.
:::

## References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Evans, E. (2004). *Domain-driven design: Tackling complexity in the heart of software*. Addison-Wesley.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
