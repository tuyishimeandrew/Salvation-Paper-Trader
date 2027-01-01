# Project Salvation - FX paper trading

Start: 2026-12-07 UTC | updated: 2027-01-01 08:28 UTC
All figures NET of costs (pips). CORE = researched pairs; EXTENDED = added pairs with assumed costs.
Full decision log: logs/last_run.txt, logs/run_log_YYYY-MM.txt, logs/decisions.csv

## CORE - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |       33 |         27.3 |          20.96 |          -21.61 | 0.97 |            0.36 |            -10    |       -329.9 |
| TREND                     |       21 |         61.9 |          60.18 |          -48.08 | 1.25 |            2.03 |             18.94 |        397.8 |
| REV_Z2                    |       12 |         25   |          31.92 |          -16.17 | 1.97 |            0.66 |             -4.15 |        -49.8 |
| REV_SMART                 |       33 |         27.3 |          19.56 |          -21.87 | 0.89 |            0.34 |            -10.57 |       -348.8 |
| REV_NOROLL                |       31 |         32.3 |          27.14 |          -21.69 | 1.25 |            0.6  |             -5.93 |       -184   |
| ASIA_BREAKOUT_30_45       |        8 |         75   |          31.38 |           -9.68 | 3.24 |            9.72 |             21.11 |        168.9 |
| BASELINE 50/50 (weighted) |       54 |         40.7 |          22.07 |          -14.11 | 1.56 |            1.08 |              0.63 |         33.9 |

## CORE - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |   -367.2 |
| TREND               |    374.1 |
| REV_Z2              |    -62.9 |
| REV_SMART           |   -386.1 |
| REV_NOROLL          |   -218.6 |
| ASIA_BREAKOUT_30_45 |    159.3 |

## EXTENDED - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |       81 |         48.1 |          28.36 |          -19.22 | 1.48 |            1.37 |              3.69 |        298.8 |
| TREND                     |       63 |         42.9 |          62.73 |          -62.17 | 1.01 |            0.76 |             -8.64 |       -544.6 |
| REV_Z2                    |       25 |         48   |          20.64 |          -16.88 | 1.22 |            1.13 |              1.13 |         28.3 |
| REV_SMART                 |       82 |         46.3 |          25.47 |          -20.01 | 1.27 |            1.1  |              1.07 |         87.4 |
| REV_NOROLL                |       78 |         51.3 |          31.33 |          -19.58 | 1.6  |            1.68 |              6.53 |        509.3 |
| ASIA_BREAKOUT_30_45       |       72 |         37.5 |          20.35 |          -23.37 | 0.87 |            0.52 |             -6.97 |       -502.1 |
| BASELINE 50/50 (weighted) |      144 |         45.8 |          21.21 |          -19.52 | 1.09 |            0.92 |             -0.85 |       -122.9 |

## EXTENDED - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |    119.6 |
| TREND               |   -687.4 |
| REV_Z2              |    -25.1 |
| REV_SMART           |    -94.2 |
| REV_NOROLL          |    336.5 |
| ASIA_BREAKOUT_30_45 |   -660   |

## Total net pips by pair

| pair   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |   TREND |
|:-------|----------------------:|-----------:|-------------:|------------:|---------:|--------:|
| AUDCAD |                 -32   |        8.7 |         22.9 |         8.7 |      3.4 |     1.3 |
| AUDCHF |                   1.9 |       12.5 |         12.5 |        12.5 |    nan   |   -12.4 |
| AUDJPY |                 -31.6 |      -15.8 |         47.8 |       -15.8 |     44.9 |    22.8 |
| AUDNZD |                 -51.8 |      -39.5 |        -36.7 |       -39.5 |     -2.3 |   167.3 |
| AUDUSD |                 -35.7 |      -58.6 |        -59   |       -58.6 |    -54   |    52.1 |
| CADCHF |                 -53.2 |       59.5 |         59.5 |        62.8 |    nan   |     9.6 |
| CADJPY |                 -90.8 |      -14.8 |        -14.8 |       -14.8 |    -15.1 |   -39.6 |
| CHFJPY |                   2.8 |      219.8 |        262.4 |        45   |    -65.3 |    74.3 |
| EURAUD |                   5.8 |      -52.6 |        -52.6 |       -52.6 |    nan   |   -61.2 |
| EURCAD |                 -26.5 |       34.6 |         40.5 |        34.6 |     17.1 |    41.9 |
| EURCHF |                 -20.7 |       -9.1 |        -11.6 |        -9.1 |    nan   |  -151.7 |
| EURGBP |                  16.4 |       20.6 |         84.5 |         7.3 |     53.5 |   -32.2 |
| EURJPY |                   1.2 |      -31.8 |        -18.3 |       -31.8 |      3.4 |   136   |
| EURNZD |                 -76.1 |      -63.7 |        -63.7 |       -71.8 |    -24.8 |   157.9 |
| EURUSD |                  88   |      -23.7 |         -8.8 |       -23.7 |      0.4 |   118.2 |
| GBPAUD |                 -59.8 |      -48.6 |        -48.6 |       -48.6 |     -7.3 |  -119.8 |
| GBPCAD |                  -0.6 |       24.8 |         24.8 |        24.8 |     17.1 |    92.8 |
| GBPCHF |                 -26.8 |       31.7 |         31.7 |        31.7 |    nan   |  -164.1 |
| GBPJPY |                  53.4 |      -28.1 |        -28.1 |       -28.1 |     17.8 |  -192.5 |
| GBPNZD |                 -93   |      213.1 |        213.1 |       183.2 |    -44.9 |  -214.5 |
| GBPUSD |                  86.2 |      -68.9 |        -68.9 |       -68.9 |     -8.2 |   180.5 |
| NZDCAD |                 -26.2 |       11.7 |         18.2 |         8   |     27.7 |  -115.5 |
| NZDCHF |                  -9.8 |       15.2 |         15.2 |        30.3 |    nan   |   -39.1 |
| NZDJPY |                 nan   |      -49.4 |        -49.4 |       -49.4 |      3.1 |  -105.9 |
| NZDUSD |                  38.6 |      -48.8 |        -33.5 |       -48.8 |    -23   |   -33.2 |
| USDCAD |                 nan   |       -8.6 |        -18.9 |         1.4 |     -9.8 |  -182.9 |
| USDCHF |                  12.4 |      -74.8 |        -32.6 |       -74.8 |     -8.2 |   107.8 |
| USDJPY |                  -5.3 |      -46.5 |         37.8 |       -75.4 |     52.9 |   155.3 |

## Exit reasons

| sleeve              |   MEAN |   STOP |   TARGET |   TIME |   WEEKEND |
|:--------------------|-------:|-------:|---------:|-------:|----------:|
| ASIA_BREAKOUT_30_45 |      0 |     25 |       11 |     44 |         0 |
| REVERSAL            |      0 |      0 |        0 |    102 |        12 |
| REV_NOROLL          |      0 |      0 |        0 |     96 |        13 |
| REV_SMART           |     11 |      3 |        0 |     89 |        12 |
| REV_Z2              |      0 |      0 |        0 |     30 |         7 |
| TREND               |      0 |      0 |        0 |      4 |        80 |

## Net pips by month (CORE)

| month   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |   TREND |
|:--------|----------------------:|-----------:|-------------:|------------:|---------:|--------:|
| 2026-12 |                 168.9 |     -312.9 |         -167 |      -331.8 |    -49.8 |   397.8 |
| 2027-01 |                 nan   |      -17   |          -17 |       -17   |    nan   |   nan   |

## Open 4h positions: 34
(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)