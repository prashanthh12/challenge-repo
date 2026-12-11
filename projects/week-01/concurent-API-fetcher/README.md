# Concurrent API Fetcher

> Project #002 of 100 — Winter Arc Challenge

A concurrent HTTP API fetcher implemented in Python and JavaScript to explore asynchronous programming, concurrent I/O, performance optimization and reliable network communication.

## Objective

Understand the performance difference between sequential and concurrent I/O by fetching multiple public JSON API endpoints using Python's `asyncio.gather()` and JavaScript's `Promise.all()`.

## Features

- Sequential API fetching
- Concurrent API fetching
- Execution time benchmarking
- Speedup and time reduction calculation
- HTTP status validation
- Network exception handling
- Invalid JSON handling
- Configurable request timeouts
- Automatic timeout retries
- Exponential backoff
- Structured success and failure responses
- Actual request attempt tracking
- Separate performance and reliability tests

## Tech Stack

### Python

- Python
- HTTPX
- Asyncio
- JSON

### JavaScript

- JavaScript
- Node.js
- Fetch API
- Promises
- Async/await
- AbortSignal

## Installation

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

Use a supported Node.js version with built-in Fetch API and AbortSignal.timeout() support for JavaScript.

## Usage

### Python

```bash
python api_fetcher.py
```

### JavaScript

```bash
node api_fetcher.js
```

## Benchmark Results

| Language | Sequential | Concurrent | Speedup |
|---|---:|---:|---:|
| Python | 0.40 | 0.39 |  1.1x |
| JavaScript | 0.45 | 0.6 | 7.31x |

### Simulated Python Download Benchmark

| Execution method | Time |
|---|---:|
| Sequential | 15.04s |
| Concurrent | 5.01s |
| Speedup | 3.00x |

Actual HTTP performance depends on network latency, server response times and connection management.

## Reliability Testing

The project tests successful API responses, HTTP 404 failures and deliberately slow API requests.

The retry mechanism permits one initial attempt and two additional retries by default.

Timeout retries use exponential backoff:

- First retry: 1 second delay
- Second retry: 2 seconds delay

HTTP 404 responses are not retried.

## Key Concepts Learned

- Blocking and non-blocking I/O
- Sequential and concurrent execution
- Concurrency vs parallelism
- Python coroutines
- Python and JavaScript event loops
- Async/await
- JavaScript Promises
- asyncio.gather()
- Promise.all()
- Promise.allSettled()
- HTTP request lifecycle
- Exception handling
- Request cancellation
- Timeouts and retries
- Exponential backoff
- Connection pooling
- Performance benchmarking
- Consistent result structures
- Function reusability

## Key Engineering Observations

Concurrency does not always guarantee faster execution. Network latency, server limitations and connection establishment can influence performance.

One slow request can dominate the execution time of an entire concurrent batch.

Handling errors independently allows successful API responses to be preserved even when other requests fail.

Performance testing and reliability testing should be separated to obtain meaningful benchmark results.

## APIs Used

- JSONPlaceholder — Public test JSON API
- HTTPBin — HTTP request and timeout testing

## Project Status

Python and JavaScript implementations completed. Final live benchmark results and remaining verification to be recorded.

## Author

Prashanth Hebbar

Part of the 100 Projects Winter Arc Challenge.