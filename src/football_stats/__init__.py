"""NFL Football Statistics Analysis Package."""

from .data_loader import get_available_seasons, get_penalty_plays, load_pbp_data
from .penalty_analyzer import (
    analyze_4th_quarter_penalties,
    analyze_4th_quarter_penalties_against,
    analyze_playoff_penalties,
    compare_team_to_league,
    get_penalties_in_favor,
    run_statistical_test,
)
from .visualizations import (
    plot_penalties_over_seasons,
    plot_team_comparison_bar,
    plot_team_ranking,
)

__all__ = [
    "load_pbp_data",
    "get_penalty_plays",
    "get_available_seasons",
    "get_penalties_in_favor",
    "analyze_4th_quarter_penalties",
    "analyze_4th_quarter_penalties_against",
    "analyze_playoff_penalties",
    "compare_team_to_league",
    "run_statistical_test",
    "plot_team_comparison_bar",
    "plot_team_ranking",
    "plot_penalties_over_seasons",
]
