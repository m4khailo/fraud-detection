import pandas as pd

from fraud_detection.data.load import load_transactions


def write_raw_files(raw_dir):
    train = pd.DataFrame(
        {
            "trans_date_trans_time": ["2020-01-02 10:00:00"],
            "cc_num": ["0123"],
            "amt": [50.0],
            "is_fraud": [0],
        }
    )
    test = pd.DataFrame(
        {
            "trans_date_trans_time": ["2020-01-01 10:00:00"],
            "cc_num": ["0456"],
            "amt": [900.0],
            "is_fraud": [1],
        }
    )
    train.to_csv(raw_dir / "fraudTrain.csv")
    test.to_csv(raw_dir / "fraudTest.csv")


def test_load_transactions_sorts_by_time(tmp_path):
    write_raw_files(tmp_path)
    df = load_transactions(tmp_path)

    assert df["trans_date_trans_time"].is_monotonic_increasing
    assert list(df.index) == [0, 1]


def test_load_transactions_keeps_all_rows(tmp_path):
    write_raw_files(tmp_path)
    df = load_transactions(tmp_path)

    assert len(df) == 2


def test_load_transactions_reads_card_number_as_text(tmp_path):
    write_raw_files(tmp_path)
    df = load_transactions(tmp_path)

    assert list(df["cc_num"]) == ["0456", "0123"]
