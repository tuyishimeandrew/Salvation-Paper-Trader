# Project Salvation - FX paper trading

Start: 2026-12-07 UTC | updated: 2026-12-31 18:51 UTC
All figures NET of costs (pips). CORE = researched pairs; EXTENDED = added pairs with assumed costs.
Full decision log: logs/last_run.txt, logs/run_log_YYYY-MM.txt, logs/decisions.csv

## CORE - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |       32 |         28.1 |          20.96 |          -21.81 | 0.96 |            0.38 |             -9.78 |       -312.9 |
| TREND                     |       21 |         61.9 |          60.18 |          -48.08 | 1.25 |            2.03 |             18.94 |        397.8 |
| REV_Z2                    |       12 |         25   |          31.92 |          -16.17 | 1.97 |            0.66 |             -4.15 |        -49.8 |
| REV_SMART                 |       32 |         28.1 |          19.56 |          -22.08 | 0.89 |            0.35 |            -10.37 |       -331.8 |
| REV_NOROLL                |       30 |         33.3 |          27.14 |          -21.92 | 1.24 |            0.62 |             -5.57 |       -167   |
| ASIA_BREAKOUT_30_45       |        8 |         75   |          31.38 |           -9.68 | 3.24 |            9.72 |             21.11 |        168.9 |
| BASELINE 50/50 (weighted) |       53 |         41.5 |          22.07 |          -14.29 | 1.54 |            1.1  |              0.8  |         42.4 |

## CORE - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |   -348.9 |
| TREND               |    374.1 |
| REV_Z2              |    -62.9 |
| REV_SMART           |   -367.8 |
| REV_NOROLL          |   -200.3 |
| ASIA_BREAKOUT_30_45 |    159.3 |

## EXTENDED - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |       75 |         46.7 |          30.49 |          -19.64 | 1.55 |            1.36 |              3.76 |        281.7 |
| TREND                     |       63 |         42.9 |          62.73 |          -62.17 | 1.01 |            0.76 |             -8.64 |       -544.6 |
| REV_Z2                    |       24 |         45.8 |          22.16 |          -16.88 | 1.31 |            1.11 |              1.02 |         24.4 |
| REV_SMART                 |       76 |         44.7 |          27.33 |          -20.45 | 1.34 |            1.08 |              0.92 |         70.3 |
| REV_NOROLL                |       72 |         50   |          33.74 |          -20.07 | 1.68 |            1.68 |              6.84 |        492.2 |
| ASIA_BREAKOUT_30_45       |       72 |         37.5 |          20.35 |          -23.37 | 0.87 |            0.52 |             -6.97 |       -502.1 |
| BASELINE 50/50 (weighted) |      138 |         44.9 |          22.27 |          -19.89 | 1.12 |            0.91 |             -0.95 |       -131.4 |

## EXTENDED - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |    116.1 |
| TREND               |   -687.4 |
| REV_Z2              |    -26.8 |
| REV_SMART           |    -97.7 |
| REV_NOROLL          |    333   |
| ASIA_BREAKOUT_30_45 |   -660   |

## Total net pips by pair

| pair   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |   TREND |
|:-------|----------------------:|-----------:|-------------:|------------:|---------:|--------:|
| AUDCAD |                 -32   |        8.7 |         22.9 |         8.7 |      3.4 |     1.3 |
| AUDCHF |                   1.9 |      nan   |        nan   |       nan   |    nan   |   -12.4 |
| AUDJPY |                 -31.6 |      -15.8 |         47.8 |       -15.8 |     44.9 |    22.8 |
| AUDNZD |                 -51.8 |      -26.3 |        -23.5 |       -26.3 |     -6.2 |   167.3 |
| AUDUSD |                 -35.7 |      -58.6 |        -59   |       -58.6 |    -54   |    52.1 |
| CADCHF |                 -53.2 |       46.9 |         46.9 |        50.2 |    nan   |     9.6 |
| CADJPY |                 -90.8 |      -14.8 |        -14.8 |       -14.8 |    -15.1 |   -39.6 |
| CHFJPY |                   2.8 |      219.8 |        262.4 |        45   |    -65.3 |    74.3 |
| EURAUD |                   5.8 |      -59.4 |        -59.4 |       -59.4 |    nan   |   -61.2 |
| EURCAD |                 -26.5 |       42.9 |         48.8 |        42.9 |     17.1 |    41.9 |
| EURCHF |                 -20.7 |       -9.1 |        -11.6 |        -9.1 |    nan   |  -151.7 |
| EURGBP |                  16.4 |       20.6 |         84.5 |         7.3 |     53.5 |   -32.2 |
| EURJPY |                   1.2 |      -31.8 |        -18.3 |       -31.8 |      3.4 |   136   |
| EURNZD |                 -76.1 |      -63.7 |        -63.7 |       -71.8 |    -24.8 |   157.9 |
| EURUSD |                  88   |      -23.7 |         -8.8 |       -23.7 |      0.4 |   118.2 |
| GBPAUD |                 -59.8 |      -48.6 |        -48.6 |       -48.6 |     -7.3 |  -119.8 |
| GBPCAD |                  -0.6 |       24.8 |         24.8 |        24.8 |     17.1 |    92.8 |
| GBPCHF |                 -26.8 |       25   |         25   |        25   |    nan   |  -164.1 |
| GBPJPY |                  53.4 |      -28.1 |        -28.1 |       -28.1 |     17.8 |  -192.5 |
| GBPNZD |                 -93   |      213.1 |        213.1 |       183.2 |    -44.9 |  -214.5 |
| GBPUSD |                  86.2 |      -68.9 |        -68.9 |       -68.9 |     -8.2 |   180.5 |
| NZDCAD |                 -26.2 |       11.7 |         18.2 |         8   |     27.7 |  -115.5 |
| NZDCHF |                  -9.8 |       15.2 |         15.2 |        30.3 |    nan   |   -39.1 |
| NZDJPY |                 nan   |      -49.4 |        -49.4 |       -49.4 |      3.1 |  -105.9 |
| NZDUSD |                  38.6 |      -48.8 |        -33.5 |       -48.8 |    -23   |   -33.2 |
| USDCAD |                 nan   |       -8.6 |        -18.9 |         1.4 |     -9.8 |  -182.9 |
| USDCHF |                  12.4 |      -57.8 |        -15.6 |       -57.8 |     -8.2 |   107.8 |
| USDJPY |                  -5.3 |      -46.5 |         37.8 |       -75.4 |     52.9 |   155.3 |

## Exit reasons

| sleeve              |   MEAN |   STOP |   TARGET |   TIME |   WEEKEND |
|:--------------------|-------:|-------:|---------:|-------:|----------:|
| ASIA_BREAKOUT_30_45 |      0 |     25 |       11 |     44 |         0 |
| REVERSAL            |      0 |      0 |        0 |     95 |        12 |
| REV_NOROLL          |      0 |      0 |        0 |     89 |        13 |
| REV_SMART           |     11 |      3 |        0 |     82 |        12 |
| REV_Z2              |      0 |      0 |        0 |     29 |         7 |
| TREND               |      0 |      0 |        0 |      4 |        80 |

## Net pips by month (CORE)

| month   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |   TREND |
|:--------|----------------------:|-----------:|-------------:|------------:|---------:|--------:|
| 2026-12 |                 168.9 |     -312.9 |         -167 |      -331.8 |    -49.8 |   397.8 |

## Open 4h positions: 34
(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)