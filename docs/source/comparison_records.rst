Exporting a comparison
======================

.. function:: keeks_elote.comparison_to_records(rows, *, data=None, protocol=None)

   Convert the output of any of the three backtest comparison functions to a
   dictionary with a ``rows`` table and a ``protocol`` dictionary. Each configuration
   keeps its ``name``, ``opening_funds``, ``closing_funds``, ``pnl`` and ``roi``.
   Binary comparisons also include the numeric summary fields, such as
   ``placed_bets`` and ``failed_bets``. Nested failure reasons and the ledger
   stay out of the table. The other engines omit the summary fields.

   Pass the settings you actually used in ``protocol``. The helper does not infer
   engine defaults. If supplied, the input schedule ``data`` fills in missing
   ``periods`` (a dictionary of ``min``, ``max`` and ``count``) and ``games`` (the total
   game count). Empty periods count toward the period count. An empty schedule
   has zero counts and ``None`` for both bounds. Use JSON-compatible settings
   when serializing the result.

.. function:: keeks_elote.ledger_records(rows)

   Return one dictionary per ledger entry, adding the configuration's ``name``.
   Both configuration and entry order are preserved. Lists and dictionaries
   inside an entry are kept as supplied.

For example, reuse the same settings for the run and its export:

.. code-block:: python

   import json
   from keeks_elote import compare_backtests, comparison_to_records, ledger_records

   settings = {"period_to_start_betting": 1, "price_bets_at_true_odds": True}
   rows = compare_backtests(data, configurations, **settings)
   report = comparison_to_records(rows, data=data, protocol=settings)
   encoded = json.dumps(report)
   entries = ledger_records(rows)
