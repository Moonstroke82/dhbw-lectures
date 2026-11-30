---
course: Advanced Programming in Java
session: 3
title: Visibility, Interfaces and Abstract Classes
subtitle: Practice tasks for access modifiers, encapsulation, interfaces and abstract classes
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

This worksheet lets you practise the concepts of session 3 on your own. All tasks can be done on paper; check your answers afterwards in IntelliJ. The programming exercises of the session (`Passenger`, `SeatReservation`, the wagon model) are in the course project and are not repeated here. The terms follow the session slides, which are based on the Java Language Specification (Gosling et al., 2025), Bloch (2018) and the Java Tutorials (Oracle, n.d.).

## Who can see what?

```java
package de.dhbw.network;

public class Track {
    public int number;
    protected double lengthKm;
    String section;
    private boolean blocked;
}
```

Which of the four fields can be accessed directly (`track.number`, …) from

1. a class `TrackTest` in the package `de.dhbw.network`,
2. a class `Dispatcher` in the package `de.dhbw.operations`,
3. a class `HighSpeedTrack extends Track` in the package `de.dhbw.highspeed` (inside its own methods, through inheritance)?

::: answer lines=4
:::

::: solution
1. Same package: `number`, `lengthKm`, `section` — not `blocked` (private).
2. Other package, no subclass: only `number` (public).
3. Subclass in another package: `number` and `lengthKm` (protected is visible to subclasses); not `section` (package-private) and not `blocked` (private).
:::

## Encapsulate a class

The class below lets anybody put it into an invalid state. Rewrite it so that the delay can never be negative and the train number can never change after construction. Which methods do you keep, which do you drop?

```java
public class Delay {
    public String trainNumber;
    public int minutes;
}
```

::: answer lines=10
:::

::: solution
```java
public class Delay {
    private final String trainNumber;   // final: never changes after construction
    private int minutes;

    public Delay(String trainNumber, int minutes) {
        this.trainNumber = trainNumber;
        setMinutes(minutes);
    }

    public String getTrainNumber() { return trainNumber; }

    public int getMinutes() { return minutes; }

    public void setMinutes(int minutes) {
        if (minutes >= 0) {
            this.minutes = minutes;
        }
    }
}
```
Getters for both; a setter only for `minutes` (a delay changes during the journey) and it checks the rule; no setter for `trainNumber`. Marking hint: private fields, a check in the setter, `final` (or at least no setter) for the train number.
:::

## Does this interface compile?

For each declaration: does it compile? If not, why not?

```java
interface I1 { int LIMIT = 300; void start(); }
interface I2 { private int speed; }
interface I3 { I3() {} }
interface I4 { default String info() { return "ok"; } }
interface I5 { protected void stop(); }
interface I6 { static I6 create() { return null; } }
```

::: answer lines=6
:::

::: solution
- I1 compiles: a constant (implicitly `public static final`) and an abstract method.
- I2 does **not** compile: interfaces have no instance fields; a field in an interface is always a `public static final` constant and needs a value.
- I3 does **not** compile: interfaces have no constructors.
- I4 compiles: a default method with a body.
- I5 does **not** compile: interface methods cannot be `protected`.
- I6 compiles: a static method (for example a factory).
:::

## Interface or abstract class?

Decide for each situation and give one reason.

1. Trains, buses and ferries should all be shown on the passenger information display with an ID and a departure time. They have nothing else in common.
2. All wagons have a number, a weight and the same rule for calculating the brake percentage; only the empty weight differs between wagon types.
3. Some (but not all) wagons can be heated; heating has an on/off state and a target temperature.

::: answer lines=6
:::

::: solution
1. **Interface** (e.g. `Departure` with `id()` and `departureTime()`): the classes are unrelated and already have other superclasses; only the role "can be shown on the display" is shared.
2. **Abstract class** (e.g. `AbstractWagon`): shared state (number, weight) and shared code (brake calculation), with an abstract method for the empty weight.
3. **Interface** (e.g. `Heatable`) for the role "can be heated", implemented by the wagons that have heating. If the heating logic is the same for all of them, an extra helper class (or a default method) avoids duplication — but the state (on/off, target temperature) must live in the classes, not in the interface.
:::

## Find the errors

The following code does not compile. Find **three** errors and explain each.

```java
public abstract class RollingStock {
    public abstract double weightTons() { return 0; }
}

public class Locomotive extends RollingStock {
}

public class Depot {
    RollingStock spare = new RollingStock();
}
```

::: answer lines=5
:::

::: solution
1. `weightTons()` is abstract but has a body — an abstract method has no body: `public abstract double weightTons();`
2. `Locomotive` does not implement `weightTons()` — it must implement all abstract methods or be abstract itself ("Locomotive is not abstract and does not override abstract method weightTons()").
3. `new RollingStock()` — an abstract class cannot be instantiated.
:::

## Optional challenge: tickets {.optional}

A ticket shop sells single tickets, day tickets and season tickets. All tickets have a price and a validity check `isValidOn(date)`; only single tickets can be cancelled, and season tickets and day tickets can be shown as QR code. Sketch a model with interfaces and (abstract) classes. Justify each decision in one sentence.

::: answer lines=8
:::

::: solution
One possible model: an abstract class `Ticket` (price as a private field, getter, abstract `isValidOn(LocalDate date)` because each type checks validity differently); concrete classes `SingleTicket`, `DayTicket`, `SeasonTicket`; an interface `Cancellable` (`cancel()`) implemented only by `SingleTicket`; an interface `QrCodeProvider` (`qrCode()`) implemented by `DayTicket` and `SeasonTicket`. Justification: the shared state and the common contract go into the abstract class; abilities that only some tickets have become role interfaces, so that no ticket gets a method it cannot support. Other well-justified models are fine.
:::

## Exam-style task

In the oral exam, you are shown the wagon model from the course (interface `Wagon`, abstract class `DefaultWagon`, classes `PassengerWagon` and `FreightWagon`, interface `Bookable`). The examiner asks:

1. *"Why is `DefaultWagon` abstract — what would happen if it were not?"*
2. *"Why is `book(...)` not part of the interface `Wagon`?"*
3. *"Why are the fields in `DefaultWagon` private and not protected?"*

Answer each question in two or three sentences, as you would say it.

::: answer lines=8
:::

::: solution
1. `DefaultWagon` implements the part all wagons share (the position) but cannot know the load, so it does not implement `loadDescription()`. A class that leaves an interface method unimplemented must be abstract; if it were concrete, it would have to invent a meaningless `loadDescription()`, and it would be possible to create a "wagon of no type".
2. Not every wagon can be booked — a freight wagon has no seats. If `book` were in `Wagon`, `FreightWagon` would have to implement it with a meaningless body. A separate role interface `Bookable` is implemented only by the classes that really have this ability.
3. Private fields keep the rules in one place: subclasses go through `getPosition()`/`setPosition()` and cannot put the object into an invalid state. Protected fields would let every subclass — also in other packages — change the state directly, and the base class could no longer guarantee anything.
Marking hint: per question, one point for the reason and one for the consequence; the terms *abstract method*, *role interface* (or "not every wagon can …") and *encapsulation* should appear.
:::

## References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Oracle. (n.d.). *Interfaces and inheritance*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/java/IandI/index.html
