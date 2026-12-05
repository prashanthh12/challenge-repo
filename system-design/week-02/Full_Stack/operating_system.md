# Operating Systems — Interview Preparation

## 1. Operating System

An **Operating System (OS)** is system software that manages hardware, memory, processes, files and other resources, and provides services to applications.

Examples: Windows, Linux, macOS and Android.

## 2. Processes vs Threads

- **Process:** A program in execution with its own virtual address space and resources.
- **Thread:** A unit of execution within a process. Threads in the same process share code, heap and data, but each has its own stack, registers and program counter.

| Feature | Process | Thread |
| --- | --- | --- |
| Definition | Program in execution | Unit of execution |
| Memory | Separate address space | Shares its process's address space |
| Creation | Typically slower | Typically faster |
| Context switching | Generally higher overhead | Generally lower overhead |
| Communication | IPC mechanisms | Shared memory, with synchronization |
| Failure | Generally isolated | Can affect the entire process |

```text
Process A                    Process B
+------------------------+   +------------------------+
| Shared code, heap, data|   | Shared code, heap, data|
| +--------+ +--------+  |   | +--------+ +--------+  |
| |Thread 1| |Thread 2|  |   | |Thread 1| |Thread 2|  |
| |Stack/PC| |Stack/PC|  |   | |Stack/PC| |Stack/PC|  |
| +--------+ +--------+  |   | +--------+ +--------+  |
+------------------------+   +------------------------+
```

**Example:** A video editing application can use separate threads for rendering, audio processing and user interface operations.

### Process states

- **New:** The process is being created.
- **Ready:** Waiting to be assigned CPU time.
- **Running:** Executing on the CPU.
- **Waiting/Blocked:** Waiting for an event or I/O operation.
- **Terminated:** Execution has finished.

```text
New --> Ready --> Running --> Terminated
          ^         |
          |         | I/O request
          |         v
          +------ Waiting
           I/O completion

Running --> Ready (preemption)
```

**Context switching:** Saving the execution state of one process or thread and restoring the state of another.

## 3. CPU Scheduling

CPU scheduling selects which ready process or thread should execute on the CPU next.

- **Preemptive scheduling:** The OS can interrupt a running task to schedule another.
- **Non-preemptive scheduling:** A task retains the CPU until its CPU burst finishes or it voluntarily releases the CPU.

### Scheduling algorithms

| Algorithm | Working principle | Type |
| --- | --- | --- |
| FCFS (First Come, First Served) | Execute in arrival order | Non-preemptive |
| SJF (Shortest Job First) | Select shortest CPU burst | Non-preemptive |
| SRTF (Shortest Remaining Time First) | Select shortest remaining CPU burst | Preemptive |
| Round Robin | Allocate a fixed time quantum per turn | Preemptive |
| Priority | Select highest-priority task | Either |
| Multilevel Queue | Divide tasks into separate scheduling queues | Depends on policy |

### Scheduling formulas

```text
Turnaround Time = Completion Time - Arrival Time
Waiting Time    = Turnaround Time - Burst Time
Response Time   = First Execution Time - Arrival Time
```

The waiting-time formula above assumes the standard single-CPU-burst scheduling problem without I/O waits.

### Example: FCFS vs Round Robin

Assume all processes arrive at time 0, in order P1, P2, P3, and context-switch overhead is zero.

| Process | Burst time |
| --- | ---: |
| P1 | 5 ms |
| P2 | 3 ms |
| P3 | 2 ms |

**FCFS:**

```text
|    P1    |   P2   | P3 |
0          5        8    10
```

- Average waiting time = (0 + 5 + 8) / 3 = **4.33 ms**
- Average turnaround time = (5 + 8 + 10) / 3 = **7.67 ms**

**Round Robin (time quantum = 2 ms):**

```text
| P1 | P2 | P3 | P1 | P2 | P1 |
0    2    4    6    8    9    10
```

- Average waiting time = (5 + 6 + 4) / 3 = **5.00 ms**
- Average turnaround time = (10 + 9 + 6) / 3 = **8.33 ms**

## 4. Deadlock

