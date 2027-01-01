Unreleased

**Added:**
 * `comparison_to_records` exports a scalar comparison table with evaluation settings
   and optional schedule counts. `ledger_records` labels each ledger entry with its
   configuration name. Both helpers accept all three backtest comparison formats.
 * `compare_one_x_two_backtests` and `compare_portfolio_backtests` extend the `compare_backtests`
   contract (fresh factory state, input order, no ranking, `RuntimeError` naming the
   configuration) to `MultiOutcomeBacktest` (recorded settlement by default) and
   `WeeklyPortfolioBacktest` (seedable). Rows carry opening/closing funds, `pnl`, `roi` and the
   engine's `bet_history`, with no `summary` for those ledger schemas.
 * `compare_backtests(data, configurations, *, period_to_start_betting=3,
   price_bets_at_true_odds=True)` runs `Backtest.run_explicit` once per binary staking
   configuration over one schedule. `configurations` maps labels to zero-argument factories
   returning a fresh `(arena, strategy, bankroll)`; rows (input order, no ranking) carry
   opening/closing funds, `pnl`, `roi`, the run summary (with failed-candidate counts and
   reasons) and that run's `bet_history`. A failing factory or run raises `RuntimeError`
   naming the configuration, with the original exception as its cause.
 * `compare_rating_systems(data, systems=None, arena_kwargs=None)` scores every named rating
   system's `run_and_project` forecasts on one dataset, each on a fresh arena, and returns
   rows sorted by log loss (`None` last, then `error` rows). Frozen-data protocol with no
   warm-up scoring cutoff; a system that raises is recorded as an `error` row.
 * `score_projections_by_period(projections, data)` returns `{period: {n, skipped, accuracy,
   log_loss, brier}}` and `calibration_table(projections, data, bins=10)` returns per-bin
   `{lo, hi, n, mean_predicted, observed_rate}` (empty bins kept with `n=0`, rates `None`),
   sharing `score_projections`' join logic. `score_projections` is unchanged.
 * `score_projections(projections, data)` scores `Backtest.run_and_project` forecasts against
   the recorded results: `n`, `skipped`, `accuracy`, `log_loss`, `brier`, and the raw
   `min_probability`/`max_probability` (so a reader can see whether the log-loss clamp
   binds). Projections with no matching recorded game are counted in `skipped`.
 * `load_one_x_two_csv` / `load_one_x_two_dataframe`: loaders for the 1X2 flow returning
   `Dict[int, List[OneXTwoGameRecord]]`, with the binary loaders' column-name stripping,
   blank/NaN handling and period parsing. `examples/epl_1x2.py` now uses the loader
   instead of its hand-rolled parser.

v0.4.0 — 2026-10-05

**Added:**
 * The weekly-portfolio layer: `WeeklyPortfolioBacktest` (`keeks_elote.portfolio_backtest`,
   exported from the package root) sizes each period's slate of games as one joint
   decision. The week's arena probabilities and posted moneylines become a keeks
   `BinaryBetsModel`, an allocator weights the whole slate at once, and one
   `AllocationSimulator` trial settles the week batch-net through the shared bankroll.
   Ratings update only after a week settles (no lookahead), games without a usable
   moneyline are rated but not bet, and seeded runs replay bit-exactly: a schedule
   whose every game carries a parseable `date` is rated at those times (kickoff order,
   calendar-based Glicko deviation decay) instead of elote's wall-clock default, whose
   microsecond timing noise otherwise compounds into the sampled settlements across
   processes. The weekly
   ledger carries stakes, the weight vector, settled returns, and running bankroll.
   `examples/cfb_weekly_portfolio.py` replays the committed 2017 CFB season through the
   per-bet Kelly baseline vs joint mean-variance and mean-CVaR allocators over identical
   weeks, and renders the bankroll-path comparison with keeks' allocation plot helpers.
 * The 1X2 public surface -- `MultiOutcomeBacktest`, `one_x_two_probabilities`, and
   `OneXTwoGameRecord` -- is now available directly from `keeks_elote`.
 * A Sphinx documentation site under `docs/`, on the keeks docs pattern: the wabi
   theme with grouped navigation (Examples and API Reference), one page per worked
   example with the weekly-portfolio bankroll-path chart embedded from
   `examples/output/`, and a hand-written API reference per module -- no autodoc, so
   the docs build never imports the package. A `docs` GitHub workflow builds it with
   Sphinx's `-W --keep-going` (any warning fails the build) and publishes to gh-pages
   on master.

