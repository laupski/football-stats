"""Penalty analysis functions for NFL data."""

import numpy as np
import pandas as pd
from scipy import stats


def get_penalties_in_favor(df: pd.DataFrame, team: str) -> pd.DataFrame:
    """
    Get penalties called in favor of a team (opponent committed the penalty).

    Args:
        df: Play-by-play DataFrame with penalty plays.
        team: Team abbreviation (e.g., 'KC').

    Returns:
        DataFrame of penalties benefiting the specified team.
    """
    # Get games involving this team
    team_games = df[(df["home_team"] == team) | (df["away_team"] == team)]

    # Filter to penalties where the OTHER team committed the penalty
    penalties_in_favor = team_games[
        (team_games["penalty"] == 1) & (team_games["penalty_team"] != team)
    ]

    return penalties_in_favor.copy()


def _get_game_counts(df: pd.DataFrame) -> pd.DataFrame:
    """Get number of games played by each team."""
    # Get unique games per team
    games = df[["game_id", "home_team", "away_team"]].drop_duplicates()

    home_games = games.groupby("home_team").size().reset_index(name="home_games")
    away_games = games.groupby("away_team").size().reset_index(name="away_games")

    home_games.columns = ["team", "home_games"]
    away_games.columns = ["team", "away_games"]

    game_counts = pd.merge(home_games, away_games, on="team", how="outer").fillna(0)
    game_counts["total_games"] = game_counts["home_games"] + game_counts["away_games"]

    return game_counts[["team", "total_games"]]


