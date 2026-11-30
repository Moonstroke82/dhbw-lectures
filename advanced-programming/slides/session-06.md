---
course: Advanced Programming in Java
session: 6
title: Generics and Functional Programming
subtitle: Generic classes and methods · bounds and wildcards · lambdas · functional interfaces · streams
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

# Generics and Functional Programming {.title}

::: notes
Time plan for today (3 h): recap 10 min · generics (input + demos) 35 min · generics exercises 25 min · break 10 min · lambdas and functional interfaces 25 min · streams 25 min · stream exercises 35 min · wrap-up 5 min · ~10 min buffer.
Both topics are abstract; keep the input short and let the demos and exercises carry the session. Git › Update Project first (modules generics and functional).
:::

---

# Today's Agenda

1. Recap: overloading, overriding, enums
2. Generics: why type parameters?
3. Generic classes and methods, bounds and wildcards
4. Imperative vs. declarative programming
5. Lambdas, functional interfaces, method references
6. Streams: filter, map, sort, collect

::: notes
Time and format guide (not shown to students):
0:00 Recap (pairs) · 0:10 Generics (input + demos 1–3) · 0:45 Exercises 1–3 · 1:10 Break · 1:20 Imperative/declarative, lambdas (demos 4–5) · 1:45 Streams (demos 6–8) · 2:10 Exercises 4–9 · 2:45 Wrap-up · ~10 min buffer.
:::

---

# Recap: Overload or Override?

```java
class Ticket {
    int price() { return 1000; }
    int price(int passengers) { return price() * passengers; }
}
class ChildTicket extends Ticket {
    @Override int price() { return 500; }
}

Ticket t = new ChildTicket();
System.out.println(t.price(3));
```

::: notes
price(int) overloads price(); ChildTicket.price() overrides. t.price(3) runs the inherited price(int), which calls price() — the overriding version of the object: 500 * 3 = 1500. Good warm-up for dynamic binding.
:::

---

# Generics {.section}

---

# Why Generics?

::: columns
**Without type parameter**

```java
List raw = new ArrayList();
raw.add("RE 4");
raw.add(42);              // nobody stops this
String s = (String) raw.get(1);
// ClassCastException at runtime
```
|||
**With type parameter**

```java
List<String> trains = new ArrayList<>();
trains.add("RE 4");
// trains.add(42);        // compiler error
String s = trains.get(0); // no cast
```
:::

- **Type safety:** errors are found by the compiler, not by the user at runtime
- **No casts**, and the code says what it holds
- **Reuse:** one class `Waitlist<T>` for passengers, seats, wagons, …

::: source
Bloch (2018, Item 26); Naftalin & Wadler (2006); course project, module `generics` (demo 1).
:::

::: notes
Generics have been part of Java since version 5. The collections of session 4 are the best-known generic types: List<E>, Map<K, V>. Raw types still compile for backward compatibility but should never be used in new code.
:::

---

# Generic Classes and Methods

::: columns
**Generic class**

```java
public class Pair<A, B> {
    private final A first;
    private final B second;
    …
    public A getFirst() { return first; }
}

Pair<String, Integer> delay =
    new Pair<>("ICE 75", 12);
```
|||
**Generic method**

```java
public static <T> T firstOrDefault(
        List<T> items, T fallback) {
    return items.isEmpty()
        ? fallback : items.get(0);
}

firstOrDefault(List.of("S 1"), "none");
```
:::

- Type parameters are placeholders: `T` (type), `E` (element), `K`, `V` (key, value)
- The **diamond** `<>` lets the compiler infer the type on the right side
- Only reference types: `Pair<String, Integer>`, not `Pair<String, int>`

::: source
Gosling et al. (2025, Sections 8.1.2 and 8.4.4); course project, module `generics` (demos 2–3); adapted from Eckstein (2026).
:::

::: notes
For a generic method, the <T> before the return type declares the type parameter. Type erasure (optional): at runtime the type arguments are gone — that is why new T() or T.class are not possible.
:::

