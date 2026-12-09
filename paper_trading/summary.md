# Project Salvation - FX paper trading

Start: 2026-12-07 UTC | updated: 2026-12-09 19:02 UTC
All figures NET of costs (pips). CORE = researched pairs; EXTENDED = added pairs with assumed costs.
Full decision log: logs/last_run.txt, logs/run_log_YYYY-MM.txt, logs/decisions.csv

## CORE - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |     RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-------:|----------------:|------------------:|-------------:|
| REVERSAL                  |        2 |           50 |          35.5  |            -0.8 |  44.38 |           44.38 |             17.35 |         34.7 |
| REV_SMART                 |        2 |           50 |          38.5  |            -0.8 |  48.12 |           48.12 |             18.85 |         37.7 |
| REV_NOROLL                |        2 |           50 |          35.5  |            -0.8 |  44.38 |           44.38 |             17.35 |         34.7 |
| ASIA_BREAKOUT_30_45       |        1 |            0 |         nan    |           -15.5 | nan    |            0    |            -15.5  |        -15.5 |
| BASELINE 50/50 (weighted) |        2 |           50 |          17.75 |            -0.4 |  44.38 |           44.38 |              8.68 |         17.4 |

## CORE - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |     32.6 |
| REV_SMART           |     35.6 |
| REV_NOROLL          |     32.6 |
| ASIA_BREAKOUT_30_45 |    -16.5 |

## EXTENDED - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |       10 |         40   |          14.45 |           -9.17 | 1.58 |            1.05 |              0.28 |          2.8 |
| REV_Z2                    |        4 |         50   |          11.05 |           -4.05 | 2.73 |            2.73 |              3.5  |         14   |
| REV_SMART                 |       10 |         40   |          17.78 |           -9.17 | 1.94 |            1.29 |              1.61 |         16.1 |
| REV_NOROLL                |       10 |         40   |          18.83 |           -8.5  | 2.21 |            1.48 |              2.43 |         24.3 |
| ASIA_BREAKOUT_30_45       |       11 |         54.5 |          24.36 |          -13.68 | 1.78 |            2.14 |              7.07 |         77.8 |
| BASELINE 50/50 (weighted) |       10 |         40   |           7.22 |           -4.58 | 1.58 |            1.05 |              0.14 |          1.4 |

## EXTENDED - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |    -20.6 |
| REV_Z2              |      5.8 |
| REV_SMART           |     -7.3 |
| REV_NOROLL          |      0.9 |
| ASIA_BREAKOUT_30_45 |     56   |

## Total net pips by pair

| pair   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |
|:-------|----------------------:|-----------:|-------------:|------------:|---------:|
| AUDNZD |                 nan   |       -6.2 |         -6.2 |        -6.2 |     -6.2 |
| AUDUSD |                 -14.1 |      nan   |        nan   |       nan   |    nan   |
| CADJPY |                 -32   |      nan   |        nan   |       nan   |    nan   |
| CHFJPY |                  35.2 |      nan   |        nan   |       nan   |    nan   |
| EURAUD |                 nan   |      -20.1 |        -20.1 |       -20.1 |    nan   |
| EURCAD |                 nan   |       17.1 |         23.8 |        17.1 |     17.1 |
| EURCHF |                   8.1 |       -9.1 |        -11.6 |        -9.1 |    nan   |
| EURGBP |                 nan   |        5   |         15.8 |         5   |      5   |
| EURJPY |                  32.6 |      nan   |        nan   |       nan   |    nan   |
| EURNZD |                 -10.1 |      nan   |        nan   |       nan   |    nan   |
| EURUSD |                 nan   |       -0.8 |         -0.8 |        -0.8 |    nan   |
| GBPCHF |                 nan   |       -2   |         -2   |        -2   |    nan   |
| GBPJPY |                  42.8 |      nan   |        nan   |       nan   |    nan   |
| GBPNZD |                 nan   |       32.4 |         32.4 |        45.7 |    nan   |
| NZDCAD |                  17.2 |       -8.4 |         -1.9 |        -8.4 |     -1.9 |
| NZDCHF |                   0   |       -5.9 |         -5.9 |        -5.9 |    nan   |
| NZDUSD |                  -2   |      nan   |        nan   |       nan   |    nan   |
| USDCAD |                 nan   |       35.5 |         35.5 |        38.5 |    nan   |
| USDJPY |                 -15.5 |      nan   |        nan   |       nan   |    nan   |

## Exit reasons

| sleeve              |   MEAN |   STOP |   TARGET |   TIME |
|:--------------------|-------:|-------:|---------:|-------:|
| ASIA_BREAKOUT_30_45 |      0 |      1 |        1 |     10 |
| REVERSAL            |      0 |      0 |        0 |     12 |
| REV_NOROLL          |      0 |      0 |        0 |     12 |
| REV_SMART           |      2 |      0 |        0 |     10 |
| REV_Z2              |      0 |      0 |        0 |      4 |

## Net pips by month (CORE)

| month   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |
|:--------|----------------------:|-----------:|-------------:|------------:|
| 2026-12 |                 -15.5 |       34.7 |         34.7 |        37.7 |

## Open 4h positions: 38
(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)