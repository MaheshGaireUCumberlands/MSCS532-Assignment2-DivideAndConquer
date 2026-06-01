import os
import pandas as pd
import matplotlib.pyplot as plt


def main():
    os.makedirs("results", exist_ok=True)

    df = pd.read_csv(
        "results/performance_results.csv"
    )

    for dataset in df["Dataset"].unique():

        subset = df[df["Dataset"] == dataset]

        plt.figure(figsize=(8, 5))

        for algorithm in subset["Algorithm"].unique():

            data = subset[
                subset["Algorithm"] == algorithm
            ]

            plt.plot(
                data["Size"],
                data["Execution_Time"],
                marker="o",
                label=algorithm
            )

        plt.title(
            f"Execution Time ({dataset})"
        )

        plt.xlabel("Input Size")
        plt.ylabel("Seconds")
        plt.legend()

        output_path = f"results/{dataset}_execution_time.png"
        plt.savefig(output_path)
        print(f"Saved plot: {output_path}")

        plt.close()


if __name__ == "__main__":
    main()