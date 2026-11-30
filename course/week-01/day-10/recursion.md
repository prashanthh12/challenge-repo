# Basic Recursion: Base Case, Call Stack, Parameterised vs Functional

## 1. What is Recursion?

Recursion is a programming technique in which a function calls itself to solve a smaller version of the same problem until a stopping condition is reached.

Every terminating recursive solution needs:

- **Base case:** The condition that stops recursion.
- **Recursive case:** The function calls itself with a smaller or simpler input.
- **Progress toward the base case:** Each recursive call must move toward termination.

### General Syntax (Java)

```java
static void recursion(int n) {
    if (n <= 0) {
        return; // Base case
    }

    // Perform some operation
    recursion(n - 1); // Recursive case
}
```

## 2. Base Case and Recursive Case

### Example: Print N to 1

```java
static void printNumbers(int n) {
    if (n <= 0) {
        return;
    }

    System.out.println(n);
    printNumbers(n - 1);
}
```

```python
def print_numbers(n):
    if n <= 0:
        return
    print(n)
    print_numbers(n - 1)
```

**Input:** `printNumbers(3)` (Java) or `print_numbers(3)` (Python)

**Output:**

```text
3
2
1
```

- Base case: `n <= 0`
- Recursive case: `printNumbers(n - 1)`
- Each call decreases `n` by 1, eventually reaching 0.

Without a reachable base case, recursive calls may continue until the call stack overflows (`StackOverflowError` in Java, `RecursionError` in Python).

## 3. Call Stack

The call stack is a memory structure that tracks active function calls. Each call creates a **stack frame** containing its own parameters, local variables, and information about where execution should resume.

The stack follows **LIFO (Last In, First Out)**: the last function called is the first to finish.

### Example: Factorial of 3

Factorial is defined for non-negative integers:

```text
n! = n × (n - 1) × ... × 1
0! = 1
```

```java
static int factorial(int n) {
    if (n < 0) {
        throw new IllegalArgumentException("n must be non-negative");
    }
    if (n == 0) {
        return 1;
    }
    return n * factorial(n - 1);
}
```

```python
def factorial(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

### Step 1: Stack building (recursive calls)

```text
factorial(3)
  3 * factorial(2)
      2 * factorial(1)
          1 * factorial(0)
              return 1 (base case)
```

At the deepest point, the stack looks like this:

```text
       TOP
+----------------+
| factorial(0)   |  Base case
+----------------+
| factorial(1)   |  Waiting for result
+----------------+
| factorial(2)   |  Waiting for result
+----------------+
| factorial(3)   |  Waiting for result
+----------------+
      BOTTOM
```

### Step 2: Stack unwinding (returning values)

| Function call | Calculation | Return value |
|---|---|---:|
| `factorial(0)` | Base case | 1 |
| `factorial(1)` | 1 * 1 | 1 |
| `factorial(2)` | 2 * 1 | 2 |
| `factorial(3)` | 3 * 2 | 6 |

**Final result:** `6`

**Time complexity:** O(n)  
**Auxiliary space complexity:** O(n), because up to n + 1 recursive frames are active.

Java `int` factorial results overflow for n >= 13; the example is intended for small inputs.

## 4. Work Before vs After the Recursive Call

The position of an operation determines when it is executed.

### Print N to 1 (before the call)

```java
static void printDescending(int n) {
    if (n <= 0) return;
    System.out.println(n);
    printDescending(n - 1);
}
```

Output for n = 3: `3 2 1` (on separate lines).

### Print 1 to N (after the call / backtracking)

```java
static void printAscending(int n) {
    if (n <= 0) return;
    printAscending(n - 1);
    System.out.println(n);
}
```

Output for n = 3: `1 2 3` (on separate lines).

```text
printAscending(3)
  printAscending(2)
    printAscending(1)
      printAscending(0) -> return
    print 1
  print 2
print 3
```

The operation after the recursive call executes during stack unwinding. Both examples take O(n) time and O(n) auxiliary space.

## 5. Parameterised Recursion

In parameterised recursion, an additional parameter (often called an **accumulator**) carries the intermediate result into the next recursive call.

### Problem: Find the sum of the first N natural numbers

For n = 5: `5 + 4 + 3 + 2 + 1 = 15`.

All sum examples below assume n >= 0.

### Java

```java
static void sum(int n, int total) {
    if (n == 0) {
        System.out.println(total);
        return;
    }
    sum(n - 1, total + n);
}

// Call: sum(5, 0);
```

### Python

```python
def sum_parameterised(n, total):
    if n == 0:
        print(total)
        return
    sum_parameterised(n - 1, total + n)

