import pandas as pd
from src.data_loader import load_data


def test_load_data(tmp_path):
    sample = tmp_path / "sample.csv"

    df = pd.DataFrame(
        {
            "date": ["2024-01-01", "2024-02-01"],
            "value": [1, 2]
        }
    )

    df.to_csv(sample, index=False)

    loaded_df = load_data(sample)

    assert "date" in loaded_df.columns
    assert "value" in loaded_df.columns
    assert len(loaded_df) == 2