# Project Salvation - FX paper trading

Start: 2026-12-07 UTC | updated: 2026-12-11 01:42 UTC
All figures NET of costs (pips). CORE = researched pairs; EXTENDED = added pairs with assumed costs.
Full decision log: logs/last_run.txt, logs/run_log_YYYY-MM.txt, logs/decisions.csv

## CORE - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |        3 |         33.3 |          35.5  |          -47.4  | 0.75 |            0.37 |            -19.77 |        -59.3 |
| REV_SMART                 |        3 |         33.3 |          38.5  |          -36.12 | 1.07 |            0.53 |            -11.24 |        -33.7 |
| REV_NOROLL                |        3 |         33.3 |          35.5  |          -47.4  | 0.75 |            0.37 |            -19.77 |        -59.3 |
| ASIA_BREAKOUT_30_45       |        2 |         50   |          44    |          -15.5  | 2.84 |            2.84 |             14.25 |         28.5 |
| BASELINE 50/50 (weighted) |        3 |         33.3 |          17.75 |          -23.7  | 0.75 |            0.37 |             -9.88 |        -29.6 |

## CORE - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |    -62.7 |
| REV_SMART           |    -37.1 |
| REV_NOROLL          |    -62.7 |
| ASIA_BREAKOUT_30_45 |     26.5 |

## EXTENDED - by sleeve

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |   RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-----:|----------------:|------------------:|-------------:|
| REVERSAL                  |       23 |         52.2 |          34.23 |          -11.02 | 3.11 |            3.39 |             12.59 |        289.6 |
| REV_Z2                    |        7 |         42.9 |          13.07 |           -5.88 | 2.22 |            1.67 |              2.24 |         15.7 |
| REV_SMART                 |       23 |         52.2 |          31.88 |          -11.02 | 2.89 |            3.16 |             11.37 |        261.4 |
| REV_NOROLL                |       23 |         52.2 |          35.95 |          -10.65 | 3.37 |            3.68 |             13.66 |        314.2 |
| ASIA_BREAKOUT_30_45       |       15 |         66.7 |          26.55 |          -13.68 | 1.94 |            3.88 |             13.14 |        197.2 |
| BASELINE 50/50 (weighted) |       23 |         52.2 |          17.12 |           -5.51 | 3.11 |            3.39 |              6.3  |        144.8 |

## EXTENDED - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |    236   |
| REV_Z2              |     -0.1 |
| REV_SMART           |    207.8 |
| REV_NOROLL          |    260.6 |
| ASIA_BREAKOUT_30_45 |    165.6 |

## Total net pips by pair

| pair   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |   REV_Z2 |
|:-------|----------------------:|-----------:|-------------:|------------:|---------:|
| AUDCAD |                 nan   |       10.1 |         10.1 |        10.1 |    nan   |
| AUDJPY |                 nan   |       27.5 |         27.5 |        27.5 |    nan   |
| AUDNZD |                 nan   |       -6.2 |         -6.2 |        -6.2 |     -6.2 |
| AUDUSD |                 -14.1 |      nan   |        nan   |       nan   |    nan   |
| CADCHF |                 nan   |       36.9 |         36.9 |        36.7 |    nan   |
| CADJPY |                 -32   |      nan   |        nan   |       nan   |    nan   |
| CHFJPY |                  35.2 |      187.1 |        187.1 |       130.7 |    nan   |
| EURAUD |                 nan   |      -20.1 |        -20.1 |       -20.1 |    nan   |
| EURCAD |                  23.3 |       29.9 |         39.7 |        29.9 |     17.1 |
| EURCHF |                   8.1 |       -9.1 |        -11.6 |        -9.1 |    nan   |
| EURGBP |                 nan   |        5   |         15.8 |         5   |      5   |
| EURJPY |                  32.6 |      -12.8 |        -12.8 |       -12.8 |    nan   |
| EURNZD |                 -10.1 |       24.6 |         24.6 |        24.6 |    nan   |
| EURUSD |                  44   |       -0.8 |         -0.8 |        -0.8 |    nan   |
| GBPCAD |                 nan   |       24.8 |         24.8 |        24.8 |     17.1 |
| GBPCHF |                 nan   |       -2   |         -2   |        -2   |    nan   |
| GBPJPY |                  42.8 |      -31.6 |        -31.6 |       -31.6 |    nan   |
| GBPNZD |                  41.4 |       32.4 |         32.4 |        45.7 |    nan   |
| NZDCAD |                  28.3 |       -9.7 |         -3.2 |        -9.7 |     -3.2 |
| NZDCHF |                   0   |       15.2 |         15.2 |        30.3 |    nan   |
| NZDJPY |                 nan   |      -12.4 |        -12.4 |       -12.4 |    -14.1 |
| NZDUSD |                  41.6 |      nan   |        nan   |       nan   |    nan   |
| USDCAD |                 nan   |      -58.5 |        -58.5 |       -32.9 |    nan   |
| USDJPY |                 -15.5 |      nan   |        nan   |       nan   |    nan   |

## Exit reasons

| sleeve              |   MEAN |   STOP |   TARGET |   TIME |
|:--------------------|-------:|-------:|---------:|-------:|
| ASIA_BREAKOUT_30_45 |      0 |      1 |        4 |     12 |
| REVERSAL            |      0 |      0 |        0 |     26 |
| REV_NOROLL          |      0 |      0 |        0 |     26 |
| REV_SMART           |      5 |      1 |        0 |     20 |
| REV_Z2              |      0 |      0 |        0 |      7 |

## Net pips by month (CORE)

| month   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |
|:--------|----------------------:|-----------:|-------------:|------------:|
| 2026-12 |                  28.5 |      -59.3 |        -59.3 |       -33.7 |

## Open 4h positions: 66
(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)