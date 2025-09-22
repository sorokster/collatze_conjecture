# Collatz Steps Calculator with Multiprocessing and Redis Caching

This project calculates the number of steps required to reach `1` for a range of numbers according to the **Collatz Conjecture**. It leverages **Python multiprocessing** for parallel computation and **Redis** for caching intermediate results to optimize performance.

## Features

- **Multiprocessing:** Uses all available CPU cores to process large ranges of numbers efficiently.
- **Redis Caching:** Stores previously computed results in Redis to avoid redundant calculations.
- **Batch Processing:** Processes numbers in batches to reduce overhead when communicating between processes.
- **Flexible Range:** Easily configurable start and end numbers.

## Requirements

- Python 3.7+
- Redis server running locally
- Python packages:
  - `redis`

Install dependencies using pip:

```bash
pip install redis