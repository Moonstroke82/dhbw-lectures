---
course: Advanced Programming in Java
session: 1
title: Setup, Tools and Java Basics
subtitle: Course introduction · the railway case · IntelliJ, Maven and JUnit · primitive data types and casting
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

# Setup, Tools and Java Basics {.title}

::: notes
Welcome. Introduce yourself briefly (background, where you use Java or software development in your own work).
Time plan for today (3 h): course intro 20 min · railway case 15 min · tools and setup check 30 min · break 10 min · Java basics + exercise 40 min · data types and casting + exercise 50 min · wrap-up 5 min · ~10 min buffer.
Students should have done the setup guide before today. Expect a few laptops that are not ready: pair them with a neighbour for the exercises and fix the setup during the break.
:::

---

# Today's Agenda

1. Welcome and course overview
2. The running case: the IT of a railway operator
3. Tools: JDK, IntelliJ, Maven, Git and JUnit — setup check
4. Java basics: structure of a class, statements, a first unit test
5. Primitive data types and type conversion (casting)
6. Wrap-up and outlook

::: notes
Time and format guide (not shown to students):
0:00 Welcome and course overview (input) · 0:20 Railway case (input + short discussion) · 0:35 Tools and setup check (demo + hands-on) · 1:05 Break · 1:15 Java basics (input + demo + exercise) · 1:55 Data types and casting (input + demo + exercise) · 2:45 Wrap-up · ~10 min buffer.
If the setup check takes long, shorten the Java basics input: students know most of it from W4WI_103 (Grundlagen der Programmierung). Keep the casting exercise.
:::

---

# What You Will Be Able to Do After This Course

- **Model** a business domain as classes, interfaces and associations
- **Apply** inheritance, abstraction and polymorphism in Java
- **Use** the Java class library: collections, generics, enums and records
- **Write** functional-style code with lambdas and streams
- **Handle** errors with exceptions and **test** your code with JUnit
- **Explain and justify** your own code and models to others

::: source
Based on the module description W4WI_104 *Fortgeschrittene Programmierkonzepte, Algorithmen und Datenstrukturen*, DHBW.
:::

::: notes
This course is the Java part of module W4WI_104. The second part (algorithms and data structures) is taught by a second lecturer; both parts are examined together. The last outcome matters for the exam: students have to explain their code and models orally.
:::

---

# Course Roadmap: 9 Sessions in Three Parts

| Part | Sessions | Topics |
|---|---|---|
| A · Object-oriented foundations | 1–3 | Setup and basics, classes and inheritance, interfaces and abstract classes |
| B · Working with the class library | 4–6 | Collections, associations and enums, generics and functional programming |
| C · Robust code and exam preparation | 7–9 | Exceptions and static elements, the Object contract and records, polymorphism and exam practice |

::: callout
Slides, worksheets and the roadmap are on the course page. The code for every session is in the course project.
:::

::: notes
The plan is reviewed after sessions 1 and 2: if we are faster or slower, topics move. Mention the course page link (moonstroke82.github.io/dhbw-lectures/advanced-programming/).
:::

---

# How We Work

::: cards
### Input, demo, exercise
Every topic follows the same rhythm: short input, live demo in the course project, exercise at your laptop, discussion of solutions.

### Exercises are tests
Each exercise is a JUnit test that starts **red**. You write the code that makes it **green** — without changing the test.

### Core and optional
Core slides are exam-relevant. Slides marked **Optional · Self-study** are for deeper reading.

### AI tools
Use them to have code explained. Write the exercise code yourself — AI tools are not allowed in the exam.
:::

::: notes
Make the "do not change the tests" rule explicit: a test that was changed to pass proves nothing. Solutions are discussed in class; they are not in the repository.
AI rule (as in the setup guide): explaining yes, generating the exercise code no. In sessions 2 and 3 there are tasks where students generate code with AI on purpose and then check it.
:::

---

# The Exam

::: columns
**Format**

- Joint exam for both parts of the module (Java + algorithms and data structures)
- 60 minutes, in groups of three
|||
**Two parts**

- **Oral:** modelling a scenario or an interview about concepts and code
- **Written, live at the computer:** writing and changing code
:::

