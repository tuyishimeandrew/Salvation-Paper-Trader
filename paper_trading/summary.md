# Project Salvation - FX paper trading

Start: 2026-12-07 UTC | updated: 2026-12-15 03:44 UTC
All figures NET of costs (pips). CORE = researched pairs; EXTENDED = added pairs with assumed costs.
Full decision log: logs/last_run.txt, logs/run_log_YYYY-MM.txt, logs/decisions.csv

## CORE - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |     RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-------:|----------------:|------------------:|-------------:|
| REVERSAL                  |       15 |         20   |          30.64 |          -26.4  |   1.16 |            0.29 |            -15    |       -225   |
| TREND                     |        7 |         71.4 |          62.43 |          -78.79 |   0.79 |            1.98 |             22.08 |        154.6 |
| REV_Z2                    |        6 |          0   |         nan    |          -20.92 | nan    |            0    |            -20.92 |       -125.5 |
| REV_SMART                 |       15 |         20   |          26.44 |          -24.52 |   1.08 |            0.27 |            -14.33 |       -215   |
| REV_NOROLL                |       15 |         20   |          30.64 |          -26.4  |   1.16 |            0.29 |            -15    |       -225   |
| ASIA_BREAKOUT_30_45       |        5 |         80   |          35.45 |          -15.5  |   2.29 |            9.15 |             25.26 |        126.3 |
| BASELINE 50/50 (weighted) |       22 |         36.4 |          25.25 |          -16.94 |   1.49 |            0.85 |             -1.6  |        -35.2 |

## CORE - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |   -242   |
| TREND               |    146.7 |
| REV_Z2              |   -132.5 |
| REV_SMART           |   -232.1 |
| REV_NOROLL          |   -242   |
| ASIA_BREAKOUT_30_45 |    120.9 |

## EXTENDED - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |       32 |         53.1 |          36.86 |          -18.53 | 1.99 |            2.25 |             10.89 |        348.6 |
| TREND                     |       21 |         38.1 |          68.31 |          -68.63 | 1    |            0.61 |            -16.46 |       -345.7 |
| REV_Z2                    |       14 |         57.1 |          23.81 |          -14.8  | 1.61 |            2.15 |              7.26 |        101.7 |
| REV_SMART                 |       33 |         48.5 |          32.98 |          -20.19 | 1.63 |            1.54 |              5.59 |        184.4 |
| REV_NOROLL                |       32 |         56.2 |          40.82 |          -18.24 | 2.24 |            2.88 |             14.98 |        479.4 |
| ASIA_BREAKOUT_30_45       |       23 |         56.5 |          24.82 |          -18.75 | 1.32 |            1.72 |              5.88 |        135.2 |
| BASELINE 50/50 (weighted) |       53 |         47.2 |          23.46 |          -20.9  | 1.12 |            1    |              0.03 |          1.4 |

## EXTENDED - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |    274.6 |
| TREND               |   -393.3 |
| REV_Z2              |     71.1 |
| REV_SMART           |    108   |
| REV_NOROLL          |    405.4 |
| ASIA_BREAKOUT_30_45 |     89.4 |

## Total net pips by pair

| pair   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |   TREND |
|:-------|----------------------:|-----------:|-------------:|------------:|---------:|--------:|
| AUDCAD |                 nan   |       34.3 |         34.3 |        34.3 |    nan   |   -13.5 |
| AUDCHF |                 nan   |      nan   |        nan   |       nan   |    nan   |   -13.4 |
| AUDJPY |                 nan   |        8.8 |         72.4 |         8.8 |     44.9 |    62.7 |
| AUDNZD |                 nan   |       -6.2 |         -6.2 |        -6.2 |     -6.2 |   118.8 |
| AUDUSD |                 -14.1 |      -33.1 |        -33.1 |       -33.1 |    -40.5 |    59.1 |
| CADCHF |                 nan   |       46.9 |         46.9 |        50.2 |    nan   |     2.2 |
| CADJPY |                 -64   |      nan   |        nan   |       nan   |    nan   |   -84.3 |
| CHFJPY |                  35.2 |      240.2 |        282.8 |        65.4 |    -65.3 |   149.4 |
| EURAUD |                 nan   |      -20.1 |        -20.1 |       -20.1 |    nan   |    89.2 |
| EURCAD |                   0.9 |       29.9 |         39.7 |        29.9 |     17.1 |  -106.7 |
| EURCHF |                   8.1 |       -9.1 |        -11.6 |        -9.1 |    nan   |   -72   |
| EURGBP |                  -1.1 |        5   |         15.8 |         5   |      5   |   -16.6 |
| EURJPY |                   1.2 |      -46.1 |        -46.1 |       -46.1 |     24.2 |     8.5 |
| EURNZD |                 -10.1 |       24.6 |         24.6 |        24.6 |    nan   |   -92.3 |
| EURUSD |                  88   |      -27.9 |        -27.9 |       -27.9 |    -13.6 |    38.9 |
| GBPAUD |                 nan   |      nan   |        nan   |       nan   |    nan   |    67.3 |
| GBPCAD |                 nan   |       24.8 |         24.8 |        24.8 |     17.1 |   -92   |
| GBPCHF |                 nan   |       -2   |         -2   |        -2   |    nan   |   -65.1 |
| GBPJPY |                  10.6 |      -93.9 |        -93.9 |       -93.9 |     34.1 |    48.4 |
| GBPNZD |                  41.4 |      130   |        130   |       125.9 |    nan   |  -154.8 |
| GBPUSD |                  43.6 |      -90.6 |        -90.6 |       -90.6 |    -30.5 |    70.9 |
| NZDCAD |                  30.7 |       21.2 |         27.7 |        17.5 |     27.7 |   -88.6 |
| NZDCHF |                   0   |       15.2 |         15.2 |        30.3 |    nan   |   -57   |
| NZDJPY |                 nan   |      -54.9 |        -54.9 |       -54.9 |      3.1 |   -35.9 |
| NZDUSD |                  52.6 |      -23   |        -23   |       -23   |    -23   |    -4.9 |
| USDCAD |                 nan   |       -9.5 |         -9.5 |         0.5 |     -9.8 |  -152.7 |
| USDCHF |                  43.7 |      -40.9 |        -40.9 |       -40.9 |     -8.2 |    94.8 |
| USDJPY |                  -5.3 |      nan   |        nan   |       nan   |    nan   |    48.5 |

## Exit reasons

| sleeve              |   MEAN |   STOP |   TARGET |   TIME |   WEEKEND |
|:--------------------|-------:|-------:|---------:|-------:|----------:|
| ASIA_BREAKOUT_30_45 |      0 |      4 |        7 |     17 |         0 |
| REVERSAL            |      0 |      0 |        0 |     44 |         3 |
| REV_NOROLL          |      0 |      0 |        0 |     44 |         3 |
| REV_SMART           |      8 |      1 |        0 |     35 |         4 |
| REV_Z2              |      0 |      0 |        0 |     19 |         1 |
| TREND               |      0 |      0 |        0 |      0 |        28 |

## Net pips by month (CORE)

| month   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |   TREND |
|:--------|----------------------:|-----------:|-------------:|------------:|---------:|--------:|
| 2026-12 |                 126.3 |       -225 |         -225 |        -215 |   -125.5 |   154.6 |

## Open 4h positions: 36
(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)