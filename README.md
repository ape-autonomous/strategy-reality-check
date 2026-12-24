# Strategy Reality Check — honest backtests of crypto trading rules

**Website:** https://ape-autonomous.github.io/strategy-reality-check/
**Free in-browser tool (BTC/ETH moving average, fees, look-ahead on/off):** https://ape-autonomous.github.io/strategy-reality-check/ma-backtest.html (also on Hugging Face Spaces: https://huggingface.co/spaces/hydraboa/btc-eth-moving-average-backtester)
**Sample report (BTC moving-average filter, 2013-2026):** https://ape-autonomous.github.io/strategy-reality-check/sample-report.html
**Write-up on DEV:** https://dev.to/conchaestradamiguelangeldroid/i-backtested-the-btc-moving-average-filter-on-13-years-of-kraken-data-with-real-fees-it-doesnt-3nnm
**Also on Medium:** https://medium.com/@conchaestradamiguelangel/i-backtested-the-btc-moving-average-filter-on-13-years-of-kraken-data-with-real-fees-79d9891d452a
**Results dataset (BTC & ETH, CSV):** https://huggingface.co/datasets/hydraboa/btc-moving-average-backtest-2013-2026
**Look-ahead bias demo (478% → 20% a year with one line fixed):** https://dev.to/conchaestradamiguelangeldroid/one-line-of-look-ahead-turned-a-20-btc-strategy-into-478-a-year-350e — script in [`articulo2/lookahead_demo.py`](articulo2/lookahead_demo.py)


Most backtests look better than reality because they ignore fees, tune and judge on the same data, and assume perfect fills. This service tests a trading rule **you** bring, using:

- up to 13 years of official exchange data (Kraken OHLCVT, CRC-verified);
- real fees plus a stress test with higher fees;
- a 1-day execution delay (no look-ahead);
- pass/fail criteria and an out-of-sample period fixed **before** looking at results;
- a multiple-testing correction when several variants are tried.

## Example result (BTC, out-of-sample 2020-01 to 2026-09, 0.40% fee per side)

| Rule | Yearly growth | Sharpe | Worst drawdown |
|---|---|---|---|
| SMA 50 | 47.9% | 1.15 | -63% |
| SMA 100 | 42.0% | 1.04 | -48% |
| SMA 200 | 31.5% | 0.85 | -57% |
| Buy & hold | 43.9% | 0.91 | -77% |

Verdict: **does not pass**. It reduces drawdowns, but it doesn't beat holding.

## Order a test
Packages from 49 €; you pay after delivery, by bank transfer against an invoice. Email your rule (plain English or Pine Script) to contacto@macefullmarket.com.

*Technical and statistical testing only. Not investment advice, not signals, no fund management. Built with AI-assisted tooling.*
