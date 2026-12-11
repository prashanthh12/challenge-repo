"""Concurrent API Fetcher: sequential and concurrent HTTPX requests."""

import asyncio
import json
import time

import httpx


URLS = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/users/1",
    "https://jsonplaceholder.typicode.com/todos/1",
    "https://jsonplaceholder.typicode.com/comments/1",
    "https://jsonplaceholder.typicode.com/albums/1",
]

FAILING_URL = "https://jsonplaceholder.typicode.com/posts/999999999"
SLOW_URL = "https://httpbin.org/delay/5"


async def fetch(client, url, timeout=2.0, retries=2):
    if retries < 0:
        raise ValueError("retries must be non-negative")

    for attempt in range(retries + 1):
        try:
            print(f"Request started: {url} | Attempt {attempt + 1}")
            response = await client.get(url, timeout=timeout)
            response.raise_for_status()
            data = response.json()
            print(f"Request completed: {url}")

            return {
                "url": url,
                "status": response.status_code,
                "success": True,
                "data": data,
                "error": None,
                "attempts": attempt + 1,
            }

        except httpx.TimeoutException:
            print(f"Attempt {attempt + 1} timed out: {url}")
            if attempt < retries:
                delay = 2 ** attempt
                print(f"Retrying after {delay}s: {url}")
                await asyncio.sleep(delay)

        except httpx.HTTPStatusError as e:
            return {
                "url": url,
                "status": e.response.status_code,
                "success": False,
                "data": None,
                "error": f"HTTP {e.response.status_code}",
                "attempts": attempt + 1,
            }

        except httpx.RequestError as e:
            return {
                "url": url,
                "status": None,
                "success": False,
                "data": None,
                "error": f"{type(e).__name__}: {e}",
                "attempts": attempt + 1,
            }

        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            return {
                "url": url,
                "status": response.status_code,
                "success": False,
                "data": None,
                "error": f"Invalid JSON: {e}",
                "attempts": attempt + 1,
            }

    return {
        "url": url,
        "status": None,
        "success": False,
        "data": None,
        "error": f"Timed out after {retries + 1} attempts",
        "attempts": retries + 1,
    }


async def sequential(urls=URLS):
    start = time.perf_counter()
    results = []

    async with httpx.AsyncClient() as client:
        for url in urls:
            result = await fetch(client, url)
            results.append(result)

    return results, time.perf_counter() - start


async def concurrent(urls=URLS):
    start = time.perf_counter()

    async with httpx.AsyncClient() as client:
        tasks = [fetch(client, url) for url in urls]
        results = await asyncio.gather(*tasks)

    return results, time.perf_counter() - start


def display_results(results):
    success = 0
    failed = 0

    for result in results:
        status = result["status"]
        attempts = result["attempts"]
        url = result["url"]

        if result["success"]:
            print(f"[SUCCESS-{status}] {url} | Attempts: {attempts}")
            success += 1
        else:
            status = status if status is not None else "N/A"
            print(f"[FAILED-{status}] {url} | Attempts: {attempts}")
            print(f"  Error: {result['error']}")
            failed += 1

    print(f"Total URLs: {len(results)}")
    print(f"Successful: {success}")
    print(f"Failed: {failed}")
    print(f"Total HTTP attempts: {sum(r['attempts'] for r in results)}")


async def main():
    # Benchmark the same five normal URLs in both execution modes.
    print("--- Running Sequential Requests ---")
    seq_results, seq_time = await sequential()

    print("\n--- Running Concurrent Requests ---")
    conc_results, conc_time = await concurrent()

    print(f"\n--- Sequential Results ({seq_time:.2f}s) ---")
    display_results(seq_results)

    print(f"\n--- Concurrent Results ({conc_time:.2f}s) ---")
    display_results(conc_results)

    if all(r["success"] and r["attempts"] == 1
           for r in seq_results + conc_results):
        print(f"\nSpeedup: {seq_time / conc_time:.2f}x")
        reduction = (1 - conc_time / seq_time) * 100
        print(f"Time reduction: {reduction:.2f}%")
    else:
        print("\nBenchmark affected by failures or retries; repeat the run.")

    # Test failures separately so they do not distort normal timings.
    print("\n--- Failure and Retry Test ---")
    test_results, test_time = await concurrent(
        [URLS[0], FAILING_URL, SLOW_URL]
    )
    display_results(test_results)
    print(f"Failure test time: {test_time:.2f}s")


if __name__ == "__main__":
    asyncio.run(main())