**Changed:**
 * 1X2 settlement is exact by default: `MultiOutcomeBacktest.run_explicit` settles each game
   against its **recorded result** (`settlement="recorded"`) -- the realized leg comes from
   `home_score`/`away_score`, stakes are debited and the winning leg is credited `payoff * stake`
   directly on the bankroll -- matching the binary `Backtest`'s accounting, so `pnl`/`roi` compare
   across the two paths. The previous behaviour -- a leg drawn from the model's own book -- remains
   available as `settlement="simulated"` (`seed` is only meaningful there). An unknown `settlement`
   value raises `ValueError` before any rating or pricing work. The `bet_history` schema is unchanged.
 * keeks floor raised to `keeks[allocation]>=0.9.0,<0.10` -- the allocation extra ships
   scipy, so the mean-CVaR allocator works out of the box -- and the elote ceiling raised
   from `<1.4` to `<2`, verified by the full suite against elote 1.5.1. keeks 0.9.0's
   breaking renames are absorbed forward with no compatibility shims:
   `max_draw_down` to `max_transaction_loss`, `transaction_cost` to `transaction_cost_rate`,
   `add_funds` to `deposit`, and strategies' settlement hook is now
   `record_settlement(won, realized_returns)`.
 * 1X2 P&L is now comparable to the binary `Backtest`'s: keeks 0.9.0 fixed the
   multi-outcome settlement over-credit that inflated every 1X2 `pnl`/`roi` number (a
   fully hedged fair book used to print a risk-free 25-50% instead of breaking even).
   The stale warnings are gone, and the fair-book characterization test now asserts
   break-even, staying loud if the arithmetic ever drifts again.

**Fixed:**
 * `load_dataframe` reads each row under the same stripped column names it validates, so a
   whitespace-padded header resolves to the column it names instead of being stranded. A padded
   optional column (`winner_odds `) used to fall through as an unknown column, leaving the game
   with one odds side and silently unbettable; a padded required column (` period`) passed
   validation and then raised `period is missing`. `load_csv` already normalized its header this
    way, so the two loaders now agree.

v0.3.0 — 2026-09-08

The Phase 3 deepening of the surface, complete: the odds and edge layer, the `create_arena`
factory and hidden helpers on the package root, CSV/DataFrame ingestion with a second
end-to-end example, and — the headline — a rating-driven 1X2 backtest over keeks' multi-outcome
API. It is also the first release that installs from PyPI with nothing else: the dependency
floor rises to `keeks>=0.8.0`, the first keeks release carrying the `multi_outcome` API, so
the temporary install-from-git bridge is retired and `pip install keeks-elote` stands on its
own.

**Added:**
 * `edge(probability, decimal_odds)` computes a wager's expected value per unit staked --
   `p * (d - 1) - (1 - p)` -- so a model's win probability can be priced against the odds
   directly (`edge(0.5, 2.1)` is `0.05`).
 * `to_decimal(odds)` converts prices from either American or decimal format: a negative
   price or one of magnitude 100 or more is read as American, a price from 1.0 up to 100 as
   decimal, and a price that fits neither (between 0 and 1) is rejected. The backtest
   pricing path now reads every `winner_odds`/`loser_odds` value through it, so game records
   accept either format wherever American odds were accepted before; a price that fits
   neither format is skipped with a warning instead of being priced as a tiny American odd.
 * `pnl(bet_history)` and `roi(bet_history)` report a ledger's net profit and
   per-unit-staked return alongside `summarize_bet_history`.
 * `load_csv(path)` and `load_dataframe(df)` build the period-keyed game dict `prepare_data`
   consumes from a CSV file or a pandas-style DataFrame: required `period`/`winner`/`loser`
   columns, optional `winner_odds`/`loser_odds` prices and `winner_score`/`loser_score`
   margins, and extra columns carried through. Rows without recorded winner/loser labels are
   dropped with a warning and unparseable optional numbers drop just that field, while a row
   whose period is missing or non-integer raises a `ValueError` naming its line, so a corrupt
   schedule cannot load half-silently. `load_dataframe` needs no pandas import -- any object
   with `columns` and `to_dict(orient="records")` works.
 * A second end-to-end example, `examples/epl.py`, runs the real 2023-24 Premier League
   season (298 decisive matches with Bet365 closing prices, draws excluded -- the included
   `examples/data/epl_2023_24.csv` is from football-data.co.uk) through `load_csv`,
   `create_arena`, decimal-odds pricing, `edge`, and the `pnl`/`roi` metrics. It runs in CI
   through the same documented-examples test as `examples/cfb.py`.
 * `keeks_elote.multi_outcome_backtest.MultiOutcomeBacktest` backtests 1X2 (home, draw,
   away) markets through keeks' multi-outcome API. The arena's expected score expands into
   a full (home, draw, away) book via `one_x_two_probabilities`, with a Davidson-style draw
   term that peaks at rating parity; a keeks multi-outcome strategy (for example
   `MultiOutcomeKellyCriterion`) splits each game's stake across the legs at the game's own
   prices; and each game settles through its own one-trial `RepeatedMultiOutcomeSimulator`,
   so exactly one leg realizes per game and a seeded run replays deterministically. The
   recorded scores rate the teams -- drawn games rate as draws (outcome 0.5) -- but never
   decide a bet. Game records (`OneXTwoGameRecord`) name the sides positionally and carry
   optional `home_odds`/`draw_odds`/`away_odds` prices, consumed when all three are
   present; the ledger records the book, the stake fractions, the stakes, the realized leg,
   and the bankroll around every game, so `pnl`/`roi` reconcile with the closing balance.
   The module needs keeks' `multi_outcome` API, which first shipped in keeks 0.8.0 — the
   floor this release enforces — so it imports that API from its module path; keeks' package
   root does not re-export the multi-outcome surface.
 * A third end-to-end example, `examples/epl_1x2.py`, runs the 1X2 flow over a clearly
   synthetic, draw-inclusive ten-week season (`examples/data/epl_1x2_season.csv`,
   generated -- not real results, since the committed binary EPL fixture excludes draws),
   printing the realized-leg counts, the staked totals, and the `pnl`/`roi` summary.

