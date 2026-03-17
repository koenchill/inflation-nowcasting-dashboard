import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
from statsmodels.tsa.arima.model import ARIMA
from prophet import Prophet


def train_baseline_model(df, target_col="value"):
    df = df.copy()
    df["t"] = np.arange(len(df))

    X = df[["t"]]
    y = df[target_col]

    model = LinearRegression()
    model.fit(X, y)

    return model


def forecast_baseline(model, start_index, periods=6):
    future_t = np.arange(start_index, start_index + periods).reshape(-1, 1)
    preds = model.predict(future_t)
    return preds


def train_arima(df, target_col="value", order=(1, 1, 1)):
    series = df[target_col].astype(float)
    model = ARIMA(series, order=order)
    fitted_model = model.fit()
    return fitted_model


def forecast_arima(fitted_model, periods=6):
    forecast = fitted_model.forecast(steps=periods)
    return forecast


def train_prophet(df, date_col="date", target_col="value"):
    prophet_df = df[[date_col, target_col]].copy()
    prophet_df.columns = ["ds", "y"]
    prophet_df["ds"] = pd.to_datetime(prophet_df["ds"])

    model = Prophet()
    model.fit(prophet_df)

    return model


def forecast_prophet(model, periods=6, freq="MS"):
    future = model.make_future_dataframe(periods=periods, freq=freq)
    forecast = model.predict(future)
    return forecast


def evaluate_forecast(y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    rmse = root_mean_squared_error(y_true, y_pred)

    return {
        "mae": mae,
        "rmse": rmse
    }