::: callout
The exam simulates everyday work as a software developer: understand a problem, model it, write code, and explain it.
:::

::: notes
Details (dates, rooms, allowed tools) will be announced in good time. IDE auto-completion is allowed; code generation only when the examiners ask for it; AI tools are not allowed. Session 9 includes a mock exam in groups of three.
:::

---

# The Running Case: The IT of a Railway Operator {.section}

---

# Three Views on Railway Operations

| View | Question | Examples | Data |
|---|---|---|---|
| **Infrastructure** | What exists? | Stations, tracks, sections, routes | Master data (static) |
| **Planning** | What should happen? | Timetable, journeys, train compositions | Planned data (target) |
| **Operations** | What actually happens? | Departures, arrivals, delays, diversions | Actual data (events) |

::: source
Adapted from Eckstein (2026).
:::

::: notes
The same distinction exists in almost every business domain (master data, plan, actual), so students will meet it again in other modules. Ask: what would be the three views for an online shop? (Products and warehouses / orders and delivery plans / actual shipments and returns.)
The operator in this course is fictional; real station names are used only as examples.
:::

---

# Key Terms of the Domain

::: cards
### Station
A place where trains stop, e.g. Mannheim Hbf. Has platforms and tracks.

### Section and route
A section connects two stations. A route is a sequence of sections, e.g. Mannheim – Frankfurt.

### Train and wagon
A train has a number (e.g. RE 4), a locomotive and wagons: passenger or freight wagons.

### Journey and timetable
A journey is one trip of a train on a route at a planned time. A timetable is the set of all journeys of a period.
:::

::: notes
Keep it short — the terms come back as classes in the next sessions. If students have railway experience (commuting, working student at a transport company), let them add terms: delay, connection, platform change, diversion.
:::

---

# Preview: From Domain to Class Model

::: columns
**Domain objects**

- Train (regional, long-distance), wagon (passenger, freight), locomotive
- Station, section, route, track
- Journey, timetable, departure, arrival
- Passenger, train driver, delay
|||
**In Java (sessions 2–8)**

- Classes and inheritance: `Train`, `RegionalTrain`
- Interfaces and abstract classes: `Wagon`
- Associations: a `Train` has `Wagon`s
- Enums, records, collections, exceptions
:::

::: callout
Translating a business domain into code is a core skill of this course — and of the oral exam.
:::

::: notes
Optional: show the class model from the course project's `basics` / later modules. Do not go into detail; the point is the direction: domain terms become classes, relationships become associations.
:::

---

# Tools {.section}

---

# The Toolchain

::: cards
### JDK 25
Java Development Kit: compiler (`javac`) and runtime (JVM). Java 25 is a long-term support release.

### IntelliJ IDEA
Integrated development environment: editor, debugger, test runner, Git and Maven integration.

### Maven
Build and dependency management: compiles the code, downloads libraries such as JUnit, runs the tests.

### Git and JUnit
Git brings the course project to your laptop and updates it. JUnit runs the tests that check your code.
:::

::: notes
Java source code (.java) is compiled to bytecode (.class), which runs on every Java Virtual Machine — this is Java's platform independence. Mention LTS: long-term support releases (17, 21, 25) are the ones companies use.
:::

---

# A Maven Project: Convention over Configuration

```text
advanced-programming-java/       <- project root, parent pom.xml
├── pom.xml                      <- lists all modules, Java version, JUnit
├── setup-check/                 <- one module per topic
├── basics/
│   ├── pom.xml
│   └── src/
│       ├── main/java/de/dhbw/basics/
│       │   ├── demo/            <- code shown in class
│       │   └── exercise/        <- your code goes here
│       └── test/java/de/dhbw/basics/
│           ├── demo/            <- demo tests
│           └── exercise/        <- the exercises: make them green
└── datatypes/
```

::: source
Apache Software Foundation (n.d.); adapted from Eckstein (2026).
:::

::: notes
Maven assumes a standard layout (src/main/java, src/test/java, target) — if you follow it, there is almost nothing to configure ("convention over configuration"). The pom.xml (Project Object Model) describes the project: modules, Java version, dependencies. The parent POM holds what all modules share. target/ holds the compiled classes and is not in Git.
:::

