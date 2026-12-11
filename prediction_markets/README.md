# 🗳️ Prediction markets

Event contracts on Kalshi and Polymarket: binary payoffs that settle at 0 or 1, exchange settlement rules, and maker/taker fees that are large next to a one-cent tick. That fee structure is why every edge here died.

There are no strategy templates in this category yet. What is here are **14 tested edges**: bucket-sum and complete-set arbitrage, cross-venue Kalshi/Polymarket arbitrage, maker strategies and their adverse selection, and a calibrated weather forecast against market prices. None cleared its own fees.

- Tested edges: [failed_edges/](failed_edges/README.md)
- Full code, pre-registrations and data manifest: <https://github.com/Astralchemist/kalshi>

Templates are welcome: copy `_templates/strategy_template/` here and open a PR.
