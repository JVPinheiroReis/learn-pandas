import numpy as np
import pandas as pd


def join_unique_sorted(v: pd.Series) -> str:
    return "\n".join(sorted(set(v)))


def main() -> None:
    df = pd.DataFrame(
        {
            "A": ["foo", "bar", "foo", "bar", "foo", "bar", "foo", "foo"],
            "B": ["one", "one", "two", "three", "two", "two", "one", "three"],
            "C": np.random.randn(8),
            "D": np.random.randn(8),
        }
    )

    print(df)
    print("\n" + "=" * 50 + "\n")
    print(df.groupby("A").agg({"B": join_unique_sorted, "C": "sum", "D": "sum"}))


if __name__ == "__main__":
    main()
