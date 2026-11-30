---
course: Advanced Programming in Java
session: 6
title: Generics and Functional Programming
subtitle: Practice tasks for type parameters, lambdas, functional interfaces and streams
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

This worksheet lets you practise the concepts of session 6 on your own. All tasks can be done on paper; check your answers afterwards in IntelliJ. The programming exercises of the session (`Waitlist`, `Statistics`, `DepartureBoard`) are in the course project and are not repeated here. The terms follow the session slides, which are based on Bloch (2018), Naftalin and Wadler (2006) and Urma et al. (2019).

## Does it compile?

`Pair<A, B>` is the generic class from the session (constructor `Pair(A first, B second)`). For each line: does it compile? If not, why not?

```java
List<int> a = new ArrayList<>();                          // (a)
Pair<String, Integer> p = new Pair<>("RE 4", 3);          // (b)
Pair<String, Integer> q = new Pair<>(3, "RE 4");          // (c)
List<Number> n = new ArrayList<Integer>();                // (d)
List<? extends Number> m = new ArrayList<Integer>();      // (e)
Object o = (String s) -> s.length();                      // (f)
```

::: answer lines=6
:::

::: solution
- (a) No — type arguments must be reference types: `List<Integer>`.
- (b) Yes — the diamond infers `<String, Integer>`; `3` is autoboxed to `Integer`.
- (c) No — the arguments are in the wrong order for `<String, Integer>`.
- (d) No — a `List<Integer>` is **not** a `List<Number>` (otherwise you could add a `Double` to a list of Integers).
- (e) Yes — `? extends Number` accepts a list of any Number subtype (read-only use).
- (f) No — a lambda needs a functional interface as target type, e.g. `Function<String, Integer>`; `Object` is not one.
:::

## Write a generic method

Write a static generic method `last` that returns the last element of any list, or a given fallback if the list is empty. Show two calls with different types.

::: answer lines=8
:::

::: solution
```java
public static <T> T last(List<T> items, T fallback) {
    return items.isEmpty() ? fallback : items.get(items.size() - 1);
}

String stop = last(List.of("Mannheim Hbf", "Heidelberg Hbf"), "none");   // "Heidelberg Hbf"
Integer delay = last(List.<Integer>of(), 0);                               // 0
```
The `<T>` before the return type declares the type parameter; the compiler infers `T` from the arguments.
:::

## Which functional interface?

For each lambda, name a matching interface from `java.util.function` and the type parameters.

1. `d -> d.getDelay() > 5` (d is a `Departure`)
2. `d -> d.getDestination()`
3. `() -> new ArrayList<String>()`
4. `text -> System.out.println(text)`
5. `(a, b) -> a + b` (a and b are `Integer`)

::: answer lines=5
:::

::: solution
1. `Predicate<Departure>` 2. `Function<Departure, String>` (or as method reference `Departure::getDestination`) 3. `Supplier<List<String>>` 4. `Consumer<String>` (or `System.out::println`) 5. `BinaryOperator<Integer>` (or `BiFunction<Integer, Integer, Integer>`)
:::

## From loop to stream

Rewrite the method with a stream — no loop, no changing variable.

```java
public List<String> longDistanceDestinations(List<Departure> board) {
    List<String> result = new ArrayList<>();
    for (Departure d : board) {
        if (d.isLongDistance() && !result.contains(d.getDestination())) {
            result.add(d.getDestination());
        }
    }
    Collections.sort(result);
    return result;
}
```

::: answer lines=7
:::

::: solution
```java
public List<String> longDistanceDestinations(List<Departure> board) {
    return board.stream()
            .filter(Departure::isLongDistance)
            .map(Departure::getDestination)
            .distinct()
            .sorted()
            .toList();
}
```
`filter` replaces the `if`, `distinct` the `contains` check, `sorted` the `Collections.sort`.
:::

## Predict the output

```java
List<String> t = List.of("RE 4", "S 1", "ICE 75", "S 2", "RE 4", "IC 2023");

t.stream().filter(s -> s.startsWith("S")).map(String::length).toList();       // (a)
t.stream().distinct().count();                                                  // (b)
t.stream().map(s -> s.split(" ")[0]).distinct().sorted()
          .collect(Collectors.joining(","));                                    // (c)
Stream.of(4, 0, 12, 7).filter(d -> d > 3).mapToInt(Integer::intValue).sum();  // (d)
t.stream().anyMatch(s -> s.contains("ICE"));                                    // (e)
t.stream().allMatch(s -> s.length() > 3);                                       // (f)
```

::: answer lines=6
:::

::: solution
(a) `[3, 3]` — "S 1" and "S 2" have 3 characters. (b) `5` — "RE 4" occurs twice. (c) `IC,ICE,RE,S` — the categories, distinct and sorted alphabetically ("IC" before "ICE"). (d) `23` — 4 + 12 + 7. (e) `true`. (f) `false` — "S 1" has only 3 characters.
:::

## Optional challenge: sort by two criteria {.optional}

Sort the departures of the board by destination (A–Z) and, for the same destination, by delay (largest first). Write the `Comparator` with `Comparator.comparing(...)` and `thenComparing(...)`.

::: answer lines=4
:::

::: solution
```java
board.stream()
     .sorted(Comparator.comparing(Departure::getDestination)
             .thenComparing(Comparator.comparing(Departure::getDelay).reversed()))
     .toList();
```
(`thenComparing(Departure::getDelay, Comparator.reverseOrder())` is an equivalent form.)
:::

## Exam-style task

At the computer in the exam: *"Explain this pipeline to your group step by step, then change it so that it returns the trains (not the count) as a list."*

```java
long n = board.stream()
        .filter(d -> d.getDelay() > 5)
        .filter(Departure::isLongDistance)
        .count();
```

::: answer lines=7
:::

::: solution
`board.stream()` creates a stream from the list (the source). The first `filter` keeps the departures delayed by more than 5 minutes; the lambda is a `Predicate<Departure>`. The second `filter` keeps only long-distance trains; `Departure::isLongDistance` is a method reference used as a predicate. `count()` is the terminal operation: only now is the pipeline executed, and it returns the number of remaining elements as `long`.
Changed version:
```java
List<String> trains = board.stream()
        .filter(d -> d.getDelay() > 5)
        .filter(Departure::isLongDistance)
        .map(Departure::getTrain)
        .toList();
```
Marking hint: source, intermediate and terminal operations named correctly; the role of the lambda / method reference as predicate; `map` + `toList` instead of `count`.
:::

## References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Naftalin, M., & Wadler, P. (2006). *Java generics and collections*. O'Reilly.
- Urma, R.-G., Fusco, M., & Mycroft, A. (2019). *Modern Java in action: Lambdas, streams, functional and reactive programming* (2nd ed.). Manning.
