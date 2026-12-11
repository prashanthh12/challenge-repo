# Operating System Fundamentals

## 1. Operating System (OS)

An operating system is system software that acts as an intermediary between applications and hardware. It manages CPU, memory, storage, processes, and input/output devices.

Examples: Windows, Linux, macOS, Android.

## 2. Processes vs Threads

A **process** is a program currently in execution. A **thread** is a unit of execution within a process.

| Feature | Process | Thread |
|---|---|---|
| Memory | Separate address space | Shares process memory |
| Creation | Higher overhead | Lower overhead |
| Communication | IPC mechanisms | Shared memory |
| Context switching | Generally slower | Generally faster |
| Isolation | Higher | Lower |
| Resources | Own resources | Shares process resources |
| Stack | Contains thread stacks | Own stack |

Example: A browser can use multiple processes for isolation and multiple threads for rendering, networking, and other tasks.

## 3. Process Life Cycle

```text
                 Scheduler
                     |
                     v
 New -----> Ready -----> Running -----> Terminated
              ^             |
              |             |
              |             v
              +---------- Waiting
                       (I/O completion)

 Running -----> Ready (Preemption)
```

- **New:** Process is being created.
- **Ready:** Waiting for CPU allocation.
- **Running:** Currently executing.
- **Waiting:** Waiting for I/O or an event.
- **Terminated:** Execution completed.

## 4. CPU Scheduling

CPU scheduling determines which ready process or thread executes next.

| Algorithm | Working | Limitation |
|---|---|---|
| FCFS | First come, first served | Long waiting time |
| SJF | Shortest job first | Starvation |
| Round Robin | Fixed time quantum | Context-switch overhead |
| Priority | Highest priority first | Starvation |
| SRTF | Shortest remaining time first | Requires time estimation |

**Important concepts:**

- Preemptive: OS can interrupt a running task.
- Non-preemptive: Task runs until completion or blocking.
- Context switch: Saving one task's execution state and restoring another.
- Starvation: A task waits indefinitely for resources.
- Aging: Gradually increasing priority to prevent starvation.

## 5. Memory Management

The OS allocates, tracks, protects, and releases memory.

```text
+--------------------------------------+
|              Process                 |
|                                      |
|   Thread 1           Thread 2        |
|   Own Stack          Own Stack       |
|                                      |
|   Shared Code, Data and Heap         |
+------------------+-------------------+
                   |
             Virtual Address
                   |
                   v
          +------------------+
          | MMU / Page Table |
          +--------+---------+
                   |
            Physical Address
                   |
                   v
          +------------------+
          |   Physical RAM   |
          +------------------+
                   ^
                   |
             OS Page Handling
                   |
          +------------------+
          | SSD / Swap Space |
          +------------------+
```

| Concept | Description |
|---|---|
| Stack | Function calls and local variables |
| Heap | Dynamically allocated memory |
| Paging | Divides virtual memory into fixed-size pages |
| Segmentation | Divides memory into logical, variable-size segments |
| Virtual memory | Provides an abstract virtual address space |
| Page fault | Occurs when a page access requires OS intervention |
| Thrashing | Excessive paging reduces performance |
| Memory leak | Unneeded allocated memory is not released |

## 6. Important Interview Questions

1. What is the difference between a process and a thread?
2. What happens during a context switch?
3. What is preemptive scheduling?
4. How does Round Robin scheduling work?
5. What is virtual memory?
6. What happens during a page fault?
7. What is the difference between stack and heap?
8. How can starvation be prevented?

**Key takeaway:** Processes provide isolation, threads enable concurrent execution, scheduling manages CPU time, and memory management ensures efficient and protected access to memory.