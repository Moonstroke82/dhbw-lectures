---
course: Advanced Programming in Java
session: 2
title: Classes, Objects and Inheritance
subtitle: Test-driven development · classes and objects · constructors · inheritance · casting objects
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

# Classes, Objects and Inheritance {.title}

::: notes
Time plan for today (3 h): recap 10 min · test-driven development + exercise 40 min · classes and objects + exercises 45 min · break 10 min · inheritance + exercise 35 min · casting objects + exercise 25 min · wrap-up 5 min · ~10 min buffer.
Before starting: everybody runs Git › Update Project to get the modules tdd and classes. Ask how far students got with the session 1 exercises; discuss one solution of JourneyInfo.arrivalMinute (the % operator) if needed.
:::

---

# Today's Agenda

1. Recap: data types and casting
2. Test-driven development: red – green – refactor
3. Classes and objects: fields, constructors, methods
4. Inheritance: `extends` and `super`
5. Casting objects: upcast, downcast, `instanceof`
6. Wrap-up and outlook

::: notes
Time and format guide (not shown to students):
0:00 Recap (quiz, pairs) · 0:10 TDD (input + live demo + exercise) · 0:50 Classes and objects (input + demo + exercises 1–2) · 1:35 Break · 1:45 Inheritance (input + demo + exercise 3) · 2:20 Casting objects (input + demo + exercise 4) · 2:45 Wrap-up · ~10 min buffer.
If time is short, the AI comparison task becomes self-study.
:::

---

# Recap: What Is the Value?

```java
int seats = 80 * 12;
byte b = (byte) 200;
double d = seats / 100;
long ms = 50_000 * 60_000L;
int cents = (int) (4.35 * 100);
```

::: callout
Write down the five values, then compare with your neighbour. Which lines are widening, which are narrowing?
:::

::: notes
Answers: 960 · −56 (narrowing, lowest 8 bits) · 9.0 (integer division first, then widening to double!) · 3,000,000,000 (long calculation because of L) · 434 (floating point 434.99999999999994, cut off). Line 3 is the new trap: the division is done in int before the widening.
:::

---

# Test-Driven Development {.section}

---

# What Makes a Good Unit Test?

::: cards
### Automated
A framework (JUnit) runs the test and reports the result. No manual checking of console output.

### Small
One test checks one small piece of behaviour — often one method with one kind of input.

### Repeatable
Same code, same result: no dependence on time, randomness or the order of the tests.

### Independent
Each test prepares its own data. Tests may run in any order.
:::

::: source
Adapted from Beck (2003) and Eckstein (2026).
:::

::: notes
Repeatable and independent are the ones beginners break: a test that uses LocalTime.now() or that relies on another test having run first. JUnit does not guarantee an order of test methods.
:::

---

# Structure of a Test: Given – When – Then

```java
class TddDemoTest {

    private TrainStatus status;

    @BeforeEach                       // runs before EVERY test
    void setUp() {
        status = new TrainStatus();   // fresh object for each test
    }

    @Test
    void firstTransition() {
        String state = "scheduled";               // given  (arrange)
        String next = status.next(state);         // when   (act)
        assertEquals("departed", next);           // then   (assert)
    }
}
```

- Further lifecycle annotations: `@AfterEach`, `@BeforeAll`, `@AfterAll`
- Assertions: `assertEquals`, `assertTrue`, `assertFalse`, `assertThrows`, `assertInstanceOf`

::: source
JUnit Team (n.d.); course project, module `tdd` (demo `TddDemoTest`).
:::

::: notes
Given–when–then and arrange–act–assert are the same idea. @BeforeAll/@AfterAll run once per class and must be static. assertThrows comes back in sessions 2 (ClassCastException) and 7 (exceptions).
:::

---

# Red – Green – Refactor

::: layers
- Red: write a test for the next small piece of behaviour. It fails — or does not even compile. Think from the caller's view: how should the method be used?
- Green: write the simplest code that makes the test pass. Even returning a constant is fine.
- Refactor: improve the code — names, duplication, structure — while all tests stay green.
:::

::: callout
Repeat in small steps. The tests are your safety net for every later change.
:::

::: source
Beck (2003).
:::

::: notes
Live demo with TrainStatus (requirement in the class comment): (1) write firstTransition, run: red. (2) return "departed"; green. (3) add allTransitions: red; add if-statements: green. (4) refactor to the ORDER array: still green. Point out that the refactor step is only safe because the tests exist.
:::

---

# Exercise: Delay Classifier (TDD) {.exercise}

In module `tdd`, make the tests in `DelayClassifierExerciseTest` green — **one test at a time, in order**:

1. Run all tests: everything is red
2. Make exercise 1a green with the simplest code — then 1b, 1c, 1d, 1e
3. After each green test: can you simplify the code? Refactor, run again
4. Exercise 2: punctuality in percent for an array of delays

::: callout
Resist writing the full solution at once. The point is the rhythm: one red test, the simplest green, refactor.
:::

::: notes
Pairs: one types, one decides what the simplest step is; swap after each test. Discuss: after 1a, "return \"on time\";" is a valid green step. Exercise 2: integer division rounds down (2 * 100 / 3 = 66); an empty array must not divide by zero.
:::

