---
course: Advanced Programming in Java
session: 4
title: Collections, Control Structures and Operators
subtitle: Arrays and the Collections Framework · List, Set, Map, Queue · switch expressions · loops · logical operators
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

# Collections, Control Structures and Operators {.title}

::: notes
Time plan for today (3 h): recap 10 min · collections (input + demos) 40 min · collections exercises 35 min · break 10 min · control structures 25 min · operators 15 min · exercises 3–6 30 min · wrap-up 5 min · ~10 min buffer.
Most of control structures and operators is repetition from W4WI_103: keep the input short and focus on switch expressions, pattern switch and short-circuit evaluation. Git › Update Project first (modules collections and controlflow).
:::

---

# Today's Agenda

1. Recap: interfaces and abstract classes
2. From arrays to collections
3. `List`, `Set`, `Map` and `Queue` — and how to choose
4. Control structures: `if`, `switch` expressions, loops
5. Logical operators and short-circuit evaluation
6. Exercises: a train consist, a station directory, dispatch rules

::: notes
Time and format guide (not shown to students):
0:00 Recap (pairs) · 0:10 Collections (input + demos 1–6) · 0:50 Exercises 1–2 · 1:25 Break · 1:35 Control structures (input + demos 7–10) · 2:00 Operators (demo 11) · 2:15 Exercises 3–6 · 2:45 Wrap-up · ~10 min buffer.
:::

---

# Recap: Interface or Abstract Class?

::: columns
**Choose and justify**

1. Everything that can be shown on a departure board
2. A base for all wagons with a number and a shared brake rule
3. The ability to be cleaned in the depot
|||
**Rules check**

- Can an interface have a constructor?
- Can a class implement two interfaces?
- Can a class extend two abstract classes?
:::

::: notes
Answers: 1 interface (role of unrelated classes), 2 abstract class (shared state and code), 3 interface (ability). No constructor in interfaces; yes, several interfaces; no, one superclass only.
:::

---

# Collections {.section}

---

# From Arrays to Collections

::: columns
**Array**

```java
String[] wagons = new String[3];
wagons[0] = "Locomotive";
wagons.length;          // 3, fixed
```

- Fixed length, set at creation
- Primitive types allowed: `int[]`
- No methods for searching, inserting, removing
|||
**Collection**

```java
List<String> wagons = new ArrayList<>();
wagons.add("Locomotive");
wagons.size();          // grows as needed
```

- Dynamic size
- Only objects: `List<Integer>`, not `List<int>`
- Many ready-made operations
:::

::: callout
`List<String>` reads "a list of Strings". The type in angle brackets — generics — is the topic of session 6.
:::

::: source
Oracle (n.d.-a); adapted from Eckstein (2026).
:::

::: notes
Demo 1 and 2 in CollectionsDemoTest. Autoboxing: int values are automatically wrapped into Integer objects when added to a List<Integer> (wrapper classes, session 1).
:::

---

# The Collections Framework

```text
         Collection                         Map
      ┌──────┼──────────┐              (key → value)
     List   Set       Queue           ┌──────┴──────┐
      │      │          │          HashMap       TreeMap
  ArrayList  HashSet    ArrayDeque  LinkedHashMap
  LinkedList TreeSet    LinkedList
             LinkedHashSet
```

- **Interfaces** describe the behaviour: `List`, `Set`, `Queue`, `Map`
- **Classes** implement it in different ways: `ArrayList`, `HashSet`, `TreeMap`, …
- Declare variables with the interface: `List<String> stops = new ArrayList<>();`

::: source
Oracle (n.d.-a); Naftalin & Wadler (2006); adapted from Eckstein (2026).
:::

::: notes
This is session 3 in action: program against the interface, choose the implementation in one place. Map is not a Collection (it has key–value pairs), but belongs to the framework. "Which interfaces does the Collections Framework have and how do they differ?" was a popular exam question in the previous course.
:::

---

# List, Set, Map, Queue

