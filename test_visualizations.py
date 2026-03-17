import pandas as pd
from src.visualizations import plot_actuals


def test_plot_actuals_returns_figure():
    df = pd.DataFrame(
        {
            "date": ["2024-01-01", "2024-02-01", "2024-03-01"],
            "value": [3.1, 3.2, 3.4]
        }
    )

    fig = plot_actuals(df)

    assert fig is not None
    assert hasattr(fig, "data")
    assert len(fig.data) > 0