import numpy as np
import pandas as pd


def series():
    s = pd.Series({"a": 1, "b": 2, "c": 3})
    s = pd.Series(data=[1, 2, 3], index=["a", "b", "c"])

    print(s)


def grouping():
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
    print(df.groupby(["A", "B"]).sum())


def main() -> None:
    series()


if __name__ == "__main__":
    main()