| Interface | Order | Duplicates | Access | Typical implementation | Railway example |
|---|---|---|---|---|---|
| `List` | insertion order, index | yes | by index | `ArrayList` | stops of a journey |
| `Set` | depends on class | no | contains? | `HashSet`, `TreeSet` (sorted), `LinkedHashSet` | distinct destinations |
| `Map` | depends on class | unique keys | by key | `HashMap`, `TreeMap` (sorted) | station code → name |
| `Queue` | first in, first out | yes | head only | `ArrayDeque` | passengers waiting to board |

::: source
Oracle (n.d.-a); course project, module `collections` (demos 2–5).
:::

::: notes
Choosing questions: Do I need positions? → List. Must elements be unique? → Set. Do I look things up by a key? → Map. Do I process in arrival order? → Queue. HashSet/HashMap give no order guarantee; Tree* sort; Linked* keep insertion order. Demos 3–5.
:::

---

# Working with Lists and Maps

::: columns
**List**

```java
stops.add("Weinheim");
stops.add(1, "Ladenburg");
stops.get(0);
stops.indexOf("Weinheim");
stops.remove("Weinheim");
stops.contains("Mannheim Hbf");
```
|||
**Map**

```java
stations.put("RM", "Mannheim Hbf");
stations.get("RM");
stations.getOrDefault("XX", "unknown");
stations.containsKey("RH");
for (var e : stations.entrySet()) {
    e.getKey(); e.getValue();
}
```
:::

::: callout
`get` on a missing key returns `null` — `getOrDefault` avoids a `NullPointerException` later.
:::

::: source
Oracle (n.d.-a); course project, module `collections` (demos 2 and 4).
:::

::: notes
Point out that put with an existing key replaces the value — maps have unique keys. var in the for loop: the compiler infers Map.Entry<String, String>.
:::

---

# Pitfalls {.optional}

::: cards
### Unmodifiable lists
`List.of(…)` and `Collections.unmodifiableList(…)` throw `UnsupportedOperationException` on `add`.

### Removing while iterating
Removing from a list inside a for-each loop throws `ConcurrentModificationException`. Use the `Iterator` or `removeIf`.

### Handing out internal lists
Returning your private list lets callers change your object. Return an unmodifiable view or a copy.
:::

::: source
Bloch (2018, Item 50); course project, module `collections` (demo 6).
:::

::: notes
The third pitfall connects to encapsulation (session 3) and is exactly exercise 1d. removeIf with a lambda comes in session 6.
:::

---

# Exercise: Train Consist and Station Directory {.exercise}

In module `collections`, make `CollectionsExerciseTest` green:

1. `TrainConsist` — the wagons of a train in a **List**: couple at the end and at the front, uncouple, position from 1, and a wagon list that **cannot be changed from outside**
2. `StationDirectory` — codes and names in a **Map**: look up with a default, codes in alphabetical order, distinct destinations in order of first appearance, number of departures per destination

::: callout
For each method: which interface and which implementation fit — and why?
:::

::: notes
Discussion points: positionOf = indexOf + 1 with −1 for "not found"; wagons() must not return the field itself (encapsulation); sortedCodes via TreeMap/TreeSet or Collections.sort; distinctDestinations needs LinkedHashSet (HashSet loses the order — test fails); countByDestination with getOrDefault(…, 0) + 1.
:::

---

# Control Structures {.section}

---

# Conditions and `switch`

::: columns
**`if` and ternary**

```java
if (delay <= 5) {
    status = "on time";
} else if (delay <= 15) {
    status = "slightly late";
} else {
    status = "late";
}

String s = delay > 5 ? "delayed" : "ok";
```
|||
**`switch` expression (Java 14+)**

```java
String category = switch (prefix) {
    case "ICE", "IC" -> "long-distance";
    case "RE", "RB", "S" -> "regional";
    default -> "unknown";
};
```

- No fall-through, no `break`
- Returns a value
:::

::: source
Gosling et al. (2025, Sections 14.11 and 15.28); adapted from Eckstein (2026).
:::

::: notes
Demo 8 shows the classic switch statement with break and fall-through next to the expression: forgetting break is a classic bug. Prefer switch expressions in new code.
:::

---

