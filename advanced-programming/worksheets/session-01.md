---
course: Advanced Programming in Java
session: 1
title: Java Basics and Primitive Data Types
subtitle: Practice tasks for class structure, naming, primitive types and casting
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

This worksheet lets you practise the concepts of session 1 on your own. Tasks 1–5 and the exam-style task can be done on paper; check your answers afterwards in IntelliJ (for example in a new test method in your own copy of `BasicsDemoTest`). The programming exercises of the session (`JourneyInfo`, `Conversions`) are in the course project and are not repeated here. The terms follow the session slides, which are based on the Java Language Specification (Gosling et al., 2025) and the Java Tutorials (Oracle, n.d.).

## Rule or convention?

Which of these names are **not allowed** by the compiler (rule), and which are allowed but **break a naming convention**? Give the better name.

| Name | Used as |
|---|---|
| `regionalTrain` | class name |
| `2ndPlatform` | variable |
| `MAX_WAGONS` | constant |
| `Departure_Time` | variable |
| `class` | variable |
| `getTrainNumber` | method |

::: answer lines=6
:::

::: solution
- `regionalTrain` as a class name: allowed, but breaks the convention → `RegionalTrain`
- `2ndPlatform`: **not allowed** (an identifier must not start with a digit) → `secondPlatform`
- `MAX_WAGONS` as a constant: correct
- `Departure_Time` as a variable: allowed, but breaks the convention → `departureTime`
- `class`: **not allowed** (keyword) → e.g. `trainClass`
- `getTrainNumber` as a method: correct
:::

## Find the compiler errors

The following class does not compile. Find **four** errors and correct them.

```java
package de.dhbw.basics.demo

public class Platform {

    public int number;

    public String describe() {
        String text = "Platform " + Number;
        return text
    }

    public boolean isHigh() {
        return number > 10;
    }
```

::: answer lines=5
:::

::: hint
Look at the ends of lines, at upper and lower case, and count the braces.
:::

::: solution
1. `package de.dhbw.basics.demo` — missing `;`
2. `Number` — Java is case-sensitive; the field is `number`
3. `return text` — missing `;`
4. The closing `}` of the class is missing
(Also: the file must be called `Platform.java`.)
:::

## Choose the data type

Choose the **smallest suitable** primitive type for each value and write the declaration with a literal.

1. Number of wagons of a train (at most 40)
2. Number of passengers per year on a busy line (about 120 million)
3. Time stamp in milliseconds since 1 January 1970
4. Ticket price in euros, e.g. 19.99
5. Whether a train is cancelled
6. The track section letter, e.g. A or B

::: answer lines=6
:::

::: solution
1. `byte wagons = 40;` (−128 … 127)
2. `int passengers = 120_000_000;` (an `int` reaches about 2.1 billion)
3. `long timestamp = 1_767_225_600_000L;` (too large for `int`; note the `L`)
4. `double price = 19.99;` — for calculations with money, better whole cents as `int` (`1999`)
5. `boolean cancelled = true;`
6. `char section = 'A';` (single quotes)
:::

## Widening or narrowing?

For each assignment: widening or narrowing? Does it compile as written? If yes, what is the value of the variable on the left?

```java
int i = 300;
long l = i;           // (a)
byte b = i;           // (b)
byte c = (byte) i;    // (c)
double d = i;         // (d)
int e = (int) 7.9;    // (e)
char f = 'C';
int g = f;            // (g)
```

::: answer lines=7
:::

::: solution
- (a) widening, compiles: `300`
- (b) narrowing **without cast**: does **not** compile ("possible lossy conversion from int to byte")
- (c) narrowing with cast, compiles: `44` (300 − 256; only the lowest 8 bits are kept)
- (d) widening, compiles: `300.0`
- (e) narrowing with cast, compiles: `7` (the decimal part is cut off, not rounded)
- (g) widening, compiles: `67` (the UTF-16 code of 'C')
:::

## Predict the output

What does this code print? Explain each line in one sentence.

```java
int seatsPerWagon = 80;
int wagons = 12;
System.out.println(seatsPerWagon * wagons / 100);
System.out.println(seatsPerWagon * wagons / 100.0);
System.out.println(1_000_000 * 3_000);
System.out.println(1_000_000L * 3_000);
System.out.println("Platform " + 1 + 2);
System.out.println(1 + 2 + " is the platform");
```

::: answer lines=6
:::

::: solution
- `9` — `960 / 100` is an integer division: the remainder is dropped
- `9.6` — `100.0` is a `double`, so the whole division is done in `double`
- `-1294967296` — `int * int` overflows (3 billion does not fit into an `int`), without an error
- `3000000000` — the `L` makes the calculation `long`
- `Platform 12` — evaluated from left to right: `"Platform " + 1` is already a `String`, then `+ 2` appends
- `3 is the platform` — `1 + 2` is added first (both `int`), then the text is appended
:::

## Optional challenge: the departure board {.optional}

A departure board stores the delay of a train in a `byte` (in minutes). In winter, a train is 140 minutes late.

1. What does the board show if the code is `byte delay = (byte) 140;`?
2. Which type would you choose instead, and why?
3. Where else in a railway system could an overflow happen unnoticed? Name two examples.

::: answer lines=5
:::

::: solution
1. `-116` (140 − 256): a delay is shown as a negative number — the train seems to be early.
2. `short` (up to 32,767 minutes) or simply `int`; saving one byte is not worth the risk. In general, use `int` for counts and amounts unless there is a reason not to.
3. For example: time stamps in milliseconds stored as `int`; summing passengers or revenue over a year; seat reservations summed over the whole network; distances in metres over many journeys.
:::

## Exam-style task

In the oral exam you are shown this code and asked: *"What is wrong here, and how do you fix it? Explain to your group."*

```java
public long journeyMillis(int hours) {
    return hours * 60 * 60 * 1000;
}
```

The method returns a negative number for `journeyMillis(600)`. Explain why — using the terms *int arithmetic*, *overflow* and *widening* — and give the corrected code.

::: answer lines=6
:::

::: solution
`hours * 60 * 60 * 1000` is calculated entirely as `int`, because all operands are `int`. For 600 hours the result is 2,160,000,000, which is larger than `Integer.MAX_VALUE` (2,147,483,647): the int overflows and becomes negative. Only then is the (already wrong) result widened to `long` for the return. Fix: make the calculation a `long` calculation from the start, e.g. `return hours * 60L * 60 * 1000;` or `return (long) hours * 60 * 60 * 1000;`.
Marking hint: full marks need the order of events (int calculation first, overflow, widening only afterwards) and a fix that widens **before** the multiplication — `(long) (hours * 60 * 60 * 1000)` is wrong.
:::

## References {.references}

- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Oracle. (n.d.). *Primitive data types*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/java/nutsandbolts/datatypes.html