A **deadlock** is a situation in which a set of processes or threads are indefinitely blocked because each is waiting for a resource or event that another member of the set must release or cause.

### Example

Consider two processes, P1 and P2, and two exclusive resources, a printer and a scanner.

1. P1 acquires the printer.
2. P2 acquires the scanner.
3. P1 requests the scanner, but P2 holds it.
4. P2 requests the printer, but P1 holds it.
5. Neither can proceed or release its resource, resulting in deadlock.

```text
+------+  requests   +---------+
|  P1  | ----------> | Scanner |
+------+             +---------+
   ^                      |
   | allocated            | allocated
   |                      v
+---------+  requests  +------+
| Printer | <--------- |  P2  |
+---------+            +------+
```

### Four necessary conditions (Coffman conditions)

All four conditions must hold for deadlock to occur in the classical resource-allocation model.

| Condition | Explanation | Example |
| --- | --- | --- |
| Mutual Exclusion | At least one resource can be used by only one process at a time. | Only P1 can use the allocated printer. |
| Hold and Wait | A process holds a resource while waiting for another. | P1 holds the printer while waiting for the scanner. |
| No Preemption | A resource cannot be forcibly taken away; it must be voluntarily released. | The printer cannot be forcibly taken from P1. |
| Circular Wait | A circular chain exists where each process waits for a resource held by the next. | P1 waits for P2, and P2 waits for P1. |

**Memory trick: MHNC** — Mutual Exclusion, Hold and Wait, No Preemption, Circular Wait.

### Deadlock handling methods

| Method | Explanation |
| --- | --- |
| Prevention | Ensure at least one necessary condition cannot hold. |
| Avoidance | Grant resource requests only when the system remains in a safe state; e.g., Banker's Algorithm. |
| Detection | Allow deadlocks and detect them using resource-allocation information. |
| Recovery | Terminate or roll back processes, or preempt suitable resources. |
| Ignorance | Ignore potential deadlocks when handling costs outweigh benefits. |

### Prevention techniques

- Mutual exclusion: Make resources shareable where possible.
- Hold and wait: Require all resources to be acquired together, or release held resources before requesting more.
- No preemption: Allow suitable resources to be reclaimed safely.
- Circular wait: Enforce a consistent global resource acquisition order.

For example, if P1 and P2 must both acquire the printer before the scanner, the circular wait in the example cannot occur.

### Deadlock vs Starvation vs Livelock

| Concept | Meaning |
| --- | --- |
| Deadlock | Tasks remain blocked waiting for each other. |
| Starvation | A task waits indefinitely because others repeatedly receive resources. |
| Livelock | Tasks remain active and react to each other but make no useful progress. |

## 5. Paging

Paging is a memory management technique that divides virtual memory and physical memory into fixed-size blocks.

- **Page:** Fixed-size block of virtual memory.
- **Frame:** Fixed-size block of physical memory.
- **Page table:** Maps virtual pages to physical frames and stores access information.
- **TLB (Translation Lookaside Buffer):** Cache of recent virtual-to-physical address translations.
- **Page fault:** Exception raised when a memory access cannot proceed with the current page mapping, for example when a needed page is not resident in RAM.

```text
Virtual pages     Page table       Physical RAM
+--------+        +---------+      +---------+
| Page 0 |        |  0 -> 3 |      | Frame 0 | Page 1
| Page 1 | -----> |  1 -> 0 | ---> | Frame 1 | Free
| Page 2 |        |  2 -> 4 |      | Frame 2 | Page 3
| Page 3 |        |  3 -> 2 |      | Frame 3 | Page 0
+--------+        +---------+      | Frame 4 | Page 2
                                   +---------+
```

Pages do not need to occupy contiguous physical frames.

### Address translation example

Given a page size of 1024 bytes, a virtual address of 2500, and page 2 mapped to frame 5:

```text
Page number      = 2500 // 1024 = 2
Offset           = 2500 % 1024  = 452
Physical address = (Frame number * Page size) + Offset
                 = (5 * 1024) + 452
                 = 5572 bytes
```

Paging eliminates external fragmentation in physical frame allocation but can cause internal fragmentation.

## 6. Virtual Memory