---

# Hands-on: Setup Check {.exercise}

1. Open the course project in IntelliJ (setup guide, step 3)
2. **Git › Update Project** to get today's modules `basics` and `datatypes`
3. Run the tests in `setup-check/src/test/java`: right-click › **Run 'All Tests'**
4. All green? Help your neighbour. Red? Read the message — it names the fix

::: callout
The most common problem: the project uses the wrong Java version. Fix: **File › Project Structure › Project › SDK = 25**.
:::

::: notes
Walk around. Typical problems: wrong SDK (fix as on the slide); Maven has not finished loading (wait for the progress bar, or Maven tool window › Reload All Maven Projects); project folder in OneDrive (move it); Windows: long paths. If a laptop cannot be fixed in 10 minutes, the student works with a neighbour today and you fix it in the break.
:::

---

# Java Basics {.section}

---

# Structure of a Java Class

```java
package de.dhbw.basics.demo;                      // package = folder

public class TravelTime {                         // class name = file name

    public static final int MINUTES_PER_HOUR = 60; // constant

    public int toMinutes(int hours, int minutes) { // method signature
        int total = hours * MINUTES_PER_HOUR + minutes;
        return total;                              // statement ends with ;
    }
}
```

::: source
Course project, module `basics` (demo `TravelTime`); adapted from Eckstein (2026).
:::

::: notes
Live demo: open TravelTime.java in IntelliJ. Point out the package/folder correspondence, the method signature (modifiers, return type, name, parameters), and that the class has no main method — we run code through tests.
:::

---

# Syntax Rules and Conventions

::: columns
**Rules (the compiler checks them)**

- One public class per file; the file name is the class name
- Java is case-sensitive: `total` ≠ `Total`
- Blocks are enclosed in `{ … }`
- Every statement ends with `;`
- Identifiers start with a letter, `_` or `$`
|||
**Conventions (people check them)**

- Classes: `UpperCamelCase` — `RegionalTrain`
- Methods and variables: `lowerCamelCase` — `toMinutes`
- Constants: `UPPER_CASE` — `MINUTES_PER_HOUR`
- Packages: lower case — `de.dhbw.basics`
- Meaningful names: `travelMinutes`, not `x`
:::

::: source
Gosling et al. (2025, Chapter 3); Oracle (n.d.-a).
:::

::: notes
Conventions are not enforced by the compiler, but code reviews — and the exam — expect them. Ask: which of these names break a rule and which break a convention? `2ndTrain` (rule), `regionaltrain` as a class name (convention), `class` as a variable name (rule: keyword).
:::

---

# Statements and Keywords

::: columns
**Kinds of statements**

- Declarations: `int platform;` · `var destination = "Mannheim Hbf";`
- Expression statements: assignments, method calls
- Control flow: `if`, `switch`, `for`, `while`
- Jumps: `return`, `break`, `continue`, `throw`
- Blocks: `{ … }` group statements
|||
**Keywords (a selection)**

- `class`, `interface`, `enum`, `record`
- `public`, `private`, `protected`, `static`, `final`
- `if`, `else`, `switch`, `for`, `while`, `do`
- `return`, `new`, `this`, `super`, `null`, `true`, `false`
:::

::: source
Gosling et al. (2025, Chapters 3 and 14); adapted from Eckstein (2026).
:::

::: notes
`var` (since Java 10) lets the compiler infer the type of a local variable from the value; the variable still has a fixed type. It only works for local variables with an initial value: `var count;` does not compile.
:::

---

# A First Unit Test: Given – When – Then

```java
class BasicsDemoTest {

    @Test
    void travelTimeInMinutes() {
        // given
        TravelTime travelTime = new TravelTime();
        // when
        int minutes = travelTime.toMinutes(1, 25);
        // then
        assertEquals(85, minutes);       // expected, actual
    }
}
```

- A unit test checks **one small piece** of code, runs **automatically** and gives the **same result** every time
- Red: the expectation is not met · Green: it is

