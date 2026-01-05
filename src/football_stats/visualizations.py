"""Visualization functions for NFL penalty statistics."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_team_comparison_bar(
    df: pd.DataFrame,
    metric_col: str,
    highlight_team: str,
    title: str = "Team Comparison",
    xlabel: str = "Penalties Per Game",
    figsize: tuple[int, int] = (12, 10),
) -> plt.Figure:
    """
    Create horizontal bar chart comparing all teams, with one team highlighted.

    Args:
        df: DataFrame with team statistics (must have 'team' column).
        metric_col: Column name for the metric to plot.
        highlight_team: Team to highlight in a different color.
        title: Chart title.
        xlabel: X-axis label.
        figsize: Figure size as (width, height).

    Returns:
        Matplotlib Figure object.
    """
    # Sort by metric
    plot_df = df.sort_values(metric_col, ascending=True).copy()

    # Create colors - highlight team in red, others in blue
    colors = [
        "#E31837" if team == highlight_team else "#013369" for team in plot_df["team"]
    ]

    fig, ax = plt.subplots(figsize=figsize)

    bars = ax.barh(plot_df["team"], plot_df[metric_col], color=colors)

    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel("Team", fontsize=12)
    ax.set_title(title, fontsize=14, fontweight="bold")

    # Add value labels on bars
    for bar, value in zip(bars, plot_df[metric_col]):
        ax.text(
            value + 0.01,
            bar.get_y() + bar.get_height() / 2,
            f"{value:.2f}",
            va="center",
            fontsize=8,
        )

    # Add legend
    from matplotlib.patches import Patch

    legend_elements = [
        Patch(facecolor="#E31837", label=highlight_team),
        Patch(facecolor="#013369", label="Other Teams"),
    ]
    ax.legend(handles=legend_elements, loc="lower right")

    plt.tight_layout()
    return fig


def plot_team_ranking(
    df: pd.DataFrame,
    team: str,
    metric_col: str,
    title: str = "Team Ranking",
    figsize: tuple[int, int] = (10, 6),
) -> plt.Figure:
    """
    Create a visual showing where a team ranks among all teams.

    Args:
        df: DataFrame with team statistics.
        team: Team to highlight.
        metric_col: Column for the ranking metric.
        title: Chart title.
        figsize: Figure size.

    Returns:
        Matplotlib Figure object.
    """
    sorted_df = df.sort_values(metric_col, ascending=False).reset_index(drop=True)
    team_idx = sorted_df[sorted_df["team"] == team].index[0]
    team_rank = team_idx + 1
    total_teams = len(sorted_df)

    fig, ax = plt.subplots(figsize=figsize)

    # Create a number line showing all team positions
    positions = range(1, total_teams + 1)
    colors = ["#E31837" if i == team_rank else "#CCCCCC" for i in positions]
    sizes = [200 if i == team_rank else 50 for i in positions]

    ax.scatter(positions, [1] * total_teams, c=colors, s=sizes, zorder=2)
    ax.axhline(y=1, color="#999999", linestyle="-", linewidth=1, zorder=1)

    # Add labels
    ax.annotate(
        f"{team}\nRank: {team_rank}/{total_teams}",
        xy=(team_rank, 1),
        xytext=(team_rank, 1.15),
        ha="center",
        fontsize=12,
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#E31837"),
    )

    ax.set_xlim(0, total_teams + 1)
    ax.set_ylim(0.8, 1.3)
    ax.set_xlabel("Rank (1 = Most Penalties in Favor)", fontsize=11)
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.set_yticks([])

    # Add "More Penalties" and "Fewer Penalties" labels
    ax.text(
        1, 0.85, "More Penalties\nIn Favor", ha="center", fontsize=9, color="#666666"
    )
    ax.text(
        total_teams,
        0.85,
        "Fewer Penalties\nIn Favor",
        ha="center",
        fontsize=9,
        color="#666666",
    )

    plt.tight_layout()
    return fig


def plot_penalties_over_seasons(
    df: pd.DataFrame,
    team: str | None = None,
    title: str = "Penalties In Favor Over Seasons",
    figsize: tuple[int, int] = (12, 6),
) -> plt.Figure:
    """
    Create line chart showing penalties over seasons.

    Args:
        df: DataFrame with season-by-season data (from analyze_penalties_by_season).
            Must have 'season' and 'penalties_per_game' columns.
        team: Team name for the title (optional).
        title: Chart title.
        figsize: Figure size.

    Returns:
        Matplotlib Figure object.
    """
    fig, ax = plt.subplots(figsize=figsize)

    ax.plot(
        df["season"],
        df["penalties_per_game"],
        marker="o",
        linewidth=2,
        markersize=6,
        color="#E31837",
    )

    # Add trend line
    if len(df) > 2:
        z = (
            pd.np.polyfit(df["season"], df["penalties_per_game"], 1)
            if hasattr(pd, "np")
            else __import__("numpy").polyfit(df["season"], df["penalties_per_game"], 1)
        )
        p = pd.np.poly1d(z) if hasattr(pd, "np") else __import__("numpy").poly1d(z)
        ax.plot(
            df["season"],
            p(df["season"]),
            "--",
            color="#999999",
            alpha=0.7,
            label="Trend",
        )

    ax.set_xlabel("Season", fontsize=12)
    ax.set_ylabel("Penalties Per Game", fontsize=12)

    if team:
        title = f"{team}: {title}"
    ax.set_title(title, fontsize=14, fontweight="bold")

    ax.grid(True, alpha=0.3)
    ax.legend()

    plt.tight_layout()
    return fig


def plot_comparison_distribution(
    df: pd.DataFrame,
    metric_col: str,
    highlight_team: str,
    title: str = "Distribution of Penalties Per Game",
    figsize: tuple[int, int] = (10, 6),
) -> plt.Figure:
    """
    Create histogram/KDE plot showing distribution with team highlighted.

    Args:
        df: DataFrame with team statistics.
        metric_col: Column for the metric.
        highlight_team: Team to highlight.
        title: Chart title.
        figsize: Figure size.

    Returns:
        Matplotlib Figure object.
    """
    fig, ax = plt.subplots(figsize=figsize)

    # Plot distribution
    sns.histplot(df[metric_col], kde=True, ax=ax, color="#013369", alpha=0.6)

    # Add vertical line for highlighted team
    team_value = df[df["team"] == highlight_team][metric_col].values[0]
    ax.axvline(
        x=team_value,
        color="#E31837",
        linewidth=2,
        linestyle="--",
        label=f"{highlight_team}: {team_value:.2f}",
    )

    # Add mean line
    mean_value = df[metric_col].mean()
    ax.axvline(
        x=mean_value,
        color="#666666",
        linewidth=1.5,
        linestyle=":",
        label=f"League Mean: {mean_value:.2f}",
    )

    ax.set_xlabel("Penalties Per Game", fontsize=12)
    ax.set_ylabel("Count", fontsize=12)
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.legend()

    plt.tight_layout()
    return fig
