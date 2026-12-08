# Project Salvation - FX paper trading

Start: 2026-12-07 UTC | updated: 2026-12-08 06:46 UTC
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

| sleeve                    |   trades |   win_rate_% |   avg_win_pips |   avg_loss_pips |     RR |   profit_factor |   expectancy_pips |   total_pips |
|:--------------------------|---------:|-------------:|---------------:|----------------:|-------:|----------------:|------------------:|-------------:|
| REVERSAL                  |        1 |          100 |           3.3  |          nan    | nan    |          nan    |              3.3  |          3.3 |
| REV_SMART                 |        1 |          100 |           3.3  |          nan    | nan    |          nan    |              3.3  |          3.3 |
| REV_NOROLL                |        1 |          100 |           3.3  |          nan    | nan    |          nan    |              3.3  |          3.3 |
| ASIA_BREAKOUT_30_45       |        5 |           60 |          11.84 |           -5.05 |   2.35 |            3.52 |              5.09 |         25.4 |
| BASELINE 50/50 (weighted) |        1 |          100 |           1.65 |          nan    | nan    |          nan    |              1.65 |          1.6 |

## EXTENDED - total net pips at 2x costs

| sleeve              |   net_2x |
|:--------------------|---------:|
| REVERSAL            |      0.7 |
| REV_SMART           |      0.7 |
| REV_NOROLL          |      0.7 |
| ASIA_BREAKOUT_30_45 |     14.2 |

## Total net pips by pair

| pair   |   ASIA_BREAKOUT_30_45 |   REVERSAL |   REV_NOROLL |   REV_SMART |
|:-------|----------------------:|-----------:|-------------:|------------:|
| EURCHF |                   8.1 |      nan   |        nan   |       nan   |
| EURNZD |                 -10.1 |      nan   |        nan   |       nan   |
| EURUSD |                 nan   |       -0.8 |         -0.8 |        -0.8 |
| GBPCHF |                 nan   |        3.3 |          3.3 |         3.3 |
| NZDCAD |                  17.2 |      nan   |        nan   |       nan   |
| NZDCHF |                   0   |      nan   |        nan   |       nan   |
| NZDUSD |                  10.2 |      nan   |        nan   |       nan   |
| USDCAD |                 nan   |       35.5 |         35.5 |        38.5 |

## Exit reasons

| sleeve              |   MEAN |   TIME |
|:--------------------|-------:|-------:|
| ASIA_BREAKOUT_30_45 |      0 |      5 |
| REVERSAL            |      0 |      3 |
| REV_NOROLL          |      0 |      3 |
| REV_SMART           |      1 |      2 |

## Net pips by month (CORE)

| month   |   REVERSAL |   REV_NOROLL |   REV_SMART |
|:--------|-----------:|-------------:|------------:|
| 2026-12 |       34.7 |         34.7 |        37.7 |

## Open 4h positions: 41
(Asia breakout trades are recorded once each day completes, after 15:15 UTC.)