---

# Bounds and Wildcards

| Notation | Meaning | Example |
|---|---|---|
| `<T extends Number>` | T is `Number` or a subclass — so `doubleValue()` is available | average of Integers or Doubles |
| `<T extends Comparable<T>>` | T can be compared with itself — `compareTo` is available | maximum of Strings or Integers |
| `List<?>` | a list of some unknown type — read as `Object` | count non-null elements |
| `List<? super Integer>` | a list that can **take** Integers | add platform numbers |
| `List<? extends Number>` | a list that **gives** Numbers | sum values |

::: callout
Rule of thumb (PECS): **P**roducer `extends`, **C**onsumer `super`.
:::

::: source
Bloch (2018, Item 31); Naftalin & Wadler (2006); adapted from Eckstein (2026).
:::

::: notes
Upper bounds are the core of today's exercises 2 and 3; wildcards and PECS are good to recognise but not central for the exam. Comparable: compareTo returns a negative number, 0 or a positive number.
:::

---

# Exercise: Generic Waitlist and Statistics {.exercise}

In module `generics`, make `GenericsExerciseTest` green:

- **Exercise 1** `Waitlist<T>` — a generic waitlist with a maximum size: `add` (false if full), `next` (null if empty), `size`, `isFull`
- **Exercise 2** `Statistics.average` — for lists of any `Number` type
- **Exercise 3** `Statistics.max` — for lists of anything `Comparable`, e.g. Strings and Integers

::: callout
The same `Waitlist` class works for `String` and `Integer`. What would you have to write without generics?
:::

::: notes
Exercise 1: use an ArrayDeque or LinkedList inside (session 4). Without generics: one class per type, or a list of Object with casts everywhere. Exercise 3: start with max = null and compare with compareTo.
:::

---

# Functional Programming {.section}

---

# Imperative vs. Declarative

::: columns
**Imperative — how**

```java
List<String> late = new ArrayList<>();
for (Departure d : board) {
    if (d.getDelay() > 5) {
        late.add(d.getTrain());
    }
}
```

- Step by step, changing state
- The order of statements matters
|||
**Declarative — what**

```java
List<String> late = board.stream()
    .filter(d -> d.getDelay() > 5)
    .map(Departure::getTrain)
    .toList();
```

- Describe the result, not the steps
- No changing variables in your code
:::

::: source
Adapted from Eckstein (2026); Urma et al. (2019).
:::

::: notes
Java stays an object-oriented language; since Java 8 it supports a functional style for data processing. Both versions are correct — the stream version reads like the requirement: "train numbers of the departures delayed by more than 5 minutes".
:::

---

# Lambdas: Methods Without a Name

```java
(a, b) -> a.length() - b.length()               // parameters -> expression
d -> d.getDelay() > 5                            // one parameter: no parentheses needed
() -> new Departure("RE 4", "Karlsruhe", 600, 0) // no parameters
(a, b) -> { int diff = a - b; return diff; }     // block with return
```

- A lambda is a short form for an anonymous method — code you can pass around like a value
- It implements a **functional interface**: an interface with exactly **one** abstract method
- **Method references** are even shorter when a lambda only calls one method: `Departure::getTrain`, `String::length`

::: source
Gosling et al. (2025, Section 15.27); Urma et al. (2019); adapted from Eckstein (2026).
:::

::: notes
Demo 4 shows the evolution: anonymous Comparator class → lambda → Comparator.comparing(String::length). Lambdas can use local variables from outside only if they are effectively final.
:::

---

# The Basic Functional Interfaces

| Interface | Method | Shape | Example |
|---|---|---|---|
| `Predicate<T>` | `boolean test(T)` | T → boolean | `d -> d.getDelay() > 5` |
| `Function<T, R>` | `R apply(T)` | T → R | `Departure::getDestination` |
| `Consumer<T>` | `void accept(T)` | T → nothing | `text -> System.out.println(text)` |
| `Supplier<T>` | `T get()` | nothing → T | `() -> new ArrayList<>()` |
| `BinaryOperator<T>` | `T apply(T, T)` | (T, T) → T | `(a, b) -> a + b` |