def analyze_4th_quarter_penalties(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze 4th quarter penalties in favor of each team.

    Args:
        df: Play-by-play DataFrame.

    Returns:
        DataFrame with teams ranked by 4th quarter penalties in their favor.
    """
    # Filter to 4th quarter
    q4_plays = df[df["qtr"] == 4]

    # Get game counts for 4th quarter games (games that reached Q4)
    game_counts = _get_game_counts(q4_plays)

    # Get penalties in Q4
    q4_penalties = q4_plays[q4_plays["penalty"] == 1]

    # For each team, count penalties where opponent committed the penalty
    teams = set(df["home_team"].dropna().unique()) | set(
        df["away_team"].dropna().unique()
    )

    results = []
    for team in teams:
        team_games = q4_penalties[
            (q4_penalties["home_team"] == team) | (q4_penalties["away_team"] == team)
        ]
        penalties_in_favor = team_games[team_games["penalty_team"] != team]

        total_penalties = len(penalties_in_favor)
        games_played = game_counts[game_counts["team"] == team]["total_games"].values
        games_played = games_played[0] if len(games_played) > 0 else 0

        per_game = total_penalties / games_played if games_played > 0 else 0

        results.append(
            {
                "team": team,
                "q4_penalties_in_favor": total_penalties,
                "games": int(games_played),
                "q4_penalties_per_game": round(per_game, 3),
            }
        )

    result_df = pd.DataFrame(results)
    result_df = result_df.sort_values("q4_penalties_per_game", ascending=False)
    result_df["rank"] = range(1, len(result_df) + 1)

    return result_df.reset_index(drop=True)


def analyze_4th_quarter_penalties_against(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze 4th quarter penalties committed BY each team (against them).

    Args:
        df: Play-by-play DataFrame.

    Returns:
        DataFrame with teams ranked by 4th quarter penalties they committed.
    """
    # Filter to 4th quarter
    q4_plays = df[df["qtr"] == 4]

    # Get game counts for 4th quarter games (games that reached Q4)
    game_counts = _get_game_counts(q4_plays)

    # Get penalties in Q4
    q4_penalties = q4_plays[q4_plays["penalty"] == 1]

    # For each team, count penalties they committed
    teams = set(df["home_team"].dropna().unique()) | set(
        df["away_team"].dropna().unique()
    )

    results = []
    for team in teams:
        team_games = q4_penalties[
            (q4_penalties["home_team"] == team) | (q4_penalties["away_team"] == team)
        ]
        # Penalties committed BY this team
        penalties_against = team_games[team_games["penalty_team"] == team]

        total_penalties = len(penalties_against)
        games_played = game_counts[game_counts["team"] == team]["total_games"].values
        games_played = games_played[0] if len(games_played) > 0 else 0

        per_game = total_penalties / games_played if games_played > 0 else 0

        results.append(
            {
                "team": team,
                "q4_penalties_against": total_penalties,
                "games": int(games_played),
                "q4_penalties_against_per_game": round(per_game, 3),
            }
        )

    result_df = pd.DataFrame(results)
    result_df = result_df.sort_values("q4_penalties_against_per_game", ascending=False)
    result_df["rank"] = range(1, len(result_df) + 1)

    return result_df.reset_index(drop=True)


def analyze_playoff_penalties(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze playoff penalties in favor of each team.

    Args:
        df: Play-by-play DataFrame.

    Returns:
        DataFrame with teams ranked by playoff penalties in their favor.
    """
    # Filter to playoff games
    playoff_plays = df[df["season_type"] == "POST"]

    if len(playoff_plays) == 0:
        return pd.DataFrame(
            columns=[
                "team",
                "playoff_penalties_in_favor",
                "playoff_games",
                "playoff_penalties_per_game",
                "rank",
            ]
        )

    # Get game counts for playoff games
    game_counts = _get_game_counts(playoff_plays)

    # Get penalties in playoffs
    playoff_penalties = playoff_plays[playoff_plays["penalty"] == 1]

    # For each team, count penalties where opponent committed the penalty
    teams = set(playoff_plays["home_team"].dropna().unique()) | set(
        playoff_plays["away_team"].dropna().unique()
    )

    results = []
    for team in teams:
        team_games = playoff_penalties[
            (playoff_penalties["home_team"] == team)
            | (playoff_penalties["away_team"] == team)
        ]
        penalties_in_favor = team_games[team_games["penalty_team"] != team]

        total_penalties = len(penalties_in_favor)
        games_played = game_counts[game_counts["team"] == team]["total_games"].values
        games_played = games_played[0] if len(games_played) > 0 else 0

        per_game = total_penalties / games_played if games_played > 0 else 0

        results.append(
            {
                "team": team,
                "playoff_penalties_in_favor": total_penalties,
                "playoff_games": int(games_played),
                "playoff_penalties_per_game": round(per_game, 3),
            }
        )

    result_df = pd.DataFrame(results)
    result_df = result_df.sort_values("playoff_penalties_per_game", ascending=False)
    result_df["rank"] = range(1, len(result_df) + 1)

    return result_df.reset_index(drop=True)


def compare_team_to_league(
    team: str,
    stats_df: pd.DataFrame,
    metric_col: str,
) -> dict:
    """
    Compare a team's stats to league averages.

    Args:
        team: Team abbreviation.
        stats_df: DataFrame with team statistics.
        metric_col: Column name for the metric to compare.

    Returns:
        Dictionary with comparison statistics.
    """
    team_row = stats_df[stats_df["team"] == team]

    if len(team_row) == 0:
        return {"error": f"Team {team} not found in data"}

    team_value = team_row[metric_col].values[0]
    team_rank = team_row["rank"].values[0]

    league_mean = stats_df[metric_col].mean()
    league_std = stats_df[metric_col].std()
    league_median = stats_df[metric_col].median()

    # Calculate percentile (higher = more penalties in favor)
    percentile = stats.percentileofscore(stats_df[metric_col], team_value)

    # Calculate z-score
    z_score = (team_value - league_mean) / league_std if league_std > 0 else 0

    return {
        "team": team,
        "value": team_value,
        "rank": int(team_rank),
        "total_teams": len(stats_df),
        "league_mean": round(league_mean, 3),
        "league_median": round(league_median, 3),
        "league_std": round(league_std, 3),
        "difference_from_mean": round(team_value - league_mean, 3),
        "percentile": round(percentile, 1),
        "z_score": round(z_score, 2),
    }


def run_statistical_test(
    team_count: int,
    team_games: int,
    league_total_count: int,
    league_total_games: int,
) -> dict:
    """
    Run statistical significance test comparing team rate to league rate.

    Uses a binomial test to determine if the team's penalty rate
    is significantly different from the league average.

    Args:
        team_count: Number of penalties in favor for the team.
        team_games: Number of games played by the team.
        league_total_count: Total penalties across all teams.
        league_total_games: Total games across all teams.

    Returns:
        Dictionary with test results.
    """
    if team_games == 0 or league_total_games == 0:
        return {"error": "Insufficient data for statistical test"}

    # Expected rate based on league average (penalties per game)
    league_rate = league_total_count / league_total_games
    team_rate = team_count / team_games

    # Expected count for this team based on league average
    expected_count = league_rate * team_games

    # Use Poisson test for count data (appropriate when counts can exceed trials)
    # Poisson test comparing observed to expected
    if expected_count > 0:
        # Two-sided test: check if observed is significantly different from expected
        if team_count > expected_count:
            # Upper tail: probability of seeing this many or more
            poisson_p = stats.poisson.sf(team_count - 1, expected_count)
        else:
            # Lower tail: probability of seeing this many or fewer
            poisson_p = stats.poisson.cdf(team_count, expected_count)
        poisson_p = min(poisson_p * 2, 1.0)  # Two-sided
    else:
        poisson_p = 1.0

    return {
        "team_count": team_count,
        "team_games": team_games,
        "team_rate": round(team_rate, 3),
        "league_rate": round(league_rate, 3),
        "expected_count": round(expected_count, 1),
        "observed_vs_expected": round(team_count - expected_count, 1),
        "poisson_p_value": round(poisson_p, 4),
        "significant_at_05": poisson_p < 0.05,
        "significant_at_01": poisson_p < 0.01,
    }


def analyze_penalties_by_season(
    df: pd.DataFrame,
    team: str,
    quarter: int | None = None,
    playoff_only: bool = False,
) -> pd.DataFrame:
    """
    Analyze penalties in favor of a team broken down by season.

    Args:
        df: Play-by-play DataFrame.
        team: Team abbreviation.
        quarter: If specified, filter to this quarter (1-4, 5=OT).
        playoff_only: If True, only include playoff games.

    Returns:
        DataFrame with season-by-season penalty statistics.
    """
    data = df.copy()

    if quarter is not None:
        data = data[data["qtr"] == quarter]

    if playoff_only:
        data = data[data["season_type"] == "POST"]

    # Get team's games
    team_data = data[(data["home_team"] == team) | (data["away_team"] == team)]

    results = []
    for season in sorted(team_data["season"].unique()):
        season_data = team_data[team_data["season"] == season]

        # Count games
        games = season_data[["game_id"]].drop_duplicates()
        num_games = len(games)

        # Count penalties in favor
        penalties = season_data[
            (season_data["penalty"] == 1) & (season_data["penalty_team"] != team)
        ]
        num_penalties = len(penalties)

        per_game = num_penalties / num_games if num_games > 0 else 0

        results.append(
            {
                "season": int(season),
                "games": num_games,
                "penalties_in_favor": num_penalties,
                "penalties_per_game": round(per_game, 3),
            }
        )

    return pd.DataFrame(results)
