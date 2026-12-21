import plotly.express as px


def create_revenue_chart(df):
    fig = px.bar(
        df,
        x="country",
        y="total_revenue",
        title="Revenue by Country",
        labels={
            "country": "Country",
            "total_revenue": "Revenue ($)"
        },
        text_auto=".2s"
    )

    fig.update_layout(
        yaxis_title="Revenue ($)",
        xaxis_title="Country"
    )
    fig.update_traces(
        texttemplate="$%{y:,.0f}",
        textposition="outside",
        hovertemplate=(
            "Country: %{x}<br>"
            "Value: $%{y:,.2f}"
            "<extra></extra>"
        )
    )
    return fig


def create_profit_chart(df):
    fig = px.bar(
        df,
        x="country",
        y="total_profit",
        title="Profit by Country",
        labels={
            "country": "Country",
            "total_profit": "Profit ($)"
        },
        text_auto=".2s"
    )

    fig.update_layout(
        yaxis_title="Profit ($)",
        xaxis_title="Country"
    )

    fig.update_traces(
        texttemplate="$%{y:,.0f}",
        textposition="outside",
        hovertemplate=(
            "Country: %{x}<br>"
            "Value: $%{y:,.2f}"
            "<extra></extra>"
        )
    )
    return fig


def create_profit_margin_chart(df):
    fig = px.bar(
        df,
        x="country",
        y="profit_margin",
        title="Profit Margin by Country",
        labels={
            "country": "Country",
            "profit_margin": "Profit Margin (%)"
        },
        text_auto=".2f"
    )

    fig.update_layout(
        yaxis_title="Profit Margin (%)",
        xaxis_title="Country"
    )

    fig.update_traces(
        texttemplate="%{y:.2f}%",
        textposition="outside",
        hovertemplate=(
            "Country: %{x}<br>"
            "Profit Margin: %{y:.2f}%"
            "<extra></extra>"
        )
    )

    return fig


def plot_profit_comparison(df):
    fig = px.bar(
        df,
        x="Scenario",
        y="Profit",
        text_auto=".2f",
        title="Profit by Pricing Scenario"
    )

    fig.update_layout(
        yaxis_title="Profit ($)",
        xaxis_title="",
        showlegend=False
    )

    return fig


def plot_revenue_comparison(df):
    fig = px.bar(
        df,
        x="Scenario",
        y="Revenue",
        text_auto=".2f",
        title="Revenue by Pricing Scenario"
    )

    fig.update_layout(
        yaxis_title="Revenue ($)",
        xaxis_title="",
        showlegend=False
    )

    return fig
