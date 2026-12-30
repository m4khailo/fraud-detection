from pathlib import Path

import pandas as pd


def _read_csv(file_path: Path) -> pd.DataFrame:
    return pd.read_csv(
        file_path,
        index_col=0,
        dtype={"cc_num": str},
        parse_dates=["trans_date_trans_time"],
        date_format="%Y-%m-%d %H:%M:%S",
    )


def load_transactions(raw_dir: Path) -> pd.DataFrame:
    raw_train_split = _read_csv(raw_dir / "fraudTrain.csv")
    raw_test_split = _read_csv(raw_dir / "fraudTest.csv")

    frames = [raw_train_split, raw_test_split]
    combined = pd.concat(frames)
    combined = combined.sort_values(by="trans_date_trans_time")
    combined = combined.reset_index(drop=True)

    return combined
