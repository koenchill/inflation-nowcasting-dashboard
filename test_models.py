import pandas as pd
from src.models import train_baseline_model, forecast_baseline, evaluate_forecast


def test_train_baseline_model_returns_model():
    df = pd.DataFrame(
        {
            "date": ["2024-01-01", "2024-02-01", "2024-03-01"],
            "value": [3.1, 3.2, 3.4]
        }
    )

    model = train_baseline_model(df)

    assert model is not None
    assert hasattr(model, "predict")


def test_forecast_baseline_returns_expected_length():
    df = pd.DataFrame(
        {
            "date": ["2024-01-01", "2024-02-01", "2024-03-01"],
            "value": [3.1, 3.2, 3.4]
        }
    )

    model = train_baseline_model(df)
    preds = forecast_baseline(model, start_index=len(df), periods=3)

    assert len(preds) == 3


def test_evaluate_forecast_returns_metrics():
    y_true = [3.1, 3.2, 3.4]
    y_pred = [3.0, 3.25, 3.35]

    metrics = evaluate_forecast(y_true, y_pred)

    assert "mae" in metrics
    assert "rmse" in metrics
    assert metrics["mae"] >= 0
    assert metrics["rmse"] >= 0