# Pattern Matching in `switch` {.optional}

```java
String text = switch (value) {            // value is an Object
    case Integer i when i > 10 -> "large number " + i;
    case Integer i            -> "number " + i;
    case String s             -> "text " + s;
    default                   -> "something else";
};
```

- Since Java 21, `case` labels can test the **type** and bind a variable — like `instanceof` patterns (session 2)
- `when` adds a condition (guard)
- Order matters: more specific cases first

::: source
Gosling et al. (2025, Section 14.11.1); Oracle (n.d.-b).
:::

::: notes
Demo 9. This becomes really useful with sealed interfaces and records (session 8). Not exam-relevant beyond recognising it.
:::

---

# Loops

| Loop | Use when … | Example |
|---|---|---|
| counting `for` | you need the index | every second wagon |
| for-each | you need every element | sum of all seats |
| `while` | the number of runs is unknown, maybe zero | wait until the track is free |
| `do … while` | the body must run at least once | ask until the input is valid |

::: callout
`break` leaves the loop, `continue` jumps to the next run. Watch the condition: off-by-one errors (`<` vs. `<=`) and endless loops.
:::

::: source
Gosling et al. (2025, Sections 14.12–14.16); adapted from Eckstein (2026).
:::

::: notes
Demo 10. Ask: which loop for the countdown exercise? (while — or for, both fine; the exercise asks for while to practise it.)
:::

---

# Logical Operators

::: cards
### AND: `a && b`
True if both are true. Short-circuit: if `a` is false, `b` is not evaluated.

### OR: `a || b`
True if at least one is true. Short-circuit: if `a` is true, `b` is not evaluated.

### NOT and XOR: `!a`, `a ^ b`
`!a` inverts. `a ^ b` is true if exactly one of them is true.

### Without short-circuit: `a & b`, `a | b`
Same results as `&&` and `||`, but both sides are always evaluated.
:::

```java
if (train != null && train.isDelayed()) { … }   // safe: right side only runs if train is not null
```

::: source
Gosling et al. (2025, Sections 15.22–15.24); adapted from Eckstein (2026).
:::

::: notes
Demo 11. Short-circuit is not just speed: it makes null checks like the one on the slide possible. With & the right side would run and throw a NullPointerException. Precedence: ! before & before ^ before | before && before ||; use parentheses for readability.
:::

---

# Exercise: Dispatch Rules {.exercise}

In module `controlflow`, make `DispatchRulesExerciseTest` green:

- **Exercise 3** `maxDelay` — the largest delay in a list, with a `for` loop
- **Exercise 4** `countdown` — from a number down to 0, with a `while` loop
- **Exercise 5** `category` — the category of a train prefix, with a `switch` **expression**
- **Exercise 6** `orderReplacementBus` and `validClassChoice` — with `&&`, `!` and `^`

::: notes
Exercise 3: start max at 0, which also covers the empty list (alternative: Integer.MIN_VALUE plus special case). Exercise 6b: XOR, or firstClass != secondClass. Fast students: worksheet 4.
:::

---

# Wrap-up and Outlook

::: columns
**Today**

- Arrays vs. collections
- `List`, `Set`, `Map`, `Queue` — choose by order, duplicates and access
- Declare with the interface, create with the class
- `switch` expressions, loops, logical operators and short-circuit
|||
**Next session: overloading and overriding, associations, enums**

- Same name, different parameters — or a replaced method?
- Relationships between classes: a train **has** wagons
- Enums: a fixed set of values, e.g. train categories
:::

::: callout
Before next session: finish the exercises, try worksheet 4, and run **Git › Update Project**.
:::

---

# References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Eckstein, T. (2026). *Programmierung II mit Java* [Unpublished course material]. DHBW Mannheim.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Naftalin, M., & Wadler, P. (2006). *Java generics and collections*. O'Reilly.
- Oracle. (n.d.-a). *Collections*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/collections/index.html
- Oracle. (n.d.-b). *Pattern matching for switch*. Java SE documentation. https://docs.oracle.com/en/java/javase/21/language/pattern-matching-switch.html