sum_parameterised(5, 0)
```

### Dry Run

| Call | n | total |
|---|---:|---:|
| `sum(5, 0)` | 5 | 0 |
| `sum(4, 5)` | 4 | 5 |
| `sum(3, 9)` | 3 | 9 |
| `sum(2, 12)` | 2 | 12 |
| `sum(1, 14)` | 1 | 14 |
| `sum(0, 15)` | 0 | 15 |

**Output:** `15`

The result is accumulated while descending through the recursive calls. Once the base case is reached, the final result is available in the accumulator.

A parameterised function can also return a value instead of printing it:

```java
static int sumWithAccumulator(int n, int total) {
    if (n == 0) return total;
    return sumWithAccumulator(n - 1, total + n);
}
```

## 6. Functional Recursion

In this common DSA teaching pattern, the function returns the result of a smaller subproblem and combines it with the current operation to produce the final answer.

### Java

```java
static int sum(int n) {
    if (n == 0) {
        return 0;
    }
    return n + sum(n - 1);
}

// Call: System.out.println(sum(5));
```

### Python

```python
def sum_functional(n):
    if n == 0:
        return 0
    return n + sum_functional(n - 1)

print(sum_functional(5))
```

### Dry Run

```text
sum(5)
= 5 + sum(4)
= 5 + 4 + sum(3)
= 5 + 4 + 3 + sum(2)
= 5 + 4 + 3 + 2 + sum(1)
= 5 + 4 + 3 + 2 + 1 + sum(0)
= 5 + 4 + 3 + 2 + 1 + 0
= 15
```

During stack unwinding:

```text
sum(0) -> 0
sum(1) -> 1
sum(2) -> 3
sum(3) -> 6
sum(4) -> 10
sum(5) -> 15
```

**Output:** `15`

## 7. Parameterised vs Functional Recursion

| Feature | Parameterised | Functional |
|---|---|---|
| Approach | Pass intermediate answer as a parameter | Combine results returned by smaller calls |
| Sum example | `sum(n - 1, total + n)` | `n + sum(n - 1)` |
| Result calculation | During recursive descent | During stack unwinding |
| Base case | Uses accumulated result | Returns the smallest subproblem's result |
| Return type | Can be void or return a value | Returns a value in this pattern |
| Time complexity (sum) | O(n) | O(n) |
| Auxiliary space (Java/Python sum) | O(n) | O(n) |

**Note:** These are instructional patterns, not mutually exclusive formal categories. Both styles use parameters, and an accumulator-based function may return a value. The accumulator-based sum is tail-recursive (nothing remains to compute after the recursive call), but Java and standard Python do not guarantee tail-call optimization, so the stack space remains O(n).

## 8. How to Calculate Recursion Complexity

### Time Complexity

For a recursive function that makes one call with `n - 1` and performs constant work per call:

```text
T(n) = T(n - 1) + O(1)
T(0) = O(1)
```

There are n + 1 calls, each doing O(1) work, so time complexity is **O(n)**.

### Space Complexity

Auxiliary space depends on the maximum number of simultaneously active stack frames and extra memory per frame, not simply the total number of calls.

For linear recursion:

```text
Maximum recursion depth = n + 1
Extra memory per frame = O(1)
Auxiliary space = O(n)
```

| Recursive problem | Time | Auxiliary space |
|---|---|---|
| Print 1 to N | O(n) | O(n) |
| Print N to 1 | O(n) | O(n) |
| Sum of first N numbers | O(n) | O(n) |
| Factorial | O(n) | O(n) |
| Naive recursive Fibonacci | O(2^n) upper bound | O(n) |
| Recursive binary search | O(log n) | O(log n) |

These estimates use the usual constant-cost arithmetic model. Recursive Fibonacci makes two calls for most non-base cases, but the maximum active stack depth is linear.

## 9. Common Mistakes

- Missing the base case.
- Passing the same input to the recursive call, preventing progress.
- Moving away from the base case.
- Forgetting to return the recursive result when it is required.
- Choosing an incorrect base value (e.g., returning 0 for factorial).
- Confusing work done during descent with work done during unwinding.
- Ignoring stack memory when calculating auxiliary space.
- Using deep recursion when a simple iterative solution is safer.

## 10. Practice Problems

Solve each problem using Java and Python. Identify the base case, recursive case, dry run, time complexity and auxiliary space complexity.

- [ ] Print a name N times.
- [ ] Print 1 to N using recursion.
- [ ] Print N to 1 using recursion.
- [ ] Sum of first N natural numbers using both approaches.
- [ ] Factorial of N using both approaches.
- [ ] Sum of digits of a non-negative integer.
- [ ] Reverse an array using recursion.
- [ ] Check whether a string is a palindrome using recursion.
- [ ] Find the Nth Fibonacci number using recursion.

## 11. Quick Revision

- **Recursion:** A function calls itself to solve smaller subproblems.
- **Base case:** Stops the recursive calls.
- **Recursive case:** Reduces the problem toward the base case.
- **Call stack:** Stores active function calls in LIFO order.
- **Stack unwinding:** Function calls finish and return to their callers.
- **Parameterised recursion:** Passes the intermediate answer through an accumulator.
- **Functional recursion:** Combines values returned by smaller recursive calls.
- **Linear recursion:** Usually O(n) time and O(n) auxiliary space when each call performs constant work.

> Before writing a recursive solution, ask: What is the smallest problem I can solve directly? How do I reduce the current problem? What should each call return or accumulate?
