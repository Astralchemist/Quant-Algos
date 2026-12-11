# ArbiterLabs · Quant-Algos

**92 trading edges, tested at real retail costs. 0 survived cleanly.**
This repo publishes every one of them: the claim, the test, the numbers, why it died, and the code to rerun it. It also includes a library of 88 strategy templates.

[![Edges tested](https://img.shields.io/badge/edges_tested-92-informational)](failed_edges/README.md)
[![Pre-registered](https://img.shields.io/badge/pre--registered-28-blue)](failed_edges/README.md)
[![Configs searched](https://img.shields.io/badge/configs_searched-~2.0M-blue)](failed_edges/README.md)
[![Engines](https://img.shields.io/badge/engines-3-blue)](failed_edges/_engines/leanv/README.md)
[![Testing log](https://img.shields.io/badge/testing_log-issues-orange)](https://github.com/Astralchemist/Quant-Algos/issues?q=label%3Atesting-log)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

---

## The numbers

| | |
|---|---|
| Edges tested | **92**: 50 FX, 14 prediction-market (Kalshi), 9 vendor systems, 8 BTC perpetuals, 7 gold/silver (Dukascopy ticks), 4 other |
| Verdicts | **85 dead**, 5 shelved, 1 pending, 1 passed with caveats (crypto funding carry) |
| Configurations searched | **about 2.0 million** in total; the largest single search was 1,000,000 configs |
| Trials counted for the deflated Sharpe | **511,900** across 34 metric batteries (median 1,445 per edge) |
| Pre-registered with a sealed holdout | **28** edges, rules frozen before the holdout data was opened |
| Trades scored | **336,300** across 31 batteries, median 15 years of data (up to 20) |
| Engines | our Python simulators, QuantConnect LEAN (181 backtests) and LEAN-V (custom-made model), our Rust variant of LEAN (3,087 backtests, 1,008 robustness reports) |

## Every multi-pair algo at a glance

Each panel is one algo traded on several FX pairs, run on a **$10,000 account at 1% risk per trade**, compounding. Same axes everywhere, so you can compare them at a glance. Orange is net of real costs, blue is gross. Click through to any edge for its full profile.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/algos_10k-dark.png">
  <img alt="Small multiples: each multi-pair FX algo on a $10,000 account at 1% risk per trade, net and gross equity over time on a shared log scale, sorted by final balance." src="docs/img/algos_10k.png" width="100%">
</picture>

## Why they died

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/failure_modes-dark.png">
  <img alt="Bar chart of primary failure modes across the 92 edges: NOSIG 33, COST 27, STRUCT 9, SELECT 8, REVERSED 5, BUG 4, POWER 4, DECAY 1." src="docs/img/failure_modes.png" width="100%">
</picture>

| Failure mode | Edges | What it means |
|---|---:|---|
| `NOSIG` | 33 | No signal: indistinguishable from a random-direction twin, even before costs |
| `COST` | 27 | Real gross edge, smaller than spread + commission + slippage + swap |
| `STRUCT` | 9 | The structure kills it: queue position, fills, grid or martingale tails, settlement rules |
| `SELECT` | 8 | It only looked good because it was the best of many tries; it failed on fresh data |
| `REVERSED` | 5 | The effect is real but runs the other way |
| `BUG` | 4 | The "edge" was a bug in our own simulator ([dated in the testing log](https://github.com/Astralchemist/Quant-Algos/issues?q=label%3Atesting-log)) |
| `POWER` | 4 | Too little data to tell either way; shelved, not dead |
| `DECAY` | 1 | It worked once and stopped |

Definitions and examples: [docs/FAILURE_MODES.md](docs/FAILURE_MODES.md).

## What the metric battery says

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/sharpe_dsr-dark.png">
  <img alt="Scatter of Sharpe ratio against deflated Sharpe for each metric battery. Only four vendor track records and one in-sample search candidate clear 0.95, and all five died." src="docs/img/sharpe_dsr.png" width="100%">
</picture>

Each edge with enough trades gets the same 101-metric battery: LEAN's own statistics plus the checks LEAN doesn't compute. Across the 40 full batteries:

| Metric | Result |
|---|---|
| Sharpe > 0 (annualised, monthly) | 20 of 35, median **0.21** |
| Profit factor > 1 | 20 of 31, median **1.00** |
| Expectancy, net | median **+0.006 R per trade**, i.e. zero |
| Newey-West t > 2 (monthly) | 13 of 35 |
| Deflated Sharpe ≥ 0.95 | **5 of 34** |
| Probability of backtest overfitting (CSCV) | median 0.02, worst 0.77 |
| Max drawdown | median 24.5% |

The 5 that clear the deflated Sharpe are the most useful lesson here. Four are **vendor track records** that were picked from a screen because they already looked good. The fifth is an **in-sample search candidate** whose own random-direction twin scored almost as well (t 8.23 against 8.62). All five still died: the vendors from grid and martingale tail risk, costs or decay, and the candidate because its edge had no direction. A Sharpe ratio, even a deflated one, cannot see those risks.

## How every edge is tested

- **Real costs.** For FX: observed bid/ask spread, $7 per lot commission, 0.15 pip slippage per side, and swap with the correct sign. Kalshi and crypto use each venue's published fees. A random-direction twin runs alongside to show what costs alone do.
- **Pre-registration.** Rules, splits and pass criteria are written down (and usually hashed) before the holdout is opened. A failed variant is dropped, not tuned.
- **Power checks.** We plant a known edge to test whether the rule could have detected a real one. A "0 survivors" result is only reported once the test is shown to have the power to find one.
- **Overfitting statistics.** Deflated Sharpe counts every trial; we also report PBO (CSCV), Newey-West t and block-bootstrap confidence intervals.
- **Three engines.** Our simulators, stock LEAN and LEAN-V must agree on the sign of an edge. Where they disagree, the profile explains why (most often how stops fill on H1 bars).

## Repo layout

```
<category>/                    strategy templates for that category
  failed_edges/<edge>/         edges of that type we tested: profile, evidence, metrics,
                               reproduce scripts, 3D chart (84 edges across 11 categories)
prediction_markets/            14 tested Kalshi edges (no templates yet)
smart_money_concepts/          5 tested ICT/SMC edges (no templates)
failed_edges/                  master index of all 92, plus 8 cross-cutting edges (simulator bugs, vendor screen)
  _engines/                    LEAN cross-check and LEAN-V (custom-made model) results
  _common/                     helpers for the reproduce scripts
_shared/metrics/               the metric battery (failed_edges_battery.py) and report tools
docs/                          FAILURE_MODES.md plus the strategy, maths and backtesting guides
_templates/                    strategy_template/ and failed_edge_template/
```

Start with the [master index](failed_edges/README.md). It is grouped by holding period, from sub-second to weekly. [CIRCLES.md](failed_edges/CIRCLES.md) groups the same edges by trading community (ICT/SMC, MyFxBook vendors, prop-firm scalpers and so on).

## Strategy categories

88 self-contained templates, each with `strategy.py`, `backtest.py`, `config.yaml` and a README. They are **starting points for building a strategy, not validated edges**: none of them has been through the testing protocol above. If you run one through that protocol, open a PR with the result, including a failure.

<details><summary><b>📊 Mean reversion</b> (11 templates, 25 failed edges)</summary>

[bollinger bands reversion](mean_reversion/bollinger_bands_reversion/) · [bollinger mean reversion](mean_reversion/bollinger_mean_reversion/) · [ornstein uhlenbeck](mean_reversion/ornstein_uhlenbeck/) · [pairs trading cointegration](mean_reversion/pairs_trading_cointegration/) · [pairs trading statistical](mean_reversion/pairs_trading_statistical/) · [q1500 mean reversion](mean_reversion/q1500_mean_reversion/) · [rsi2 spy tlt strategy](mean_reversion/rsi2_spy_tlt_strategy/) · [rsi2 strategy](mean_reversion/rsi2_strategy/) · [rsi threshold](mean_reversion/rsi_threshold/) · [short term](mean_reversion/short_term/) · [zscore mean reversion](mean_reversion/zscore_mean_reversion/)

**[25 tested and failed](mean_reversion/failed_edges/)**

</details>
<details><summary><b>🚀 Momentum</b> (10 templates, 9 failed edges)</summary>

[awesome oscillator](momentum/awesome_oscillator/) · [dual momentum](momentum/dual_momentum/) · [ma cross](momentum/ma_cross/) · [macd crossover enhanced](momentum/macd_crossover_enhanced/) · [macd oscillator](momentum/macd_oscillator/) · [momentum breakout](momentum/momentum_breakout/) · [rate of change momentum](momentum/rate_of_change_momentum/) · [relative strength rotation](momentum/relative_strength_rotation/) · [rsi divergence](momentum/rsi_divergence/) · [rsi pattern recognition](momentum/rsi_pattern_recognition/)

**[9 tested and failed](momentum/failed_edges/)**

</details>
<details><summary><b>📈 Trend following</b> (11 templates, 5 failed edges)</summary>

[adaptive moving average](trend_following/adaptive_moving_average/) · [donchian breakout](trend_following/donchian_breakout/) · [dual thrust](trend_following/dual_thrust/) · [heikin ashi](trend_following/heikin_ashi/) · [keltner channel breakout](trend_following/keltner_channel_breakout/) · [london breakout](trend_following/london_breakout/) · [moving average crossover](trend_following/moving_average_crossover/) · [parabolic sar trend](trend_following/parabolic_sar_trend/) · [shooting star](trend_following/shooting_star/) · [supertrend strategy](trend_following/supertrend_strategy/) · [turtle trading](trend_following/turtle_trading/)

**[5 tested and failed](trend_following/failed_edges/)**

</details>
<details><summary><b>🔀 Statistical arbitrage</b> (5 templates, 6 failed edges)</summary>

[basket trading](statistical_arbitrage/basket_trading/) · [cross exchange arb](statistical_arbitrage/cross_exchange_arb/) · [etf arbitrage](statistical_arbitrage/etf_arbitrage/) · [index arbitrage](statistical_arbitrage/index_arbitrage/) · [pairs trading ml](statistical_arbitrage/pairs_trading_ml/)

**[6 tested and failed](statistical_arbitrage/failed_edges/)**

</details>
<details><summary><b>🏦 Market making</b> (4 templates, 2 failed edges)</summary>

[adaptive spread mm](market_making/adaptive_spread_mm/) · [avellaneda stoikov](market_making/avellaneda_stoikov/) · [basic market maker](market_making/basic_market_maker/) · [inventory based mm](market_making/inventory_based_mm/)

**[2 tested and failed](market_making/failed_edges/)**

</details>
<details><summary><b>🤖 Machine learning</b> (7 templates)</summary>

[ensemble voting strategy](machine_learning/ensemble_voting_strategy/) · [lstm price prediction](machine_learning/lstm_price_prediction/) · [neural network trading](machine_learning/neural_network_trading/) · [random forest classifier](machine_learning/random_forest_classifier/) · [reinforcement learning dqn](machine_learning/reinforcement_learning_dqn/) · [transformer price forecast](machine_learning/transformer_price_forecast/) · [xgboost signal generator](machine_learning/xgboost_signal_generator/)

</details>
<details><summary><b>📉 Options</b> (6 templates)</summary>

[covered call wheel](options/covered_call_wheel/) · [delta neutral hedging](options/delta_neutral_hedging/) · [gamma scalping](options/gamma_scalping/) · [iron condor systematic](options/iron_condor_systematic/) · [straddle systematic](options/straddle_systematic/) · [volatility arbitrage](options/volatility_arbitrage/)

</details>
<details><summary><b>💨 Volatility</b> (7 templates)</summary>

[garch volatility trading](volatility/garch_volatility_trading/) · [implied vs realized](volatility/implied_vs_realized/) · [vix calculator](volatility/vix_calculator/) · [vix mean reversion](volatility/vix_mean_reversion/) · [volatility breakout](volatility/volatility_breakout/) · [volatility regime switching](volatility/volatility_regime_switching/) · [volatility rsi](volatility/volatility_rsi/)

</details>
<details><summary><b>⚡ High frequency</b> (4 templates, 4 failed edges)</summary>

[latency arbitrage](high_frequency/latency_arbitrage/) · [microstructure alpha](high_frequency/microstructure_alpha/) · [order flow imbalance](high_frequency/order_flow_imbalance/) · [queue position strategy](high_frequency/queue_position_strategy/)

**[4 tested and failed](high_frequency/failed_edges/)**

</details>
<details><summary><b>📰 Sentiment</b> (4 templates)</summary>

[fear greed index](sentiment/fear_greed_index/) · [news sentiment nlp](sentiment/news_sentiment_nlp/) · [put call ratio sentiment](sentiment/put_call_ratio_sentiment/) · [social media sentiment](sentiment/social_media_sentiment/)

</details>
<details><summary><b>📅 Seasonal / calendar</b> (5 templates, 6 failed edges)</summary>

[day of week effect](seasonal_calendar/day_of_week_effect/) · [earnings drift](seasonal_calendar/earnings_drift/) · [holiday effect](seasonal_calendar/holiday_effect/) · [month end rebalancing](seasonal_calendar/month_end_rebalancing/) · [sector rotation seasonal](seasonal_calendar/sector_rotation_seasonal/)

**[6 tested and failed](seasonal_calendar/failed_edges/)**

</details>
<details><summary><b>🌐 Multi-asset</b> (9 templates, 4 failed edges)</summary>

[black litterman allocation](multi_asset/black_litterman_allocation/) · [core satellite](multi_asset/core_satellite/) · [hierarchical risk parity](multi_asset/hierarchical_risk_parity/) · [momentum across assets](multi_asset/momentum_across_assets/) · [monte carlo simulation](multi_asset/monte_carlo_simulation/) · [oil money currency](multi_asset/oil_money_currency/) · [ore money currency](multi_asset/ore_money_currency/) · [risk parity portfolio](multi_asset/risk_parity_portfolio/) · [smart farmers commodity](multi_asset/smart_farmers_commodity/)

**[4 tested and failed](multi_asset/failed_edges/)**

</details>
<details><summary><b>🧪 Experimental</b> (5 templates, 4 failed edges)</summary>

[alternative data signals](experimental/alternative_data_signals/) · [bayesian optimization](experimental/bayesian_optimization/) · [genetic algorithm evolved](experimental/genetic_algorithm_evolved/) · [neural architecture search](experimental/neural_architecture_search/) · [quantum inspired optimization](experimental/quantum_inspired_optimization/)

**[4 tested and failed](experimental/failed_edges/)**

</details>
<details><summary><b>💰 Smart Money Concepts</b> (0 templates, 5 failed edges)</summary>

No templates yet.

**[5 tested and failed](smart_money_concepts/failed_edges/)**

</details>
<details><summary><b>🗳️ Prediction markets</b> (0 templates, 14 failed edges)</summary>

No templates yet.

**[14 tested and failed](prediction_markets/failed_edges/)**

</details>

Each category's `failed_edges/` holds the edges of that type that we tested at real costs; none survived.

```bash
git clone https://github.com/Astralchemist/Quant-Algos.git
cd Quant-Algos && pip install -r requirements-base.txt
cd mean_reversion/pairs_trading_cointegration && pip install -r requirements.txt
python backtest.py
```

## Testing log

Every problem we hit while testing is a **dated issue, closed with its fix**: simulator bugs, data loss, look-ahead, engine mismatches. Browse them under [`testing-log`](https://github.com/Astralchemist/Quant-Algos/issues?q=label%3Atesting-log).

## Contributing

- **A failed edge:** copy [`_templates/failed_edge_template/`](_templates/failed_edge_template/README.md). Fill in the claim, the test and the numbers, and assign a failure code.
- **A strategy template:** copy `_templates/strategy_template/` into its category.
- See [CONTRIBUTING.md](CONTRIBUTING.md).

## Disclaimer

For research and education only. Nothing here is investment advice. Every edge in `failed_edges/` lost money or showed no edge after costs; that is the point of the folder. Trading involves substantial risk of loss.

MIT License. See [LICENSE](LICENSE).
