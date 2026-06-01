import os
import random
import time
from memory_profiler import memory_usage
import pandas as pd

from algorithms import merge_sort, quick_sort


SIZES = [1000, 5000, 10000, 20000]


def generate_dataset(size, data_type):

    if data_type == "sorted":
        return list(range(size))

    if data_type == "reverse":
        return list(range(size, 0, -1))

    if data_type == "random":
        return random.sample(range(size * 10), size)

    raise ValueError("Invalid dataset type")


def benchmark_algorithm(func, data):

    start_time = time.perf_counter()

    mem_usage = memory_usage(
        (func, (data.copy(),)),
        max_usage=True
    )

    end_time = time.perf_counter()

    return end_time - start_time, mem_usage


def main():
    results = []

    for size in SIZES:
        for dataset_type in ["sorted", "reverse", "random"]:
            dataset = generate_dataset(size, dataset_type)

            for name, algorithm in [
                ("Merge Sort", merge_sort),
                ("Quick Sort", quick_sort)
            ]:
                runtime, memory = benchmark_algorithm(
                    algorithm,
                    dataset
                )

                results.append({
                    "Algorithm": name,
                    "Dataset": dataset_type,
                    "Size": size,
                    "Execution_Time": runtime,
                    "Memory_MB": memory
                })

                print(f"{name} | {dataset_type} | {size}")

    os.makedirs("results", exist_ok=True)

    df = pd.DataFrame(results)
    df.to_csv(
        "results/performance_results.csv",
        index=False
    )

    print("\nBenchmark Complete.")


if __name__ == "__main__":
    main()
