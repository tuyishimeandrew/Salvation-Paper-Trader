# Project Salvation - FX paper trading

Start: 2026-12-07 UTC | updated: 2026-12-09 04:51 UTC
All figures NET of costs (pips). CORE = researched pairs; EXTENDED = added pairs with assumed costs.
Full decision log: logs/last_run.txt, logs/run_log_YYYY-MM.txt, logs/decisions.csv

## CORE - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |    RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|------:|----------------:|------------------:|-------------:|
| REVERSAL                  |        2 |           50 |          35.5  |            -0.8 | 44.38 |           44.38 |             17.35 |         34.7 |
| REV_SMART                 |        2 |           50 |          38.5  |            -0.8 | 48.12 |           48.12 |             18.85 |         37.7 |
| REV_NOROLL                |        2 |           50 |          35.5  |            -0.8 | 44.38 |           44.38 |             17.35 |         34.7 |
| BASELINE 50/50 (weighted) |        2 |           50 |          17.75 |            -0.4 | 44.38 |           44.38 |              8.68 |         17.4 |

## CORE - total net pips at 2x costs

| sleeve     |   net_2x |
|:-----------|---------:|
| REVERSAL   |     32.6 |
| REV_SMART  |     35.6 |
| REV_NOROLL |     32.6 |

## EXTENDED - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |        8 |         50   |          14.45 |          -10.95 | 1.32 |            1.32 |              1.75 |         14   |
| REV_Z2                    |        4 |         50   |          11.05 |           -4.05 | 2.73 |            2.73 |              3.5  |         14   |
| REV_SMART                 |        8 |         50   |          17.78 |          -10.95 | 1.62 |            1.62 |              3.41 |         27.3 |
| REV_NOROLL                |        8 |         50   |          18.83 |           -9.95 | 1.89 |            1.89 |              4.44 |         35.5 |
| ASIA_BREAKOUT_30_45       |        7 |         42.9 |          11.84 |           -9.1  | 1.3  |            0.98 |             -0.12 |         -0.9 |
| BASELINE 50/50 (weighted) |        8 |         50   |           7.22 |           -5.48 | 1.32 |            1.32 |              0.87 |          7   |

## EXTENDED - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |     -4.2 |
| REV_Z2              |      5.8 |
| REV_SMART           |      9.1 |
| REV_NOROLL          |     17.3 |
| ASIA_BREAKOUT_30_45 |    -14.6 |

## Total net pips by pair

| pair   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |
|:-------|----------------------:|-----------:|-------------:|------------:|---------:|
| AUDNZD |                 nan   |       -6.2 |         -6.2 |        -6.2 |     -6.2 |
| AUDUSD |                 -14.1 |      nan   |        nan   |       nan   |    nan   |
| EURAUD |                 nan   |      -20.1 |        -20.1 |       -20.1 |    nan   |
| EURCAD |                 nan   |       17.1 |         23.8 |        17.1 |     17.1 |
| EURCHF |                   8.1 |       -9.1 |        -11.6 |        -9.1 |    nan   |
| EURGBP |                 nan   |        5   |         15.8 |         5   |      5   |
| EURNZD |                 -10.1 |      nan   |        nan   |       nan   |    nan   |
| EURUSD |                 nan   |       -0.8 |         -0.8 |        -0.8 |    nan   |
| GBPCHF |                 nan   |        3.3 |          3.3 |         3.3 |    nan   |
| GBPNZD |                 nan   |       32.4 |         32.4 |        45.7 |    nan   |
| NZDCAD |                  17.2 |       -8.4 |         -1.9 |        -8.4 |     -1.9 |
| NZDCHF |                   0   |      nan   |        nan   |       nan   |    nan   |
| NZDUSD |                  -2   |      nan   |        nan   |       nan   |    nan   |
| USDCAD |                 nan   |       35.5 |         35.5 |        38.5 |    nan   |

## Exit reasons

| sleeve              |   MEAN |   TIME |
|:--------------------|-------:|-------:|
| ASIA_BREAKOUT_30_45 |      0 |      7 |
| REVERSAL            |      0 |     10 |
| REV_NOROLL          |      0 |     10 |
| REV_SMART           |      2 |      8 |
| REV_Z2              |      0 |      4 |

## Net pips by month (CORE)

| month   |   REVERSAL |   REV_NOROLL |   REV_SMART |
|:--------|-----------:|-------------:|------------:|
| 2026-12 |       34.7 |         34.7 |        37.7 |

## Open 4h positions: 34
(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)