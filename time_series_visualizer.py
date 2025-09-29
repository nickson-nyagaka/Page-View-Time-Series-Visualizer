# time_series_visualizer.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


import pandas as pd

df = pd.read_csv(
    "https://raw.githubusercontent.com/freeCodeCamp/boilerplate-page-view-time-series-visualizer/master/fcc-forum-pageviews.csv",
    parse_dates=['date'],
    index_col='date'
)


# Remove top and bottom 2.5% of data
low = df["value"].quantile(0.025)
high = df["value"].quantile(0.975)
df = df[(df["value"] >= low) & (df["value"] <= high)]


def draw_line_plot():
    """
    Draw a line plot of daily page views.
    """
    fig, ax = plt.subplots(figsize=(15, 5))
    ax.plot(df.index, df["value"], color="red", linewidth=1)
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    return fig


def draw_bar_plot():
    """
    Draw a bar plot of monthly averages grouped by year.
    """
    # Create copy of df
    df_bar = df.copy()
    df_bar["year"] = df_bar.index.year
    df_bar["month"] = df_bar.index.month

    # Group by year and month
    df_grouped = df_bar.groupby(["year", "month"])["value"].mean().unstack()

    # Plot
    fig = df_grouped.plot.bar(
        figsize=(10, 7), legend=True
    ).get_figure()

    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(
        title="Months",
        labels=[
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ]
    )

    return fig


def draw_box_plot():
    """
    Draw two box plots: yearly trend & monthly seasonality.
    """
    # Prepare data
    df_box = df.copy().reset_index()
    df_box["year"] = df_box["date"].dt.year
    df_box["month"] = df_box["date"].dt.strftime("%b")
    df_box["month_num"] = df_box["date"].dt.month

    # Sort months correctly
    df_box = df_box.sort_values("month_num")

    # Plot
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))

    # Year-wise boxplot
    sns.boxplot(x="year", y="value", data=df_box, ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Month-wise boxplot
    sns.boxplot(x="month", y="value", data=df_box, ax=axes[1])
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    return fig
