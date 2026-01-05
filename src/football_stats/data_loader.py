"""Data loading utilities for NFL play-by-play data."""

from pathlib import Path

import nflreadpy as nfl
import pandas as pd

DATA_DIR = Path(__file__).parent.parent.parent / "data"


def get_available_seasons() -> list[int]:
    """Return list of available seasons (1999-present)."""
    from datetime import datetime

    current_year = datetime.now().year
    return list(range(1999, current_year + 1))


def load_pbp_data(
    seasons: list[int] | None = None,
    use_cache: bool = True,
) -> pd.DataFrame:
    """
    Load play-by-play data for specified seasons.

    Args:
        seasons: List of seasons to load. If None, loads all available.
        use_cache: Whether to use cached data if available.

    Returns:
        DataFrame with play-by-play data.
    """
    if seasons is None:
        seasons = get_available_seasons()

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    cache_file = (
        DATA_DIR / f"pbp_{'_'.join(map(str, [min(seasons), max(seasons)]))}.parquet"
    )

    if use_cache and cache_file.exists():
        return pd.read_parquet(cache_file)

    # Load data using nflreadpy
    df = nfl.load_pbp(seasons)

    # Convert polars to pandas if needed
    if hasattr(df, "to_pandas"):
        df = df.to_pandas()

    if use_cache:
        df.to_parquet(cache_file)

    return df


def get_penalty_plays(df: pd.DataFrame) -> pd.DataFrame:
    """
    Filter DataFrame to only include plays with penalties.

    Args:
        df: Play-by-play DataFrame.

    Returns:
        DataFrame containing only penalty plays.
    """
    return df[df["penalty"] == 1].copy()


def get_team_games(df: pd.DataFrame, team: str) -> pd.DataFrame:
    """
    Get all plays from games involving a specific team.

    Args:
        df: Play-by-play DataFrame.
        team: Team abbreviation (e.g., 'KC', 'NE').

    Returns:
        DataFrame with plays from games involving the team.
    """
    return df[(df["home_team"] == team) | (df["away_team"] == team)].copy()


def get_all_teams(df: pd.DataFrame) -> list[str]:
    """
    Get list of all unique teams in the data.

    Args:
        df: Play-by-play DataFrame.

    Returns:
        Sorted list of team abbreviations.
    """
    home_teams = set(df["home_team"].dropna().unique())
    away_teams = set(df["away_team"].dropna().unique())
    return sorted(home_teams | away_teams)