---

# Classes and Objects {.section}

---

# Object-Oriented Programming in One Slide

::: columns
**Core ideas**

- **Class:** blueprint — which data and which behaviour
- **Object:** a concrete instance with its own values
- **Inheritance:** a class takes over and extends another class
- **Encapsulation:** internal details are hidden (session 3)
|||
**Why?**

- Code close to the business domain: `Train`, `Wagon`, `Timetable`
- Reuse: common code once, in the superclass
- Modularity: parts can be developed and tested separately
- Maintainability: changes stay local
:::

::: source
Adapted from Eckstein (2026); Oracle (n.d.-a).
:::

::: notes
Contrast with what students know from W4WI_103: variables and methods without a domain structure. OOP organises the same code around domain objects. Ask: which objects would a ticket shop need? (Ticket, customer, journey, price, payment.)
:::

---

# Packages and Imports

- A **package** groups classes; it matches a folder: `de/dhbw/classes/demo/Train.java`
- The fully qualified name makes a class unique: `de.dhbw.classes.demo.Train`
- Classes from **other packages** need an `import`; classes in the same package and in `java.lang` (e.g. `String`) do not

```java
package de.dhbw.classes.exercise;

import de.dhbw.classes.demo.Train;   // a class from another package
import java.util.List;               // a class from the Java class library

public class Depot { … }
```

::: source
Gosling et al. (2025, Chapter 7); adapted from Eckstein (2026).
:::

::: notes
Show in IntelliJ: Alt+Enter (Windows) / Option+Enter (macOS) adds a missing import. Library classes come from JAR files (Java archives) that Maven downloads — e.g. JUnit.
:::

---

# Anatomy of a Class

```java
public class Train {

    private String number;                    // fields: the state of each object
    private int maxSpeedKmh;

    public Train(String number, int maxSpeedKmh) {   // constructor: same name, no return type
        this.number = number;                 // this.number = field, number = parameter
        this.maxSpeedKmh = maxSpeedKmh;
    }

    public String describe() {                // method: behaviour
        return "Train " + number + " (max. " + maxSpeedKmh + " km/h)";
    }
}
```

::: source
Course project, module `classes` (demo `Train`); adapted from Eckstein (2026).
:::

::: notes
"Every Train has a number and a maximum speed; every Train can describe itself." — reading a class aloud like this is good oral-exam practice. private is explained in session 3; for now: fields private, methods public.
:::

---

# Creating Objects

```java
Train re4 = new Train("RE 4", 160);
```

| Part | Step | What happens |
|---|---|---|
| `Train re4` | Declaration | A variable that can refer to a `Train` |
| `new` | Instantiation | Memory for a new object is reserved |
| `Train("RE 4", 160)` | Initialisation | The constructor sets the starting values |

::: columns
**Default constructor**

- Without any constructor, Java adds an invisible one without parameters
- As soon as you write **one** constructor, it is gone
|||
**`this(...)`**

- Calls another constructor of the same class
- Avoids duplicated initialisation code

```java
public Train(String number) {
    this(number, 160);
}
```
:::

::: source
Gosling et al. (2025, Sections 8.8.7 and 8.8.9); adapted from Eckstein (2026).
:::

::: notes
Exam-style question from the previous course: "List the three steps of creating an object." Demo: ClassesDemoTest. Show the compiler error after deleting Train(String): new Train("RE 4") no longer compiles.
:::

---

# Exercise: Wagons {.exercise}

In module `classes`, implement `exercise/Wagon.java` until exercises 1 and 2 in `ClassesExerciseTest` are green:

1. A wagon has a **number** and a number of **seats**: add fields, the constructor and the two getters; `freeSeats(passengers)` must never be negative
2. A **standard wagon** has 80 seats: implement `Wagon(int number)` with `this(...)`

::: callout
Tests for exercises 3 and 4 stay red for now — that is fine.
:::

::: notes
Typical mistakes: forgetting this. in the constructor (the parameter is assigned to itself, the field stays 0); returning seats − passengers without the lower bound. Math.max(0, …) is the elegant solution; an if is fine too.
:::

---

# Optional: A Class from an AI Tool {.exercise .optional}

1. Ask an AI tool: *"Write a Java class Locomotive with a type (electric or diesel), power in kW and a method that says whether it can pull a given number of wagons."*
2. Compare the result with how we write classes: fields, constructor, naming, `this`
3. Which assumptions did the AI make that nobody asked for? Which would you change?

::: callout
Checking generated code is a skill of its own: you are responsible for every line you commit.
:::

::: notes
Typical findings: invented rules (e.g. "500 kW per wagon"), public fields, unnecessary setters, String instead of a fixed set of values for the type (enums come in session 5), German/English mix. This is the only kind of AI use encouraged in exercises: generate, then critically review.
:::

---

# Inheritance {.section}

---

# Superclass and Subclass

```text
                 Train
        number, maxSpeedKmh
        describe()
            ▲               ▲
            │ extends       │ extends
     RegionalTrain     LongDistanceTrain
     tariffZone        diningCar
                       describe()  (overridden)
```