Virtual memory is an abstraction that gives processes their own virtual address spaces independently of physical RAM allocation. With demand paging and backing storage, programs can potentially use more memory than available physical RAM, subject to system limits.

```text
Application
     |
Virtual address space
     |
MMU / TLB / Page table
     |
Physical RAM <----> Backing storage (SSD / Disk)
              OS paging
```

### Demand paging

1. The CPU accesses a virtual address.
2. Hardware checks the address translation and permissions.
3. If the page is present and accessible, execution continues.
4. If the required page is absent, a page fault occurs.
5. The OS validates the access and brings the required page into RAM, or initializes it as appropriate.
6. If necessary, another page is evicted.
7. The page table is updated and the interrupted instruction restarts.

Invalid accesses may instead cause the OS to signal or terminate the process.

### Page replacement algorithms

| Algorithm | Working principle |
| --- | --- |
| FIFO | Replaces the oldest loaded page. |
| LRU | Replaces the least recently used page. |
| Optimal | Replaces the page whose next use is farthest in the future. |
| Clock | Approximates LRU using reference bits. |

**Thrashing:** Excessive paging activity that causes the system to spend more time transferring pages than performing useful execution.

### Paging vs Virtual Memory

| Paging | Virtual Memory |
| --- | --- |
| Memory management technique | Memory management abstraction |
| Divides memory into pages and frames | Provides virtual address spaces |
| Supports non-contiguous physical allocation | Provides isolation and supports demand loading |
| Can exist without disk-backed demand paging | Often implemented using paging |

## 7. Interview-ready answer: Explain deadlock

> Deadlock is a situation in which a set of processes or threads cannot proceed because each is waiting for a resource held by another member of the set.
>
> The four necessary conditions are Mutual Exclusion, Hold and Wait, No Preemption and Circular Wait.
>
> For example, if process P1 holds a printer and waits for a scanner, while process P2 holds the scanner and waits for the printer, neither can continue. This results in deadlock.
>
> Deadlock can be prevented by ensuring at least one of the four necessary conditions cannot hold.

## 8. Interview practice questions

1. What is the difference between a process and a thread?
   - Processes have separate address spaces; threads within a process share its address space and resources.
2. What is context switching?
   - Saving one task's execution state and restoring another's.
3. What is preemptive scheduling?
   - Scheduling where the OS can interrupt a running task to assign the CPU to another.
4. What is a time quantum?
   - The maximum CPU time allocated per turn in Round Robin.
5. What is deadlock?
   - Indefinite blocking caused by dependencies among tasks waiting for each other.
6. What are the four conditions of deadlock?
   - Mutual Exclusion, Hold and Wait, No Preemption and Circular Wait.
7. How can deadlock be prevented?
   - Ensure at least one necessary condition cannot hold.
8. What is Banker's Algorithm?
   - A deadlock avoidance algorithm that checks whether granting a request preserves a safe state.
9. What is paging?
   - Dividing virtual memory into pages and physical memory into frames.
10. What is a page fault?
    - An exception caused by a memory access that cannot proceed with the current mapping.
11. What is virtual memory?
    - An abstraction providing virtual address spaces independently of physical RAM allocation.
12. What is thrashing?
    - Excessive paging activity that significantly reduces useful execution.
13. What is a TLB?
    - A cache of recent virtual-to-physical address translations.
14. What is starvation?
    - Indefinite waiting because needed resources are repeatedly denied.
15. What is concurrency vs parallelism?
    - Concurrency allows tasks to make overlapping progress; parallelism executes tasks simultaneously.

## 9. Completion checklist

- [ ] Explain processes vs threads.
- [ ] Draw the process state diagram.
- [ ] Explain preemptive and non-preemptive scheduling.
- [ ] Solve one FCFS and Round Robin problem.
- [ ] Explain deadlock and its four conditions with an example.
- [ ] Explain deadlock prevention and avoidance.
- [ ] Calculate physical addresses using paging.
- [ ] Explain virtual memory and page faults.
- [ ] Answer all 15 interview questions from memory.

**Interview priority:** Deadlock → Processes vs Threads → CPU Scheduling → Paging → Virtual Memory.
