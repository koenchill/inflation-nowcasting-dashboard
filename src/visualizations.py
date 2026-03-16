import plotly.graph_objects as go


def plot_actuals(df, date_col="date", value_col="value"):
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df[date_col],
            y=df[value_col],
            mode="lines+markers",
            name="Actual"
        )
    )

    fig.update_layout(
        title="Inflation Trend",
        xaxis_title="Date",
        yaxis_title=value_col.capitalize()
    )

    return fig