v0.2.0
======

The first version published to PyPI — the v0.1.0 and v0.1.1 tags were cut but their trusted-publishing
runs were rejected before upload, so everything since v0.1.0 ships in this one distribution. It carries
the correctness fixes the release was gated on: no silent wrong stakes, no re-decided games, no silent
failures.

**Added:**
 * `bet_history` records the wagers a backtest actually placed — the stake, the settled profit, and
   the bankroll after settlement — so a run can be audited bet by bet.
 * Failed strategy evaluations are recorded too: each failure lands in `bet_history` with its reason,
   and `run_summary()` reports placed, failed, and skipped counts.
 * The glue surface is typed against real contracts: game and matchup records, structured
   projections, and exports from the package root. Integration tests run real elote arenas
   (Massey, Keener, Pythagorean) instead of test doubles.
 * Dependency governance: runtime bounds (`keeks>=0.3.0,<0.8`, `elote>=1.3.0,<1.4`), a committed
   `uv.lock`, and a weekly drift workflow that installs keeks and elote from their git default
   branches and runs the suite, attributing any failure to the dependency that drifted.

**Fixed:**
 * Every bet is priced through a freshly constructed strategy. Repricing through a shared instance
   let stateful strategies carry state between pricing calls inside a period and quietly request
   stakes they would never have asked for fresh.
 * Games are rated on the result that was recorded, not re-decided by the rating system, and settled
   outcomes are announced to stateful strategies — post-settlement state now agrees with what
   actually happened.

**Packaging:**
 * The publish workflow declares a named `pypi` GitHub environment, giving the PyPI trusted
   publisher a deterministic claim set. The earlier tag publishes failed as `invalid-publisher`
   because no matching publisher was registered on PyPI.

v0.1.1
======

**Added:**
 * Game scores are forwarded to the rating arena, so margin-aware rating systems (Massey,
   Keener, Pythagorean) see the margin and not just who won. A game carrying `winner_score`
   and `loser_score` is passed through as elote's full matchup tuple; a game without them
   keeps the plain two-element form the win/loss systems expect. A score that is missing,
   unparseable, or that contradicts the recorded winner (a `0-0` placeholder, for instance)
   falls back to the result alone with a warning, rather than failing the run or reporting a
   tie margin that never happened.

**Fixed:**
 * A period's *total* exposure is now capped by `percent_bettable`, rather than each bet
   being clamped against the funds still live when it is placed. A strategy quoting a
   fraction per game cannot know how many other games it is being asked about, so a
   confident week routinely requested several times the bankroll; the earliest games then
   consumed everything and the rest were staked from the scraps. Requested stakes that
   exceed the budget are scaled down proportionally, preserving the relative sizing the
   strategy asked for.

v0.1.0
======

First release. `keeks-elote` couples a rating system to a bankroll strategy: `elote` produces the
probabilities, market odds set the price, the gap between them is the edge, and a `keeks` strategy
turns that edge into a stake.

**Added:**
 * `RatingArena`, a protocol for any rating source that can run a tournament and report an expected score
 * `Backtest.run_explicit` and `Backtest.run_and_project`, which walk a period-keyed history, update
   ratings on settled results, then price the next period's bets from those ratings
 * American moneyline conversion in both directions, with invalid odds rejected before a strategy sees them
 * Bets sized from one snapshot of the opening bankroll, so wagers inside a period do not compound off each other
 * Stakes placed at the fraction the strategy actually quoted
 * A college football example (`examples/cfb.py`) running the whole stack on real season data

**Packaging:**
 * Requires Python 3.10 or newer, tested through 3.14
 * Requires `elote>=1.2.0` and `keeks>=0.3.0`
 * A mypy gate and ruff lint run in CI
