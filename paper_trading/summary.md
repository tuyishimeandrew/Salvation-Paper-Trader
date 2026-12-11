# Project Salvation - FX paper trading

Start: 2026-12-07 UTC | updated: 2026-12-11 18:18 UTC
All figures NET of costs (pips). CORE = researched pairs; EXTENDED = added pairs with assumed costs.
Full decision log: logs/last_run.txt, logs/run_log_YYYY-MM.txt, logs/decisions.csv

## CORE - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |     RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-------:|----------------:|------------------:|-------------:|
| REVERSAL                  |        9 |         22.2 |          42.25 |          -30.08 |   1.4  |            0.4  |            -14    |       -126   |
| REV_Z2                    |        6 |          0   |         nan    |          -20.92 | nan    |            0    |            -20.92 |       -125.5 |
| REV_SMART                 |        9 |         22.2 |          35.95 |          -26.85 |   1.34 |            0.38 |            -12.9  |       -116.1 |
| REV_NOROLL                |        9 |         22.2 |          42.25 |          -30.08 |   1.4  |            0.4  |            -14    |       -126   |
| ASIA_BREAKOUT_30_45       |        5 |         80   |          35.45 |          -15.5  |   2.29 |            9.15 |             25.26 |        126.3 |
| BASELINE 50/50 (weighted) |        9 |         22.2 |          21.12 |          -15.04 |   1.4  |            0.4  |             -7    |        -63   |

## CORE - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |   -136.4 |
| REV_Z2              |   -132.5 |
| REV_SMART           |   -126.5 |
| REV_NOROLL          |   -136.4 |
| ASIA_BREAKOUT_30_45 |    120.9 |

## EXTENDED - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |       32 |         53.1 |          36.86 |          -18.53 | 1.99 |            2.25 |             10.89 |        348.6 |
| REV_Z2                    |       13 |         61.5 |          23.81 |          -10.86 | 2.19 |            3.51 |             10.48 |        136.2 |
| REV_SMART                 |       32 |         50   |          32.98 |          -19.3  | 1.71 |            1.71 |              6.84 |        218.9 |
| REV_NOROLL                |       32 |         56.2 |          40.82 |          -18.24 | 2.24 |            2.88 |             14.98 |        479.4 |
| ASIA_BREAKOUT_30_45       |       20 |         65   |          24.82 |          -13.13 | 1.89 |            3.51 |             11.54 |        230.8 |
| BASELINE 50/50 (weighted) |       32 |         53.1 |          18.43 |           -9.27 | 1.99 |            2.25 |              5.45 |        174.3 |

## EXTENDED - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |    274.6 |
| REV_Z2              |    108   |
| REV_SMART           |    144.9 |
| REV_NOROLL          |    405.4 |
| ASIA_BREAKOUT_30_45 |    190.6 |

## Total net pips by pair

| pair   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |
|:-------|----------------------:|-----------:|-------------:|------------:|---------:|
| AUDCAD |                 nan   |       34.3 |         34.3 |        34.3 |    nan   |
| AUDJPY |                 nan   |        8.8 |         72.4 |         8.8 |     44.9 |
| AUDNZD |                 nan   |       -6.2 |         -6.2 |        -6.2 |     -6.2 |
| AUDUSD |                 -14.1 |      -40.5 |        -40.5 |       -40.5 |    -40.5 |
| CADCHF |                 nan   |       46.9 |         46.9 |        50.2 |    nan   |
| CADJPY |                 -32   |      nan   |        nan   |       nan   |    nan   |
| CHFJPY |                  35.2 |      240.2 |        282.8 |        99.9 |    -30.8 |
| EURAUD |                 nan   |      -20.1 |        -20.1 |       -20.1 |    nan   |
| EURCAD |                   0.9 |       29.9 |         39.7 |        29.9 |     17.1 |
| EURCHF |                   8.1 |       -9.1 |        -11.6 |        -9.1 |    nan   |
| EURGBP |                  -1.1 |        5   |         15.8 |         5   |      5   |
| EURJPY |                  32.6 |      -46.1 |        -46.1 |       -46.1 |     24.2 |
| EURNZD |                 -10.1 |       24.6 |         24.6 |        24.6 |    nan   |
| EURUSD |                  88   |      -14.4 |        -14.4 |       -14.4 |    -13.6 |
| GBPCAD |                 nan   |       24.8 |         24.8 |        24.8 |     17.1 |
| GBPCHF |                 nan   |       -2   |         -2   |        -2   |    nan   |
| GBPJPY |                  42.8 |      -93.9 |        -93.9 |       -93.9 |     34.1 |
| GBPNZD |                  41.4 |      130   |        130   |       125.9 |    nan   |
| GBPUSD |                  43.6 |      -30.5 |        -30.5 |       -30.5 |    -30.5 |
| NZDCAD |                  30.7 |       21.2 |         27.7 |        17.5 |     27.7 |
| NZDCHF |                   0   |       15.2 |         15.2 |        30.3 |    nan   |
| NZDJPY |                 nan   |      -54.9 |        -54.9 |       -54.9 |      3.1 |
| NZDUSD |                  52.6 |      -23   |        -23   |       -23   |    -23   |
| USDCAD |                 nan   |       -9.5 |         -9.5 |         0.5 |     -9.8 |
| USDCHF |                  43.7 |       -8.2 |         -8.2 |        -8.2 |     -8.2 |
| USDJPY |                  -5.3 |      nan   |        nan   |       nan   |    nan   |

## Exit reasons

| sleeve              |   MEAN |   STOP |   TARGET |   TIME |
|:--------------------|-------:|-------:|---------:|-------:|
| ASIA_BREAKOUT_30_45 |      0 |      1 |        7 |     17 |
| REVERSAL            |      0 |      0 |        0 |     41 |
| REV_NOROLL          |      0 |      0 |        0 |     41 |
| REV_SMART           |      8 |      1 |        0 |     32 |
| REV_Z2              |      0 |      0 |        0 |     19 |

## Net pips by month (CORE)

| month   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |
|:--------|----------------------:|-----------:|-------------:|------------:|---------:|
| 2026-12 |                 126.3 |       -126 |         -126 |      -116.1 |   -125.5 |

## Open 4h positions: 39
(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)