- **Generalisation:** the superclass holds what all trains have in common
- **Specialisation:** the subclass adds fields and methods — "a regional train **is a** train"
- A subclass inherits everything that is not `private`; private fields exist, but only the superclass can access them
- Every class without `extends` inherits from `Object`

::: source
Gosling et al. (2025, Section 8.1.4); adapted from Eckstein (2026).
:::

::: notes
The "is a" test: if "X is a Y" sounds wrong, inheritance is wrong (a train is not a wagon; a train has wagons — that is an association, session 5). Java has single inheritance: one superclass only (interfaces in session 3). Object and its methods (equals, hashCode, toString) are session 8.
:::

---

# `extends` and `super`

```java
public class RegionalTrain extends Train {

    private final String tariffZone;

    public RegionalTrain(String number, String tariffZone) {
        super(number, 160);          // calls Train(String, int) - must come first
        this.tariffZone = tariffZone;
    }
}
```

- Every constructor first calls a constructor of the superclass — explicitly with `super(...)` or implicitly with `super()`
- If the superclass has no constructor without parameters, `super(...)` is mandatory
- `super.describe()` calls the superclass version of a method

::: source
Gosling et al. (2025, Section 8.8.7); course project, module `classes` (demo `RegionalTrain`).
:::

::: notes
Demo: InheritanceDemoTest, demos 3 and 4. Show the compiler error when super(...) is removed: "There is no default constructor available in Train". LongDistanceTrain.describe() shows super.describe() + extra text.
:::

---

# Exercise: Sleeper Wagons {.exercise}

Implement `exercise/SleeperWagon.java` until exercise 3 is green:

- A sleeper wagon **is a** wagon with a number of **compartments** of 4 beds each (beds count as seats)
- It may have a **shower**
- Pass the correct number of seats to the `Wagon` constructor with `super(...)`

::: callout
Question for the discussion: why can `SleeperWagon` not simply set the field `seats` itself?
:::

::: notes
Answer: seats is private in Wagon (and final in the model solution), so only Wagon's constructor can set it — the subclass must go through super(...). This prepares visibility in session 3.
:::

---

# Casting Objects {.section}

---

# Upcast, Downcast and `instanceof`

::: columns
**Upcast — implicit**

```java
Train t = new RegionalTrain("RB 68", "VRN");
```

- A `RegionalTrain` **is a** `Train`
- Through `t`, only `Train` methods are visible
|||
**Downcast — explicit**

```java
RegionalTrain r = (RegionalTrain) t;
r.getTariffZone();
```

- Compiles if the types are related
- Fails at runtime with `ClassCastException` if the object is not a `RegionalTrain`
:::

::: callout
Check first: `if (t instanceof RegionalTrain r) { r.getTariffZone(); }` — test and cast in one step.
:::

::: source
Gosling et al. (2025, Sections 5.5 and 15.20.2); adapted from Eckstein (2026).
:::

::: notes
Compare with session 1: widening/narrowing of primitives vs. upcast/downcast of objects. Important difference: casting an object does not change the object, only the view on it (the variable type). Demo: InheritanceDemoTest, demos 5 and 6 (assertThrows with ClassCastException). Pattern matching for instanceof is standard since Java 16.
:::

---

# Exercise: Inspecting a Night Train {.exercise}

Implement `exercise/TrainInspector.java` until exercise 4 is green:

1. `totalSeats` — the sum of the seats of all wagons in the array
2. `countShowers` — the number of **sleeper wagons with a shower**

::: callout
The array has the type `Wagon[]`, but some elements are `SleeperWagon`s. How do you get to `hasShower()`?
:::

::: notes
Exercise 4b needs instanceof plus a cast — or the pattern form. Ask one pair to explain why totalSeats works without any cast: getSeats() is defined in Wagon (polymorphism preview, session 9).
:::

---

# Wrap-up and Outlook

::: columns
**Today**

- Unit tests: given – when – then, JUnit lifecycle
- Red – green – refactor
- Classes, objects, constructors, `this(...)`
- Inheritance with `extends` and `super(...)`
- Upcast, downcast, `instanceof`
|||
**Next session: visibility, interfaces and abstract classes**

- `private`, `protected`, `public` and package visibility
- Interfaces: contracts for classes
- Abstract classes: half-finished superclasses
- A wagon model with all three
:::

::: callout
Before next session: finish the exercises, try worksheet 2, and run **Git › Update Project**.
:::

::: notes
Quick pace check after session 2 (as agreed): too fast, right, too slow? Adjust the plan in SESSION_PLAN.md if needed.
:::

---

# References {.references}

- Beck, K. (2003). *Test-driven development: By example*. Addison-Wesley.
- Eckstein, T. (2026). *Programmierung II mit Java* [Unpublished course material]. DHBW Mannheim.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- JUnit Team. (n.d.). *JUnit 5 user guide*. https://junit.org/junit5/docs/current/user-guide/
- Oracle. (n.d.-a). *Classes and objects*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/java/javaOO/index.html
- Oracle. (n.d.-b). *Inheritance*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/java/IandI/subclasses.html