::: source
Beck (2003); course project, module `basics` (demo `BasicsDemoTest`).
:::

::: notes
Live demo: run the test, then change 85 to 86 and show the red result with the message "expected: <86> but was: <85>". Order of arguments: expected first, actual second. Session 2 goes deeper: test-driven development with red – green – refactor.
:::

---

# Exercise: Journey Information {.exercise}

In module `basics`, open `JourneyInfoExerciseTest` and make the three tests green by implementing the methods in `exercise/JourneyInfo.java`:

1. `describe` — the text for the departure board, e.g. "RE 4 to Mannheim Hbf, platform 3"
2. `isLongJourney` — a journey is long if it takes **more than** 120 minutes
3. `arrivalMinute` — arrival time in minutes after midnight, also for journeys past midnight

::: callout
Do not change the tests. Run them after every step: one more green test at a time.
:::

::: notes
Work alone or in pairs, then discuss. Exercise 3 is the interesting one: the remainder operator % (24 * 60) handles midnight. Ask a pair to present their solution and explain it — oral exam practice. Typical mistake in exercise 2: >= instead of >.
:::

---

# Primitive Data Types {.section}

---

# The Eight Primitive Types

| Type | Size | Range / values | Example |
|---|---|---|---|
| `byte` | 8 bit | −128 … 127 | `byte wagons = 12;` |
| `short` | 16 bit | −32,768 … 32,767 | `short seats = 650;` |
| `int` | 32 bit | about ±2.1 billion | `int passengers = 1_250_000;` |
| `long` | 64 bit | about ±9.2 × 10¹⁸ | `long ms = 1_767_225_600_000L;` |
| `float` | 32 bit | floating point, about 7 digits | `float speed = 249.5f;` |
| `double` | 64 bit | floating point, about 15 digits | `double price = 19.99;` |
| `char` | 16 bit | one UTF-16 character | `char track = 'B';` |
| `boolean` | — | `true` or `false` | `boolean delayed = true;` |

::: source
Gosling et al. (2025, Section 4.2); Oracle (n.d.-b).
:::

::: notes
Literals: L for long, f for float; underscores only for readability; char in single quotes, String in double quotes. Fields get default values (0, 0.0, false, '\u0000'); local variables do not — the compiler forces you to assign them before use. String is not a primitive type but a class.
:::

---

# Type Conversion: Widening and Narrowing

::: columns
**Widening — implicit**

- From a smaller to a larger type
- `byte → short → int → long → float → double`, and `char → int`
- Happens automatically, no cast needed

```java
byte wagons = 12;
int asInt = wagons;
```
|||
**Narrowing — explicit cast**

- From a larger to a smaller type
- Needs the cast operator `(type)`
- Can lose information — the compiler warns you by refusing to compile without the cast

```java
short seats = 4_000;
byte b = (byte) seats;   // -96
```
:::

::: source
Gosling et al. (2025, Sections 5.1.2 and 5.1.3); adapted from Eckstein (2026).
:::

::: notes
Widening from long to float or double can lose precision (not magnitude) — mention only if asked. Why -96? 4,000 = 0000 1111 1010 0000 in binary; the cast keeps the lowest 8 bits 1010 0000, which as a signed byte is -96. Live demo: CastingDemoTest, demos 3 and 4; first remove the cast and show the compiler error "possible lossy conversion".
:::

---

# Three Pitfalls

::: cards
### Decimals are cut off
`(int) 30.5f` is `30`, not `31`. Use `Math.round` to round.

### Floating point is not exact
`19.99 * 100` is `1998.9999999999998`. For money, calculate in whole cents (or use `BigDecimal`).

### Integer overflow
`50_000 * 60_000` is calculated as `int` and overflows to `-1294967296` — without an error. Use `60_000L`.
:::

::: source
Gosling et al. (2025, Sections 4.2.2 and 15.17.1); course project, module `datatypes` (demo `CastingDemoTest`).
:::

::: notes
Demo 5 in CastingDemoTest shows the overflow live. Ask: where could an overflow happen in a railway system? (Milliseconds in timestamps, passenger counts per year, seat reservations summed over a network.) BigDecimal is optional here; it comes back when we use the class library.
:::

