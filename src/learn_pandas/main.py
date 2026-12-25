import numpy as np
import pandas as pd


def main() -> None:
    df = pd.DataFrame(
        {
            "A": ["foo", "bar", "foo", "bar", "foo", "bar", "foo", "foo"],
            "B": ["one", "one", "two", "three", "two", "two", "one", "three"],
            "C": np.random.randn(8),
            "D": np.random.randn(8),
        }
    )

    df.groupby("A")[["C", "D"]].sum()

    print(df)


if __name__ == "__main__":
    main()
