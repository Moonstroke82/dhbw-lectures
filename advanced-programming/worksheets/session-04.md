---
course: Advanced Programming in Java
session: 4
title: Collections, Control Structures and Operators
subtitle: Practice tasks for choosing and using collections, loops, switch and logical operators
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

This worksheet lets you practise the concepts of session 4 on your own. All tasks can be done on paper; check your answers afterwards in IntelliJ. The programming exercises of the session (`TrainConsist`, `StationDirectory`, `DispatchRules`) are in the course project and are not repeated here. The terms follow the session slides, which are based on the Java Tutorials (Oracle, n.d.), the Java Language Specification (Gosling et al., 2025) and Bloch (2018).

## Choose the collection

Choose an interface **and** an implementation for each case and give one reason.

1. The stops of a journey, in the order the train calls at them
2. The platforms where a train has ever departed (each only once, sorted by number)
3. Seat number → passenger name for one wagon
4. Passengers waiting at the ticket counter
5. Train numbers that are cancelled today (only "is it cancelled?" matters)

::: answer lines=6
:::

::: solution
1. `List` / `ArrayList` — order and positions matter; a train may call at a station twice (duplicates).
2. `Set` / `TreeSet` — no duplicates, sorted.
3. `Map` / `HashMap` (or `TreeMap` if sorted output is needed) — look-up by a unique key.
4. `Queue` / `ArrayDeque` — first come, first served.
5. `Set` / `HashSet` — fast `contains` check, no duplicates, order irrelevant.
:::

## Predict the state

What is printed? Explain each line.

```java
List<String> l = new ArrayList<>(List.of("A", "B", "C", "B"));
l.add(1, "X");
l.remove("B");
System.out.println(l + " " + l.indexOf("B") + " " + l.size());

Map<String, Integer> delays = new HashMap<>();
delays.put("RE 4", 3);
delays.put("RE 4", 5);
delays.put("S 1", 0);
System.out.println(delays.get("RE 4") + " " + delays.size() + " " + delays.get("RB 1"));
```

::: answer lines=5
:::

::: solution
- `[A, X, C, B] 3 4` — `add(1, "X")` inserts at index 1 and shifts the rest; `remove("B")` removes only the **first** "B"; the remaining "B" is now at index 3; four elements.
- `5 2 null` — the second `put` with the same key replaces the value; two keys; a missing key gives `null`.
:::

## Loops by hand

What are the values of `x` and `c` after the loops? Trace the loops step by step.

```java
int x = 0;
for (int i = 0; i <= 5; i += 2) {
    x += i;
}

int n = 10, c = 0;
while (n > 1) {
    n /= 2;
    c++;
}
```

::: answer lines=4
:::

::: solution
- `x = 6`: `i` takes the values 0, 2, 4 (6 is not ≤ 5): 0 + 2 + 4.
- `c = 3`: `n` goes 10 → 5 → 2 → 1 (integer division), three runs; then `n > 1` is false.
:::

## From `if` to `switch`

Rewrite this method with a `switch` **expression**. Which problem of the classic `switch` statement does the expression avoid?

```java
String platformSide(int platform) {
    if (platform == 1 || platform == 2) {
        return "east";
    } else if (platform == 3 || platform == 4) {
        return "west";
    } else {
        return "unknown";
    }
}
```

::: answer lines=7
:::

::: solution
```java
String platformSide(int platform) {
    return switch (platform) {
        case 1, 2 -> "east";
        case 3, 4 -> "west";
        default -> "unknown";
    };
}
```
The arrow form has no fall-through: no `break` can be forgotten, and the compiler checks that every case gives a value.
:::

## Operators and short-circuit

1. With `boolean t = true, f = false;` — what is the value of each expression?
   (a) `t || f && f` (b) `(t || f) && f` (c) `!t ^ f` (d) `f && t | t`
2. Why does this line never throw a `NullPointerException`, and what would change with `&`?
   `if (delays != null && !delays.isEmpty()) { … }`

::: answer lines=6
:::

::: solution
1. (a) `true` — `&&` binds stronger than `||`: `t || (f && f)`. (b) `false`. (c) `false` — `!t` is false, `false ^ false` is false. (d) `false` — `|` binds stronger than `&&`: `f && (t | t)`, and `&&` stops at `f`.
2. `&&` evaluates the right side only if the left side is `true`; if `delays` is `null`, `isEmpty()` is never called. With `&` both sides are always evaluated, so `delays.isEmpty()` would throw a `NullPointerException` for `null`.
:::

## Optional challenge: departures per hour {.optional}

You get a `List<String>` of departure times like `"07:12"`, `"07:45"`, `"08:03"`. Describe (in code or in words) how you build a sorted overview "hour → number of departures", e.g. `07 → 2, 08 → 1`. Which collection do you use, and which loop?

::: answer lines=7
:::

::: solution
```java
Map<String, Integer> perHour = new TreeMap<>();   // TreeMap: sorted by hour
for (String time : departures) {
    String hour = time.substring(0, 2);
    perHour.put(hour, perHour.getOrDefault(hour, 0) + 1);
}
```
A `TreeMap` gives the sorted output; an enhanced for loop visits every departure once; `getOrDefault` handles the first departure of an hour. (`merge(hour, 1, Integer::sum)` is a shorter alternative.)
:::

## Exam-style task

At the computer in the exam you get this method and the question: *"The test `removesPunctualTrains` fails with a `ConcurrentModificationException`. Fix the method and explain the cause."*

```java
public void removePunctual(List<Integer> delays) {
    for (Integer d : delays) {
        if (d <= 5) {
            delays.remove(d);
        }
    }
}
```

::: answer lines=7
:::

::: solution
Cause: the enhanced for loop uses an iterator internally; removing an element directly from the list while that iterator is running changes the list "behind its back", and the next step of the iterator detects this and throws a `ConcurrentModificationException`.
Fix, e.g.:
```java
Iterator<Integer> it = delays.iterator();
while (it.hasNext()) {
    if (it.next() <= 5) {
        it.remove();          // remove through the iterator
    }
}
```
or `delays.removeIf(d -> d <= 5);` (lambda, session 6).
Marking hint: the cause must mention the iterator of the for-each loop; any correct fix counts. A loop over indices that counts upwards and removes is a typical wrong fix (it skips elements).
:::

## References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Oracle. (n.d.). *Collections*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/collections/index.html
