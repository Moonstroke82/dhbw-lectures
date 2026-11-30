---
course: Advanced Programming in Java
session: 2
title: Classes, Objects and Inheritance
subtitle: Practice tasks for unit tests, constructors, inheritance and casting objects
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

This worksheet lets you practise the concepts of session 2 on your own. All tasks can be done on paper; check your answers afterwards in IntelliJ. The programming exercises of the session (`DelayClassifier`, `Wagon`, `SleeperWagon`, `TrainInspector`) are in the course project and are not repeated here. The terms follow the session slides, which are based on Beck (2003), the Java Language Specification (Gosling et al., 2025) and the Java Tutorials (Oracle, n.d.).

## Read a class aloud

```java
public class Station {
    private String name;
    private int platforms;

    public Station(String name, int platforms) {
        this.name = name;
        this.platforms = platforms;
    }

    public Station(String name) {
        this(name, 2);
    }

    public boolean isHub() {
        return platforms >= 10;
    }
}
```

1. Name the fields, the constructors and the methods.
2. Describe the class in two sentences in the form "Every station has … Every station can …".
3. Which value does `new Station("Weinheim").isHub()` return, and why?
4. Does `new Station()` compile? Explain.

::: answer lines=7
:::

::: solution
1. Fields: `name`, `platforms`. Constructors: `Station(String, int)` and `Station(String)`. Method: `isHub()`.
2. Every station has a name and a number of platforms. Every station can say whether it is a hub (10 or more platforms).
3. `false` — the second constructor calls `this(name, 2)`, so the station has 2 platforms.
4. No. Java only adds a default constructor if a class has no constructor at all; `Station` has two, none without parameters.
:::

## Plan test cases

A method `int ticketPrice(int age)` returns the price of a regional ticket in euros: children under 6 travel free, children from 6 to 14 pay 5 euros, everybody else pays 10 euros.

1. Write down a list of test cases (input and expected result) that covers every rule **and every boundary**.
2. Write one of them as a complete JUnit test method in given – when – then form.

::: answer lines=8
:::

::: hint
Boundaries are where mistakes happen: test the last value of one rule and the first value of the next.
:::

::: solution
1. Test cases, e.g.: 0 → 0 · 5 → 0 · 6 → 5 · 14 → 5 · 15 → 10 · 40 → 10. Boundary pairs 5/6 and 14/15 are essential; 0 and a typical adult age are useful extras. (Negative ages are not specified — a good question for the person who wrote the requirement.)
2. For example:

```java
@Test
void childOfSixPaysFive() {
    // given
    TicketShop shop = new TicketShop();
    // when
    int price = shop.ticketPrice(6);
    // then
    assertEquals(5, price);
}
```
:::

## Constructor chain

What does `new Ice();` print? Write down the lines in order and explain the order.

```java
class Vehicle {
    Vehicle()            { System.out.println("Vehicle()"); }
    Vehicle(String id)   { this(); System.out.println("Vehicle(" + id + ")"); }
}
class Train extends Vehicle {
    Train(String id)     { super(id); System.out.println("Train(" + id + ")"); }
    Train()              { this("unknown"); System.out.println("Train()"); }
}
class Ice extends Train {
    Ice()                { System.out.println("Ice()"); }
}
```

::: answer lines=6
:::

::: solution
```text
Vehicle()
Vehicle(unknown)
Train(unknown)
Train()
Ice()
```
`Ice()` has no explicit `super(...)`, so Java calls `super()` = `Train()` first. `Train()` calls `this("unknown")` = `Train(String)`, which calls `super(id)` = `Vehicle(String)`, which calls `this()` = `Vehicle()`. The superclass part is always initialised first, so the output runs from the top of the hierarchy down; each constructor prints after the call it starts with has returned.
:::

## Compile, run or crash?

`DiningCar` and `SleeperWagon` both extend `Wagon`. For each line: does it compile? If yes, does it run, or does it throw a `ClassCastException`?

```java
Wagon w1 = new DiningCar();                 // (a)
DiningCar d1 = w1;                          // (b)
Object o = w1;                              // (c)
Wagon w2 = (Wagon) o;                       // (d)
SleeperWagon s = (SleeperWagon) w1;         // (e)
DiningCar d2 = (DiningCar) w2;              // (f)
String text = (String) w1;                  // (g)
```

::: answer lines=7
:::

::: solution
- (a) compiles, runs — upcast, implicit
- (b) does **not** compile — downcast without cast
- (c) compiles, runs — every class is an `Object`
- (d) compiles, runs — the object is a `DiningCar`, which is a `Wagon`
- (e) compiles (the types are related), but throws a `ClassCastException`: the object is a `DiningCar`, not a `SleeperWagon`
- (f) compiles, runs — the object really is a `DiningCar`
- (g) does **not** compile — `Wagon` and `String` are unrelated classes, the cast can never succeed
:::

## Inheritance or not?

For each pair, decide whether inheritance (`extends`) fits. Use the "is a" test and give a short reason.

1. `LongDistanceTrain` and `Train`
2. `Train` and `Wagon`
3. `TrainDriver` and `Employee`
4. `Timetable` and `Journey`
5. `Station` and `Platform`

::: answer lines=5
:::

::: solution
1. Yes: a long-distance train is a train.
2. No: a train is not a wagon — a train **has** wagons (association, session 5).
3. Yes: a train driver is an employee.
4. No: a timetable **contains** journeys.
5. No: a station **has** platforms.
:::

## Optional challenge: staff model {.optional}

A railway operator employs train drivers, conductors and dispatchers. All have a staff number and a name; drivers have a licence class, conductors a list of languages, dispatchers a control centre. Sketch the classes with their fields and constructors (no methods needed). Where does `super(...)` appear?

::: answer lines=8
:::

::: solution
A superclass `Employee` with `staffNumber` and `name` and a constructor `Employee(String staffNumber, String name)`; subclasses `TrainDriver` (`licenceClass`), `Conductor` (`languages`, e.g. `String[]`) and `Dispatcher` (`controlCentre`), each `extends Employee`. Each subclass constructor takes the common values plus its own and starts with `super(staffNumber, name);`. Since `Employee` has no constructor without parameters, the `super(...)` call is mandatory in every subclass.
:::

## Exam-style task

In the oral exam you get this code and the question: *"The test fails. Find the cause, fix it, and explain to your group what `this` means here."*

```java
public class Locomotive {
    private int powerKw;

    public Locomotive(int powerKw) {
        powerKw = powerKw;
    }

    public int getPowerKw() {
        return powerKw;
    }
}

// in a test:
assertEquals(6400, new Locomotive(6400).getPowerKw());   // fails: expected 6400 but was 0
```

::: answer lines=5
:::

::: solution
Inside the constructor, the parameter `powerKw` hides the field with the same name. `powerKw = powerKw;` assigns the parameter to itself; the field keeps its default value 0. Fix: `this.powerKw = powerKw;` — `this` refers to the current object, so `this.powerKw` is the field and `powerKw` the parameter.
Marking hint: full marks need the cause (shadowing: the parameter hides the field), the fix with `this.`, and the explanation of `this` as a reference to the current object; mentioning that fields have the default value 0 explains the "was 0".
:::

## References {.references}

- Beck, K. (2003). *Test-driven development: By example*. Addison-Wesley.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Oracle. (n.d.). *Classes and objects*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/java/javaOO/index.html
