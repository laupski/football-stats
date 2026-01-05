# NFL Penalty Statistics Analysis

Analyze NFL penalty calls with a focus on comparing teams' penalties received in 4th quarters and playoffs.

## Features

- **4th Quarter Penalties**: Compare penalties called in favor of each team during Q4
- **Playoff Penalties**: Compare penalties called in favor of each team during postseason games
- **Dynamic Team Selection**: Analyze any NFL team against league-wide data
- **Statistical Testing**: Determine if differences are statistically significant
- **Visualizations**: Bar charts, rankings, distributions, and trend analysis

## Data Source

Uses [nflreadpy](https://github.com/nflverse/nflreadpy) to access NFL play-by-play data from 1999-present.

## Setup

Requires [uv](https://docs.astral.sh/uv/) for Python package management.

```bash
# Clone the repo
git clone <repo-url>
cd football-stats

# Install dependencies
uv sync

# Run the notebook
uv run jupyter notebook notebooks/penalty_analysis.ipynb
```

## Usage

1. Open `notebooks/penalty_analysis.ipynb`
2. Set the `TEAM` variable to any NFL team abbreviation (e.g., `KC`, `NE`, `DAL`, `SF`)
3. Set `START_SEASON` and `END_SEASON` for the date range (1999-present)
4. Run all cells

The notebook will generate:
- League-wide rankings for 4th quarter and playoff penalties
- Comparison of your selected team vs league average
- Visualizations showing where your team ranks
- Statistical significance tests

## Project Structure

```
football-stats/
├── src/football_stats/
│   ├── data_loader.py       # Load NFL play-by-play data
│   ├── penalty_analyzer.py  # Core analysis functions
│   └── visualizations.py    # Chart generation
├── notebooks/
│   └── penalty_analysis.ipynb
└── data/                    # Cached data (gitignored)
```

## License

Data provided by nflverse under CC-BY-SA 4.0. Attribution required to nflverse and FTN Data.
