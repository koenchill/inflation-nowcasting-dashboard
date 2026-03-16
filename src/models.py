import numpy as np
from sklearn.linear_model import LinearRegression

def train_model(df, target_col="value"):
    df = df.copy()
    df["t"] = np.arange(len(df))

    X = df[["t"]]
    y = df[target_col]

    model = LinearRegression()
    model.fit(X, y)

    return model

def forecast_future(model, start_index, periods=6):
    future_t = np.arange(start_index, start_index + periods).reshape(-1, 1)
    preds = model.predict(future_t)
    return preds