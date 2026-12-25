# Project Salvation - FX paper trading

Start: 2026-12-07 UTC | updated: 2026-12-25 19:54 UTC
All figures NET of costs (pips). CORE = researched pairs; EXTENDED = added pairs with assumed costs.
Full decision log: logs/last_run.txt, logs/run_log_YYYY-MM.txt, logs/decisions.csv

## CORE - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |       27 |         29.6 |          23.14 |          -23.25 | 1    |            0.42 |             -9.5  |       -256.6 |
| TREND                     |       14 |         85.7 |          58.42 |          -78.79 | 0.74 |            4.45 |             38.82 |        543.4 |
| REV_Z2                    |       11 |         27.3 |          31.92 |          -17.37 | 1.84 |            0.69 |             -3.93 |        -43.2 |
| REV_SMART                 |       27 |         29.6 |          21.57 |          -23.58 | 0.91 |            0.39 |            -10.2  |       -275.5 |
| REV_NOROLL                |       25 |         36   |          29.77 |          -23.66 | 1.26 |            0.71 |             -4.43 |       -110.7 |
| ASIA_BREAKOUT_30_45       |        7 |         71.4 |          37.08 |           -9.68 | 3.83 |            9.57 |             23.72 |        166   |
| BASELINE 50/50 (weighted) |       41 |         48.8 |          22.15 |          -14.27 | 1.55 |            1.48 |              3.5  |        143.4 |

## CORE - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |   -287.6 |
| TREND               |    527.6 |
| REV_Z2              |    -55.2 |
| REV_SMART           |   -306.5 |
| REV_NOROLL          |   -139   |
| ASIA_BREAKOUT_30_45 |    157.8 |

## EXTENDED - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |       60 |         48.3 |          33.51 |          -20.78 | 1.61 |            1.51 |              5.46 |        327.6 |
| TREND                     |       42 |         45.2 |          67.37 |          -65.89 | 1.02 |            0.84 |             -5.6  |       -235.4 |
| REV_Z2                    |       21 |         52.4 |          22.16 |          -16.72 | 1.33 |            1.46 |              3.65 |         76.6 |
| REV_SMART                 |       61 |         45.9 |          29.78 |          -21.75 | 1.37 |            1.16 |              1.9  |        116.2 |
| REV_NOROLL                |       57 |         52.6 |          37.31 |          -21.53 | 1.73 |            1.93 |              9.44 |        538.1 |
| ASIA_BREAKOUT_30_45       |       48 |         43.8 |          24.56 |          -24.14 | 1.02 |            0.79 |             -2.83 |       -136   |
| BASELINE 50/50 (weighted) |      102 |         47.1 |          23.46 |          -20    | 1.17 |            1.04 |              0.45 |         46.1 |

## EXTENDED - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |    191.8 |
| TREND               |   -330.6 |
| REV_Z2              |     31   |
| REV_SMART           |    -22   |
| REV_NOROLL          |    408.7 |
| ASIA_BREAKOUT_30_45 |   -239.7 |

## Total net pips by pair

| pair   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |   TREND |
|:-------|----------------------:|-----------:|-------------:|------------:|---------:|--------:|
| AUDCAD |                 nan   |        9.7 |         23.9 |         9.7 |      3.4 |    19.9 |
| AUDCHF |                   8   |      nan   |        nan   |       nan   |    nan   |   -20   |
| AUDJPY |                 -31.6 |        1.1 |         64.7 |         1.1 |     44.9 |   111   |
| AUDNZD |                 -38.7 |      -26.3 |        -23.5 |       -26.3 |     -6.2 |   164.2 |
| AUDUSD |                 -14.1 |      -58.6 |        -59   |       -58.6 |    -54   |    99.7 |
| CADCHF |                 -32.4 |       46.9 |         46.9 |        50.2 |    nan   |    17.5 |
| CADJPY |                 -96   |      nan   |        nan   |       nan   |    nan   |   -96.9 |
| CHFJPY |                   2.8 |      240.2 |        282.8 |        65.4 |    -65.3 |   218.3 |
| EURAUD |                  42.8 |      -43.6 |        -43.6 |       -43.6 |    nan   |    38.4 |
| EURCAD |                   5.7 |       42.9 |         48.8 |        42.9 |     17.1 |    -4.5 |
| EURCHF |                 -23.5 |       -9.1 |        -11.6 |        -9.1 |    nan   |  -109.1 |
| EURGBP |                  10.1 |       20.6 |         84.5 |         7.3 |     53.5 |   -25.3 |
| EURJPY |                   1.2 |      -33.6 |        -20.1 |       -33.6 |     24.2 |   140.7 |
| EURNZD |                 -43.1 |      -63.7 |        -63.7 |       -71.8 |    -24.8 |    41.2 |
| EURUSD |                  88   |      -13.9 |          1   |       -13.9 |      0.4 |   138.4 |
| GBPAUD |                 -32.8 |      -48.6 |        -48.6 |       -48.6 |     -7.3 |   -11.4 |
| GBPCAD |                  65   |       24.8 |         24.8 |        24.8 |     17.1 |    45.7 |
| GBPCHF |                 -35.2 |       25   |         25   |        25   |    nan   |  -120.5 |
| GBPJPY |                  53.4 |      -43.8 |        -43.8 |       -43.8 |     34.1 |  -132.3 |
| GBPNZD |                 -59.4 |      213.1 |        213.1 |       183.2 |    -44.9 |  -343.8 |
| GBPUSD |                  83.3 |      -62.3 |        -62.3 |       -62.3 |     -1.6 |   200.4 |
| NZDCAD |                  16.7 |       11.7 |         18.2 |         8   |     27.7 |   -92.3 |
| NZDCHF |                   0   |       15.2 |         15.2 |        30.3 |    nan   |   -45.2 |
| NZDJPY |                 nan   |      -54.9 |        -54.9 |       -54.9 |      3.1 |   -31   |
| NZDUSD |                  52.6 |      -48.8 |        -33.5 |       -48.8 |    -23   |     7   |
| USDCAD |                 nan   |       16.2 |          5.9 |        26.2 |     -9.8 |  -117.1 |
| USDCHF |                  12.4 |      -57.8 |        -15.6 |       -57.8 |     -8.2 |   141.1 |
| USDJPY |                  -5.3 |      -31.4 |         52.9 |       -60.3 |     52.9 |    73.9 |

## Exit reasons

| sleeve              |   MEAN |   STOP |   TARGET |   TIME |   WEEKEND |
|:--------------------|-------:|-------:|---------:|-------:|----------:|
| ASIA_BREAKOUT_30_45 |      0 |     17 |       11 |     27 |         0 |
| REVERSAL            |      0 |      0 |        0 |     75 |        12 |
| REV_NOROLL          |      0 |      0 |        0 |     69 |        13 |
| REV_SMART           |     11 |      3 |        0 |     62 |        12 |
| REV_Z2              |      0 |      0 |        0 |     25 |         7 |
| TREND               |      0 |      0 |        0 |      0 |        56 |

## Net pips by month (CORE)

| month   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |   TREND |
|:--------|----------------------:|-----------:|-------------:|------------:|---------:|--------:|
| 2026-12 |                   166 |     -256.6 |       -110.7 |      -275.5 |    -43.2 |   543.4 |

## Open 4h positions: 28
(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)