---

# Wrapper Classes and Text Conversion {.optional}

- Every primitive type has a **wrapper class**: `byte → Byte`, `int → Integer`, `char → Character`, `boolean → Boolean`, …
- Wrappers are objects: they can be `null` and offer methods and constants

| Conversion | Code |
|---|---|
| Text → number | `Integer.parseInt("11")` |
| Number → text | `String.valueOf(11)` or `"" + 11` |
| Text → boolean | `Boolean.parseBoolean("true")` |
| Range of a type | `Short.MIN_VALUE`, `Short.MAX_VALUE` |

::: source
Oracle (n.d.-c); course project, module `datatypes` (demo `CastingDemoTest`, demo 6).
:::

::: notes
Collections (session 4) can only hold objects, so wrappers become important there: List<Integer>, not List<int>. Java converts automatically between int and Integer (autoboxing). Integer.parseInt("abc") throws a NumberFormatException — exceptions are session 7.
:::

---

# Exercise: Conversions {.exercise}

In module `datatypes`, make the five tests in `ConversionsExerciseTest` green by implementing `exercise/Conversions.java` — and answer the question in each test's name:

1. `char` → `int`: widening or narrowing?
2. `int` → `byte`: explain the result for 200
3. Minutes → milliseconds: why does `minutes * 60_000` fail for 50,000 minutes?
4. Euros → cents: why is a plain `(int)` cast not enough?
5. Text → platform number: which class helps?

::: notes
Pairs, then discussion with two or three pairs presenting. Expected answers: 1 widening, no cast; 2 narrowing, lowest 8 bits kept, 200 − 256 = −56; 3 int overflow, widen first with 60_000L; 4 floating point inexact + cut off, use Math.round then cast; 5 Integer.parseInt. Students who finish early: worksheet 1.
:::

---

# Wrap-up and Outlook

::: columns
**Today**

- Course, exam and the railway case
- Toolchain: JDK, IntelliJ, Maven, Git, JUnit
- Structure of a class, statements, a first unit test
- Primitive types, widening and narrowing, three pitfalls
|||
**Next session: classes, objects and inheritance**

- Test-driven development: red – green – refactor
- Classes and instances, packages
- Inheritance: regional and long-distance trains
- Casting objects
:::

::: callout
Before next session: finish the exercises, try worksheet 1, and run **Git › Update Project**.
:::

::: notes
Ask for quick feedback on pace: too fast, right, too slow? The plan is reviewed after session 2.
:::

---

# References {.references}

- Apache Software Foundation. (n.d.). *Introduction to the standard directory layout*. Apache Maven Project. https://maven.apache.org/guides/introduction/introduction-to-the-standard-directory-layout.html
- Beck, K. (2003). *Test-driven development: By example*. Addison-Wesley.
- Eckstein, T. (2026). *Programmierung II mit Java* [Unpublished course material]. DHBW Mannheim.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Oracle. (n.d.-a). *Naming conventions*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/java/nutsandbolts/variables.html
- Oracle. (n.d.-b). *Primitive data types*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/java/nutsandbolts/datatypes.html
- Oracle. (n.d.-c). *Numbers and strings*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/java/data/index.html

---

# References: Module Literature {.references}

- Ottmann, T., & Widmayer, P. *Algorithmen und Datenstrukturen*. Spektrum Akademischer Verlag.
- Ratz, D., Schulmeister-Zimolong, D., Seese, D., & Wiesenberger, J. *Grundkurs Programmieren in Java*. Hanser.
- Saake, G., & Sattler, K.-U. *Algorithmen und Datenstrukturen: Eine Einführung mit Java*. dpunkt.
- Sedgewick, R., & Wayne, K. *Algorithmen: Algorithmen und Datenstrukturen*. Pearson Studium.
- Sierra, K., Bates, B., & Gee, T. *Java von Kopf bis Fuß*. O'Reilly.
- Ullenboom, C. *Java ist auch eine Insel*. Rheinwerk Computing.

::: notes
Editions and years as listed in the module handbook (no editions given there); check the current editions in the DHBW library before citing page numbers.
:::
