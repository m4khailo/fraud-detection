import pandas as pd

from fraud_detection.data.dataset import load_transactions, split_by_time


# test loading the dataset from the raw directory and sorting by time
def write_raw_files(raw_dir):
    train = pd.DataFrame(
        {
            "trans_date_trans_time": ["2020-01-02 10:00:00"],
            "trans_num": ["b"],
            "cc_num": ["0123"],
            "amt": [50.0],
            "is_fraud": [0],
        }
    )
    test = pd.DataFrame(
        {
            "trans_date_trans_time": ["2020-01-01 10:00:00"],
            "trans_num": ["a"],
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


# test splitting the dataset into train, validation, and test sets
def make_transactions():
    times = [
        "2020-06-30 23:59:59",
        "2020-07-01 00:00:00",
        "2020-09-30 23:59:59",
        "2020-10-01 00:00:00",
    ]
    return pd.DataFrame(
        {"trans_date_trans_time": pd.to_datetime(times), "payment_id": [1, 2, 3, 4]}
    )


def test_split_by_time_puts_edge_payments_in_right_period():
    train, validation, test = split_by_time(
        make_transactions(), "2020-07-01", "2020-10-01"
    )

    assert list(train["payment_id"]) == [1]
    assert list(validation["payment_id"]) == [2, 3]
    assert list(test["payment_id"]) == [4]
