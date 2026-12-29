"""Pin the package root's public surface: the documented re-exports and ``__all__``.

The re-export set is the documented public API -- the classes the README's
quickstart uses plus the working helpers the docs name -- so a rename that
documentation does not follow fails here, and an accidental addition to or
removal from the surface fails loudly too. This follows the pattern of keeks
#92, where tests assert the exact public surface.
"""

import keeks_elote
from keeks_elote import (
    arena_factory,
    backtest,
    comparison,
    data_handling,
    model_evaluation,
    multi_outcome_backtest,
    portfolio_backtest,
    rating_arena,
    types,
)

PINNED_SURFACE = [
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


def test_all_is_the_pinned_surface():
    """__all__ is exactly the documented surface, in order -- no drift, no stowaways."""
    assert keeks_elote.__all__ == PINNED_SURFACE


def test_all_names_resolve():
    for name in keeks_elote.__all__:
        assert getattr(keeks_elote, name) is not None, name


def test_reexports_are_the_source_objects():
    """Each root export is the same object the defining module binds, not a copy."""
    assert keeks_elote.Backtest is backtest.Backtest
    assert keeks_elote.american_to_decimal is backtest.american_to_decimal
    assert keeks_elote.summarize_bet_history is backtest.summarize_bet_history
    assert keeks_elote.edge is backtest.edge
    assert keeks_elote.pnl is backtest.pnl
    assert keeks_elote.roi is backtest.roi
    assert keeks_elote.to_decimal is backtest.to_decimal
    assert keeks_elote.prepare_data is data_handling.prepare_data
    assert keeks_elote.load_csv is data_handling.load_csv
    assert keeks_elote.load_dataframe is data_handling.load_dataframe
    assert keeks_elote.calculate_probabilities is model_evaluation.calculate_probabilities
    assert keeks_elote.compare_backtests is comparison.compare_backtests
    assert keeks_elote.compare_one_x_two_backtests is comparison.compare_one_x_two_backtests
    assert keeks_elote.compare_portfolio_backtests is comparison.compare_portfolio_backtests
    assert keeks_elote.comparison_to_records is comparison.comparison_to_records
    assert keeks_elote.ledger_records is comparison.ledger_records
    assert keeks_elote.compare_rating_systems is model_evaluation.compare_rating_systems
    assert keeks_elote.create_arena is arena_factory.create_arena
    assert keeks_elote.MultiOutcomeBacktest is multi_outcome_backtest.MultiOutcomeBacktest
    assert keeks_elote.one_x_two_probabilities is multi_outcome_backtest.one_x_two_probabilities
    assert keeks_elote.WeeklyPortfolioBacktest is portfolio_backtest.WeeklyPortfolioBacktest
    assert keeks_elote.RatingArena is rating_arena.RatingArena
    assert keeks_elote.GameRecord is types.GameRecord
    assert keeks_elote.MatchupTuple is types.MatchupTuple
    assert keeks_elote.OneXTwoGameRecord is types.OneXTwoGameRecord
    assert keeks_elote.ProjectionRecord is types.ProjectionRecord
