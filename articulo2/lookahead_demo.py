"""Demo: how a one-line look-ahead bug and missing fees inflate a BTC SMA backtest.
Data: Kraken XBTUSD daily closes (full-history OHLCVT, fetched 24/12/2026)."""
import csv, math, sys
from datetime import datetime, timezone, date

def load(path):
    rows = []
    for r in csv.reader(open(path)):
        rows.append((datetime.fromtimestamp(int(r[0]), timezone.utc).date(), float(r[4])))
    return rows

def backtest(series, n, fee, start, lookahead):
    c = [x[1] for x in series]
    sig = [1 if n == 0 else 1 if i >= n - 1 and c[i] > sum(c[i-n+1:i+1]) / n else 0 for i in range(len(c))]
    eq, peak, mdd, prev, rets, trades = 1.0, 1.0, 0.0, 0, [], 0
    for i in range(1, len(c) - 1):
        if series[i][0] < start:
            continue
        if lookahead:   # BUG: signal uses close[i], return also ends at close[i]
            pos, r_mkt = sig[i], c[i] / c[i-1] - 1
        else:           # correct: decided on close[i-1], held from close[i] to close[i+1]
            pos, r_mkt = sig[i-1], c[i+1] / c[i] - 1
        r = pos * r_mkt - abs(pos - prev) * fee
        trades += abs(pos - prev); prev = pos
        eq *= 1 + r; peak = max(peak, eq); mdd = min(mdd, eq / peak - 1); rets.append(r)
    yrs = len(rets) / 365
    m = sum(rets) / len(rets); sd = math.sqrt(sum((x-m)**2 for x in rets) / (len(rets)-1))
    return dict(cagr=round((eq ** (1/yrs) - 1) * 100, 1), sharpe=round(m/sd*math.sqrt(365), 2),
                mdd=round(mdd*100, 1), trades=trades)

if __name__ == '__main__':
    s = load(sys.argv[1])
    start = date(2020, 1, 1)
    for n in (20, 50, 100):
        for la in (True, False):
            for fee in (0.0, 0.004):
                print(n, 'lookahead' if la else 'correct  ', fee, backtest(s, n, fee, start, la))
    print('buy&hold', backtest(s, 0, 0.0, start, False))