::: source
Oracle (n.d.); course project, module `functional` (demo 5); adapted from Eckstein (2026).
:::

::: notes
All in java.util.function. Comparator<T> (session 4: sorting) is also a functional interface. Ask: which interface does filter expect? (Predicate.) And map? (Function.)
:::

---

# Streams: A Pipeline

::: layers
- Source: `board.stream()` — a list, set or array
- Intermediate operations: `filter`, `map`, `sorted`, `distinct`, `limit` — each returns a new stream; nothing runs yet
- Terminal operation: `toList`, `count`, `sum`, `findFirst`, `collect(...)` — runs the pipeline and produces the result
:::

```java
board.stream()
     .sorted(Comparator.comparing(Departure::getDelay).reversed())
     .limit(2)
     .map(Departure::toString)
     .toList();
```

::: source
Urma et al. (2019); Oracle (n.d.); course project, module `functional` (demos 6–7).
:::

::: notes
A stream does not store data and does not change the source list. It can be used only once. Streams are lazy: without a terminal operation, nothing happens.
:::

---

# Useful Terminal Operations

| Goal | Code |
|---|---|
| A list | `.toList()` |
| Count | `.count()` |
| Sum of numbers | `.mapToInt(Departure::getDelay).sum()` |
| First match | `.findFirst()` → `Optional<Departure>` |
| Any / all match | `.anyMatch(pred)`, `.allMatch(pred)` |
| Group and count | `.collect(Collectors.groupingBy(Departure::getDestination, Collectors.counting()))` |

::: callout
`Optional` says "maybe there is no result": use `orElse(...)`, `isPresent()` or `map(...)` instead of risking `null`.
:::

::: source
Oracle (n.d.); Bloch (2018, Item 55); course project, module `functional` (demo 8).
:::

---

# Exercise: The Departure Board {.exercise}

In module `functional`, implement `DepartureBoard` — **with streams and lambdas, no loops** — until `DepartureBoardExerciseTest` is green:

- **Exercise 4** a `Predicate` for "delayed more than n minutes"
- **Exercise 5** train numbers of delayed departures
- **Exercise 6** distinct destinations, sorted
- **Exercise 7** departures by actual time (planned + delay)
- **Exercise 8** first departure to a destination, as `Optional`
- **Exercise 9** number of departures per destination

::: notes
Exercise 4 returns a lambda that captures the parameter minutes — functions as return values. Exercise 7: Comparator.comparingInt(d -> d.getMinuteOfDay() + d.getDelay()). Exercise 9: groupingBy + counting; the map values are Long. Compare with the loop version of countByDestination from session 4.
:::

---

# Wrap-up and Outlook

::: columns
**Today**

- Generics: type safety and reuse; generic classes and methods
- Bounds (`extends`) and wildcards
- Lambdas and functional interfaces
- Streams: source → intermediate → terminal
|||
**Next session: exceptions and static elements**

- What happens when things go wrong?
- Checked and unchecked exceptions, own exception types
- `static` fields and methods, factories
- Modelling a new scenario as a class model
:::

::: callout
Before next session: finish the exercises, try worksheet 6, and run **Git › Update Project**.
:::

---

# References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Eckstein, T. (2026). *Programmierung II mit Java* [Unpublished course material]. DHBW Mannheim.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Naftalin, M., & Wadler, P. (2006). *Java generics and collections*. O'Reilly.
- Oracle. (n.d.). *Package java.util.function* and *Package java.util.stream*. Java SE 25 API documentation. https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html
- Urma, R.-G., Fusco, M., & Mycroft, A. (2019). *Modern Java in action: Lambdas, streams, functional and reactive programming* (2nd ed.). Manning.
