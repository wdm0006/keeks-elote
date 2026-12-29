"""Keeks Elote: Backtesting betting strategies with Elo-based ratings."""

import logging

from keeks_elote.arena_factory import create_arena
from keeks_elote.backtest import (
    Backtest,
    american_to_decimal,
    edge,
    pnl,
    roi,
    summarize_bet_history,
    to_decimal,
)
from keeks_elote.comparison import (
    compare_backtests,
    compare_one_x_two_backtests,
    compare_portfolio_backtests,
    comparison_to_records,
    ledger_records,
)
from keeks_elote.data_handling import (
    load_csv,
    load_dataframe,
    load_one_x_two_csv,
    load_one_x_two_dataframe,
    prepare_data,
)
from keeks_elote.model_evaluation import (
    calculate_probabilities,
    calibration_table,
    compare_rating_systems,
    score_projections,
    score_projections_by_period,
)
from keeks_elote.multi_outcome_backtest import MultiOutcomeBacktest, one_x_two_probabilities
from keeks_elote.portfolio_backtest import WeeklyPortfolioBacktest
from keeks_elote.rating_arena import RatingArena
from keeks_elote.types import GameRecord, MatchupTuple, OneXTwoGameRecord, ProjectionRecord

# Set up logger for the keeks_elote library
logger = logging.getLogger(__name__)
logger.addHandler(logging.NullHandler())  # Default handler, does nothing unless configured

__all__ = [
    "Backtest",
    "GameRecord",
    "MatchupTuple",
    "MultiOutcomeBacktest",
    "OneXTwoGameRecord",
    "ProjectionRecord",
    "RatingArena",
    "WeeklyPortfolioBacktest",
    "american_to_decimal",
    "calculate_probabilities",
    "calibration_table",
    "compare_backtests",
    "compare_one_x_two_backtests",
    "compare_portfolio_backtests",
    "comparison_to_records",
    "ledger_records",
    "compare_rating_systems",
    "create_arena",
    "edge",
    "load_csv",
    "load_dataframe",
    "load_one_x_two_csv",
    "load_one_x_two_dataframe",
    "one_x_two_probabilities",
    "pnl",
    "prepare_data",
    "roi",
    "score_projections",
    "score_projections_by_period",
    "summarize_bet_history",
    "to_decimal",
]
