---
course: Advanced Programming in Java
session: 7
title: Exceptions and Static Elements
subtitle: Practice tasks for exception handling, own exceptions, static members and modelling
program: DHBW · Business Information Systems (Application Management) · Semester 2
---

This worksheet lets you practise the concepts of session 7 on your own. All tasks can be done on paper; check your answers afterwards in IntelliJ. The programming exercises of the session (`TicketMachine`, `PlatformParser`, `TicketIds`, `Ticket`) are in the course project and are not repeated here. The terms follow the session slides, which are based on Bloch (2018), the Java Language Specification (Gosling et al., 2025) and the Java Tutorials (Oracle, n.d.).

## Checked or unchecked?

For each situation, would you use a checked or an unchecked exception? Give a reason and, if one fits, a class from the library.

1. The timetable file does not exist.
2. A method receives `null` as the train number although that is never allowed.
3. A passenger wants to reserve a seat that is already reserved.
4. `positionOf` is called with a position of −3.
5. The connection to the central reservation server times out.

::: answer lines=5
:::

::: solution
1. Checked — the caller can react (other file, message to the user): `FileNotFoundException` / `IOException`.
2. Unchecked — a programming error in the caller: `NullPointerException` (e.g. via `Objects.requireNonNull`) or `IllegalArgumentException`.
3. Checked, an own type such as `SeatAlreadyReservedException` — an expected business situation; the caller can offer another seat.
4. Unchecked — invalid argument: `IllegalArgumentException` (or `IndexOutOfBoundsException`).
5. Checked — expected in distributed systems, the caller can retry or work offline: e.g. `IOException` / `java.net.SocketTimeoutException`.
:::

## Follow the flow

What does `step(1) + " " + step(0)` return? And what does `f()` print and return?

```java
static String step(int x) {
    StringBuilder s = new StringBuilder();
    try {
        s.append("A");
        if (x == 0) throw new IllegalStateException("zero");
        s.append("B");
    } catch (IllegalStateException e) {
        s.append("C");
    } finally {
        s.append("D");
    }
    s.append("E");
    return s.toString();
}

static int f() {
    try { return 1; } finally { System.out.println("finally runs"); }
}
```

::: answer lines=5
:::

::: solution
`"ABDE ACDE"`. Without exception: A, B, then `finally` (D), then E. With exception: A, the throw skips B, `catch` appends C, `finally` D, then E (the exception was handled, so the method continues).
`f()` prints `finally runs` and returns `1`: `finally` runs even when the `try` block returns.
:::

## Find the compiler errors

Why does each of these classes not compile? Fix each one.

```java
class E1 { void m() { try { new FileReader("x"); } catch (Exception e) { } catch (IOException e) { } } }
class E2 { void m() { new FileReader("x"); } }
class E3 { int count; static int total() { return count; } }
```

::: answer lines=6
:::

::: solution
- E1: "exception IOException has already been caught" — `catch (Exception e)` already catches every `IOException`, so the second block is unreachable. Fix: catch the more specific type first (and do not leave catch blocks empty).
- E2: "unreported exception FileNotFoundException; must be caught or declared to be thrown" — it is a checked exception. Fix: `void m() throws FileNotFoundException` or a `try`/`catch`.
- E3: "non-static variable count cannot be referenced from a static context" — a static method has no object, so there is no `count`. Fix: make `total()` an instance method, or make `count` static if it really is one value for the whole class.
:::

## Static or instance?

```java
class Counter {
    static int total;
    int mine;
    Counter() { total++; mine++; }
}
Counter c1 = new Counter();
Counter c2 = new Counter();
Counter c3 = new Counter();
```

1. What are the values of `Counter.total`, `c3.mine` and `c1.total`?
2. For each field, decide static or instance: the maximum speed allowed on the network; the number of a train; the number of trains created so far; the conversion factor km/h → m/s; the current delay of a train.

::: answer lines=5
:::

::: solution
1. `3`, `1`, `3` — `total` exists once and is shared (`c1.total` reads the same static field — legal, but misleading style: write `Counter.total`); every object has its own `mine`.
2. Static constant: maximum network speed, conversion factor (`static final`). Static (shared, mutable): number of trains created. Instance: train number, current delay.
:::

## Write an own exception

Write a checked exception `SeatAlreadyReservedException` that stores the seat number and produces the message `"Seat 63 is already reserved"`. Then write the signature of a method `reserve` in a class `Wagon` that can throw it, and a call that catches it and prints the message.

::: answer lines=10
:::

::: solution
```java
public class SeatAlreadyReservedException extends Exception {
    private final int seat;

    public SeatAlreadyReservedException(int seat) {
        super("Seat " + seat + " is already reserved");
        this.seat = seat;
    }

    public int getSeat() { return seat; }
}

// in Wagon
public void reserve(int seat, String passenger) throws SeatAlreadyReservedException { … }

// caller
try {
    wagon.reserve(63, "Aylin");
} catch (SeatAlreadyReservedException e) {
    System.out.println(e.getMessage());
}
```
:::

## Optional challenge: try-with-resources {.optional}

Rewrite the method with try-with-resources. Which problem does the original have if `readLine()` throws an exception?

```java
List<String> read(Reader source) throws IOException {
    BufferedReader reader = new BufferedReader(source);
    List<String> lines = new ArrayList<>();
    String line;
    while ((line = reader.readLine()) != null) {
        lines.add(line);
    }
    reader.close();
    return lines;
}
```

::: answer lines=8
:::

::: solution
If `readLine()` throws, `reader.close()` is never reached: the file (or connection) stays open — a resource leak.
```java
List<String> read(Reader source) throws IOException {
    List<String> lines = new ArrayList<>();
    try (BufferedReader reader = new BufferedReader(source)) {
        String line;
        while ((line = reader.readLine()) != null) {
            lines.add(line);
        }
    }
    return lines;
}
```
The reader is closed automatically at the end of the `try` block, also when an exception occurs.
:::

## Exam-style task

Code review in the oral exam: *"What is wrong with this method? Name three problems and show a better version."*

```java
public int loadDelay(String trainNumber) {
    try {
        String line = server.request("delay/" + trainNumber);
        return Integer.parseInt(line);
    } catch (Exception e) {
        e.printStackTrace();
    }
    return 0;
}
```

::: answer lines=8
:::

::: solution
Problems: (1) `catch (Exception e)` catches everything, also programming errors like a `NullPointerException`. (2) The exception is swallowed: `printStackTrace()` only writes to the console, the program continues. (3) Returning `0` hides the error — "no delay" and "we do not know" look the same to the caller, who may show wrong information to passengers.
Better, e.g.:
```java
public OptionalInt loadDelay(String trainNumber) throws IOException {
    String line = server.request("delay/" + trainNumber);   // IOException goes to the caller
    try {
        return OptionalInt.of(Integer.parseInt(line.trim()));
    } catch (NumberFormatException e) {
        throw new IllegalStateException("Invalid answer from server: " + line, e);
    }
}
```
or an own checked `DelayUnavailableException`. Marking hint: catching too broadly, swallowing, and the misleading default value; any fix that catches specifically, keeps the cause and makes "unknown" visible to the caller counts.
:::

## References {.references}

- Bloch, J. (2018). *Effective Java* (3rd ed.). Addison-Wesley.
- Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., & Bierman, G. (2025). *The Java language specification: Java SE 25 edition*. Oracle. https://docs.oracle.com/javase/specs/jls/se25/html/index.html
- Oracle. (n.d.). *Exceptions*. The Java Tutorials. https://docs.oracle.com/javase/tutorial/essential/exceptions/index.html
