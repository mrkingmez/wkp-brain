# Regime shadow replay: design

config hash 8d44a12eeaa08b49, code sha256 efef44cc6e733fb7
Paper replay from fetched bars. Not evidence for real money. Not part of the go-live checklist.
The held-out set can kill this idea. It very likely cannot confirm it.

## design, stocks

Buy and hold SPY: 7.87 percent (max drawdown 21.29 percent). Cash: 0.
Share of days per regime (670 days): {'CHOP': 15.8, 'SQUEEZE': 7.8, 'TREND_DOWN': 20.9, 'TREND_UP': 34.8, 'UNCLEAR': 20.7}

| variant | ledger | cost | trades | win % | avg R | net % of book | max DD % | gapped losses | gapped avg R |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | 5 | 494 | 37.0 | -0.0018 | 10.134 | 18.976 | 45 | -1.972 |
| A | main | 30 | 494 | 34.8 | -0.407 | -59.747 | 61.782 | 45 | -2.36 |
| A | zac | 5 | 388 | 36.1 | -0.0494 | -7.297 | 13.062 | 42 | -1.864 |
| A | zac | 30 | 388 | 32.7 | -0.4847 | -51.183 | 51.183 | 42 | -2.233 |
| B | main | 5 | 252 | 36.9 | -0.0539 | -5.375 | 10.488 | 21 | -1.963 |
| B | main | 30 | 252 | 32.1 | -0.539 | -35.372 | 35.472 | 21 | -2.416 |
| B | zac | 5 | 221 | 39.4 | 0.0849 | 5.575 | 7.817 | 18 | -1.746 |
| B | zac | 30 | 221 | 35.3 | -0.419 | -21.521 | 22.15 | 18 | -2.34 |
| C | main | 5 | 252 | 36.9 | -0.0539 | -2.908 | 8.59 | 21 | -1.963 |
| C | main | 30 | 252 | 32.1 | -0.539 | -31.188 | 31.255 | 21 | -2.416 |
| C | zac | 5 | 221 | 39.4 | 0.0849 | 7.805 | 6.909 | 18 | -1.746 |
| C | zac | 30 | 221 | 35.3 | -0.419 | -17.66 | 18.774 | 18 | -2.34 |

- A main: exits {'stop': 299, 'target': 117, 'time_stop': 78}; gapped stops 45; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- A zac: exits {'stop': 244, 'target': 94, 'time_stop': 50}; gapped stops 42; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- B main: exits {'stop': 152, 'target': 56, 'time_stop': 44}; gapped stops 21; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- B zac: exits {'stop': 130, 'target': 56, 'time_stop': 35}; gapped stops 18; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C main: exits {'stop': 152, 'target': 56, 'time_stop': 44}; gapped stops 21; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C zac: exits {'stop': 130, 'target': 56, 'time_stop': 35}; gapped stops 18; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0

Split by regime at entry:

| variant | ledger | regime at entry | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | CHOP | 5 | 44 | 36.4 | 0.0889 | 5.488 |
| A | main | CHOP | 30 | 44 | 36.4 | -0.2944 | -0.6 |
| A | main | SQUEEZE | 5 | 35 | 51.4 | 0.5873 | 10.406 |
| A | main | SQUEEZE | 30 | 35 | 48.6 | 0.2406 | 5.817 |
| A | main | TREND_DOWN | 5 | 99 | 36.4 | -0.1605 | -8.019 |
| A | main | TREND_DOWN | 30 | 99 | 36.4 | -0.4273 | -20.317 |
| A | main | TREND_UP | 5 | 190 | 37.4 | -0.0168 | 1.512 |
| A | main | TREND_UP | 30 | 190 | 33.2 | -0.4987 | -27.414 |
| A | main | UNCLEAR | 5 | 126 | 33.3 | -0.05 | 0.747 |
| A | main | UNCLEAR | 30 | 126 | 31.7 | -0.4721 | -17.233 |
| A | zac | CHOP | 5 | 42 | 33.3 | 0.068 | 3.413 |
| A | zac | CHOP | 30 | 42 | 33.3 | -0.3064 | -1.306 |
| A | zac | SQUEEZE | 5 | 26 (too few to say) | 38.5 | 0.0677 | 1.306 |
| A | zac | SQUEEZE | 30 | 26 (too few to say) | 38.5 | -0.3254 | -1.607 |
| A | zac | TREND_DOWN | 5 | 71 | 28.2 | -0.4876 | -13.25 |
| A | zac | TREND_DOWN | 30 | 71 | 23.9 | -0.7689 | -20.772 |
| A | zac | TREND_UP | 5 | 166 | 41.6 | 0.1096 | 4.33 |
| A | zac | TREND_UP | 30 | 166 | 37.3 | -0.4027 | -14.903 |
| A | zac | UNCLEAR | 5 | 83 | 32.5 | -0.0888 | -3.096 |
| A | zac | UNCLEAR | 30 | 83 | 28.9 | -0.5457 | -12.596 |
| B | main | CHOP | 5 | 9 (too few to say) | 33.3 | -0.2895 | -0.714 |
| B | main | CHOP | 30 | 9 (too few to say) | 22.2 | -0.5981 | -1.716 |
| B | main | SQUEEZE | 5 | 30 | 23.3 | -0.3882 | -4.246 |
| B | main | SQUEEZE | 30 | 30 | 23.3 | -0.8597 | -7.697 |
| B | main | TREND_UP | 5 | 213 | 39.0 | 0.0032 | -0.415 |
| B | main | TREND_UP | 30 | 213 | 33.8 | -0.4914 | -25.958 |
| B | zac | CHOP | 5 | 7 (too few to say) | 14.3 | -0.5307 | -1.24 |
| B | zac | CHOP | 30 | 7 (too few to say) | 14.3 | -0.8393 | -2.007 |
| B | zac | SQUEEZE | 5 | 31 | 25.8 | -0.1862 | -2.109 |
| B | zac | SQUEEZE | 30 | 31 | 25.8 | -0.6821 | -5.827 |
| B | zac | TREND_UP | 5 | 183 | 42.6 | 0.1543 | 8.924 |
| B | zac | TREND_UP | 30 | 183 | 37.7 | -0.3584 | -13.687 |
| C | main | CHOP | 5 | 9 (too few to say) | 33.3 | -0.2895 | -0.348 |
| C | main | CHOP | 30 | 9 (too few to say) | 22.2 | -0.5981 | -0.774 |
| C | main | SQUEEZE | 5 | 30 | 23.3 | -0.3882 | -3.171 |
| C | main | SQUEEZE | 30 | 30 | 23.3 | -0.8597 | -5.771 |
| C | main | TREND_UP | 5 | 213 | 39.0 | 0.0032 | 0.612 |
| C | main | TREND_UP | 30 | 213 | 33.8 | -0.4914 | -24.643 |
| C | zac | CHOP | 5 | 7 (too few to say) | 14.3 | -0.5307 | -0.646 |
| C | zac | CHOP | 30 | 7 (too few to say) | 14.3 | -0.8393 | -0.975 |
| C | zac | SQUEEZE | 5 | 31 | 25.8 | -0.1862 | -1.518 |
| C | zac | SQUEEZE | 30 | 31 | 25.8 | -0.6821 | -4.316 |
| C | zac | TREND_UP | 5 | 183 | 42.6 | 0.1543 | 9.969 |
| C | zac | TREND_UP | 30 | 183 | 37.7 | -0.3584 | -12.368 |

Split by setup:

| variant | ledger | setup | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | breakout | 5 | 66 | 40.9 | 0.1982 | 3.733 |
| A | main | breakout | 30 | 66 | 40.9 | -0.1993 | -5.381 |
| A | main | mean_reversion | 5 | 18 (too few to say) | 38.9 | 0.0983 | 2.933 |
| A | main | mean_reversion | 30 | 18 (too few to say) | 33.3 | -0.1995 | 0.594 |
| A | main | trend_pullback | 5 | 410 | 36.3 | -0.0384 | 3.468 |
| A | main | trend_pullback | 30 | 410 | 33.9 | -0.4496 | -54.96 |
| A | zac | breakout | 5 | 61 | 31.1 | -0.2164 | -6.096 |
| A | zac | breakout | 30 | 61 | 27.9 | -0.5972 | -12.773 |
| A | zac | mean_reversion | 5 | 15 (too few to say) | 26.7 | -0.6622 | -0.679 |
| A | zac | mean_reversion | 30 | 15 (too few to say) | 26.7 | -1.0368 | -2.262 |
| A | zac | trend_pullback | 5 | 312 | 37.5 | 0.0127 | -0.522 |
| A | zac | trend_pullback | 30 | 312 | 34.0 | -0.4362 | -36.149 |
| B | main | breakout | 5 | 66 | 30.3 | -0.1357 | -5.503 |
| B | main | breakout | 30 | 66 | 28.8 | -0.6198 | -13.216 |
| B | main | mean_reversion | 5 | 9 (too few to say) | 33.3 | -0.2895 | -0.714 |
| B | main | mean_reversion | 30 | 9 (too few to say) | 22.2 | -0.5981 | -1.716 |
| B | main | trend_pullback | 5 | 177 | 39.5 | -0.0114 | 0.842 |
| B | main | trend_pullback | 30 | 177 | 33.9 | -0.5059 | -20.44 |
| B | zac | breakout | 5 | 69 | 29.0 | -0.1977 | -4.738 |
| B | zac | breakout | 30 | 69 | 27.5 | -0.6944 | -13.114 |
| B | zac | mean_reversion | 5 | 7 (too few to say) | 14.3 | -0.5307 | -1.24 |
| B | zac | mean_reversion | 30 | 7 (too few to say) | 14.3 | -0.8393 | -2.007 |
| B | zac | trend_pullback | 5 | 145 | 45.5 | 0.249 | 11.554 |
| B | zac | trend_pullback | 30 | 145 | 40.0 | -0.2677 | -6.399 |
| C | main | breakout | 5 | 66 | 30.3 | -0.1357 | -4.452 |
| C | main | breakout | 30 | 66 | 28.8 | -0.6198 | -11.27 |
| C | main | mean_reversion | 5 | 9 (too few to say) | 33.3 | -0.2895 | -0.348 |
| C | main | mean_reversion | 30 | 9 (too few to say) | 22.2 | -0.5981 | -0.774 |
| C | main | trend_pullback | 5 | 177 | 39.5 | -0.0114 | 1.893 |
| C | main | trend_pullback | 30 | 177 | 33.9 | -0.5059 | -19.144 |
| C | zac | breakout | 5 | 69 | 29.0 | -0.1977 | -4.078 |
| C | zac | breakout | 30 | 69 | 27.5 | -0.6944 | -11.373 |
| C | zac | mean_reversion | 5 | 7 (too few to say) | 14.3 | -0.5307 | -0.646 |
| C | zac | mean_reversion | 30 | 7 (too few to say) | 14.3 | -0.8393 | -0.975 |
| C | zac | trend_pullback | 5 | 145 | 45.5 | 0.249 | 12.529 |
| C | zac | trend_pullback | 30 | 145 | 40.0 | -0.2677 | -5.312 |

ETF-only cut (the same trades filtered, not a re-run):

| variant | ledger | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- |
| A | main | 5 | 150 | 40.0 | 0.0415 | 3.225 |
| A | main | 30 | 150 | 36.7 | -0.5475 | -18.877 |
| A | zac | 5 | 132 | 34.1 | -0.1132 | -4.812 |
| A | zac | 30 | 132 | 31.1 | -0.7254 | -20.228 |
| B | main | 5 | 92 | 42.4 | 0.1177 | 1.82 |
| B | main | 30 | 92 | 34.8 | -0.575 | -9.354 |
| B | zac | 5 | 86 | 34.9 | -0.0501 | -0.798 |
| B | zac | 30 | 86 | 32.6 | -0.7411 | -11.571 |
| C | main | 5 | 92 | 42.4 | 0.1177 | 2.04 |
| C | main | 30 | 92 | 34.8 | -0.575 | -8.375 |
| C | zac | 5 | 86 | 34.9 | -0.0501 | -1.309 |
| C | zac | 30 | 86 | 32.6 | -0.7411 | -11.364 |

Verdict line: STOCKS, variant C, Zac-can-act ledger, 30 bps each side: edge NOT shown. Net average R -0.419 over 221 trades is at or below zero.

## design, crypto

Buy and hold BTC-USD: 117.67 percent (max drawdown 58.1 percent). Cash: 0.
Share of days per regime (980 days): {'CHOP': 14.5, 'SQUEEZE': 9.4, 'TREND_DOWN': 16.1, 'TREND_UP': 27.1, 'UNCLEAR': 32.9}

| variant | ledger | cost | trades | win % | avg R | net % of book | max DD % | gapped losses | gapped avg R |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | 15 | 680 | 31.6 | -0.0974 | -31.329 | 33.026 | 0 | n/a |
| A | main | 30 | 680 | 30.4 | -0.2423 | -67.133 | 67.436 | 0 | n/a |
| A | main | F95 | 680 | 26.3 | -0.9185 | -234.217 | 234.217 | 0 | n/a |
| A | zac | 15 | 490 | 33.1 | -0.062 | -13.025 | 15.904 | 136 | -1.643 |
| A | zac | 30 | 490 | 31.4 | -0.2058 | -36.249 | 37.307 | 136 | -1.789 |
| A | zac | F95 | 490 | 23.9 | -0.8771 | -144.628 | 144.418 | 136 | -2.469 |
| B | main | 15 | 262 | 30.9 | -0.1322 | -16.284 | 21.324 | 0 | n/a |
| B | main | 30 | 262 | 30.5 | -0.276 | -31.888 | 34.641 | 0 | n/a |
| B | main | F95 | 262 | 24.4 | -0.9471 | -104.708 | 104.653 | 0 | n/a |
| B | zac | 15 | 200 | 34.0 | -0.0767 | -4.302 | 12.812 | 61 | -1.625 |
| B | zac | 30 | 200 | 32.5 | -0.2204 | -16.127 | 22.118 | 61 | -1.772 |
| B | zac | F95 | 200 | 22.0 | -0.891 | -71.312 | 72.73 | 61 | -2.458 |
| C | main | 15 | 205 | 32.7 | -0.0603 | -5.096 | 10.443 | 0 | n/a |
| C | main | 30 | 205 | 32.2 | -0.2017 | -16.209 | 19.695 | 0 | n/a |
| C | main | F95 | 205 | 26.3 | -0.8615 | -68.07 | 68.629 | 0 | n/a |
| C | zac | 15 | 54 | 31.5 | -0.0113 | 0.591 | 6.869 | 16 | -1.673 |
| C | zac | 30 | 54 | 31.5 | -0.1643 | -2.441 | 9.284 | 16 | -1.826 |
| C | zac | F95 | 54 | 22.2 | -0.878 | -16.59 | 20.837 | 16 | -2.542 |

- A main: exits {'end_of_replay': 2, 'stop': 445, 'target': 149, 'time_stop': 84}; gapped stops 0; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 2
- A zac: exits {'end_of_replay': 1, 'stop': 350, 'target': 81, 'time_stop': 58}; gapped stops 136; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 1
- B main: exits {'stop': 170, 'target': 53, 'time_stop': 39}; gapped stops 0; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- B zac: exits {'stop': 141, 'target': 35, 'time_stop': 24}; gapped stops 61; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C main: exits {'stop': 128, 'target': 46, 'time_stop': 31}; gapped stops 0; drawdown halt dates ['2024-12-05']; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C zac: exits {'stop': 38, 'target': 12, 'time_stop': 4}; gapped stops 16; drawdown halt dates ['2023-04-26']; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0

Split by regime at entry:

| variant | ledger | regime at entry | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | CHOP | 15 | 89 | 38.2 | 0.1059 | 1.676 |
| A | main | CHOP | 30 | 89 | 38.2 | -0.0554 | -2.844 |
| A | main | CHOP | F95 | 89 | 32.6 | -0.808 | -23.936 |
| A | main | SQUEEZE | 15 | 57 | 24.6 | -0.35 | -7.753 |
| A | main | SQUEEZE | 30 | 57 | 21.1 | -0.5193 | -10.749 |
| A | main | SQUEEZE | F95 | 57 | 19.3 | -1.3093 | -24.729 |
| A | main | TREND_DOWN | 15 | 104 | 26.0 | -0.2043 | -9.03 |
| A | main | TREND_DOWN | 30 | 104 | 25.0 | -0.3367 | -14.215 |
| A | main | TREND_DOWN | F95 | 104 | 24.0 | -0.9546 | -38.411 |
| A | main | TREND_UP | 15 | 228 | 31.1 | -0.1271 | -13.584 |
| A | main | TREND_UP | 30 | 228 | 30.7 | -0.2653 | -26.016 |
| A | main | TREND_UP | F95 | 228 | 24.6 | -0.9104 | -84.033 |
| A | main | UNCLEAR | 15 | 202 | 34.2 | -0.0271 | -2.638 |
| A | main | UNCLEAR | 30 | 202 | 32.2 | -0.1719 | -13.309 |
| A | main | UNCLEAR | F95 | 202 | 28.7 | -0.8474 | -63.108 |
| A | zac | CHOP | 15 | 68 | 36.8 | 0.1277 | 1.22 |
| A | zac | CHOP | 30 | 68 | 35.3 | -0.0347 | -1.926 |
| A | zac | CHOP | F95 | 68 | 32.4 | -0.7925 | -16.608 |
| A | zac | SQUEEZE | 15 | 36 | 22.2 | -0.3085 | -3.266 |
| A | zac | SQUEEZE | 30 | 36 | 19.4 | -0.4757 | -4.935 |
| A | zac | SQUEEZE | F95 | 36 | 13.9 | -1.2564 | -12.72 |
| A | zac | TREND_DOWN | 15 | 69 | 34.8 | -0.0359 | -1.115 |
| A | zac | TREND_DOWN | 30 | 69 | 33.3 | -0.1674 | -4.245 |
| A | zac | TREND_DOWN | F95 | 69 | 24.6 | -0.7808 | -18.851 |
| A | zac | TREND_UP | 15 | 179 | 34.1 | -0.0671 | -3.122 |
| A | zac | TREND_UP | 30 | 179 | 32.4 | -0.2043 | -11.592 |
| A | zac | TREND_UP | F95 | 179 | 22.3 | -0.8446 | -51.119 |
| A | zac | UNCLEAR | 15 | 138 | 31.9 | -0.0976 | -6.741 |
| A | zac | UNCLEAR | 30 | 138 | 30.4 | -0.241 | -13.551 |
| A | zac | UNCLEAR | F95 | 138 | 23.9 | -0.91 | -45.33 |
| B | main | SQUEEZE | 15 | 29 (too few to say) | 20.7 | -0.4003 | -4.412 |
| B | main | SQUEEZE | 30 | 29 (too few to say) | 20.7 | -0.5696 | -6.078 |
| B | main | SQUEEZE | F95 | 29 (too few to say) | 17.2 | -1.3596 | -13.852 |
| B | main | TREND_UP | 15 | 233 | 32.2 | -0.0988 | -11.873 |
| B | main | TREND_UP | 30 | 233 | 31.8 | -0.2394 | -25.811 |
| B | main | TREND_UP | F95 | 233 | 25.3 | -0.8957 | -90.855 |
| B | zac | SQUEEZE | 15 | 17 (too few to say) | 35.3 | 0.0111 | 0.331 |
| B | zac | SQUEEZE | 30 | 17 (too few to say) | 29.4 | -0.1727 | -0.674 |
| B | zac | SQUEEZE | F95 | 17 (too few to say) | 17.6 | -1.0305 | -5.362 |
| B | zac | TREND_UP | 15 | 183 | 33.9 | -0.0848 | -4.632 |
| B | zac | TREND_UP | 30 | 183 | 32.8 | -0.2248 | -15.453 |
| B | zac | TREND_UP | F95 | 183 | 22.4 | -0.878 | -65.951 |
| C | main | SQUEEZE | 15 | 14 (too few to say) | 28.6 | -0.171 | -0.787 |
| C | main | SQUEEZE | 30 | 14 (too few to say) | 28.6 | -0.3475 | -1.442 |
| C | main | SQUEEZE | F95 | 14 (too few to say) | 21.4 | -1.1713 | -4.501 |
| C | main | TREND_UP | 15 | 191 | 33.0 | -0.0521 | -4.31 |
| C | main | TREND_UP | 30 | 191 | 32.5 | -0.191 | -14.767 |
| C | main | TREND_UP | F95 | 191 | 26.7 | -0.8388 | -63.569 |
| C | zac | SQUEEZE | 15 | 4 (too few to say) | 50.0 | 0.486 | 0.625 |
| C | zac | SQUEEZE | 30 | 4 (too few to say) | 50.0 | 0.2949 | 0.422 |
| C | zac | SQUEEZE | F95 | 4 (too few to say) | 25.0 | -0.5967 | -0.523 |
| C | zac | TREND_UP | 15 | 50 | 30.0 | -0.0511 | -0.034 |
| C | zac | TREND_UP | 30 | 50 | 30.0 | -0.201 | -2.863 |
| C | zac | TREND_UP | F95 | 50 | 22.0 | -0.9005 | -16.067 |

Split by setup:

| variant | ledger | setup | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | breakout | 15 | 222 | 33.3 | -0.0667 | -8.703 |
| A | main | breakout | 30 | 222 | 32.0 | -0.2166 | -20.495 |
| A | main | breakout | F95 | 222 | 27.5 | -0.916 | -75.524 |
| A | main | mean_reversion | 15 | 16 (too few to say) | 31.2 | -0.097 | -1.003 |
| A | main | mean_reversion | 30 | 16 (too few to say) | 31.2 | -0.2037 | -1.621 |
| A | main | mean_reversion | F95 | 16 (too few to say) | 25.0 | -0.702 | -4.507 |
| A | main | trend_pullback | 15 | 442 | 30.8 | -0.1128 | -21.623 |
| A | main | trend_pullback | 30 | 442 | 29.6 | -0.2566 | -45.016 |
| A | main | trend_pullback | F95 | 442 | 25.8 | -0.9275 | -154.186 |
| A | zac | breakout | 15 | 155 | 34.2 | -0.0906 | -5.644 |
| A | zac | breakout | 30 | 155 | 33.5 | -0.2414 | -13.03 |
| A | zac | breakout | F95 | 155 | 23.9 | -0.9452 | -47.497 |
| A | zac | mean_reversion | 15 | 13 (too few to say) | 38.5 | 0.0272 | 0.42 |
| A | zac | mean_reversion | 30 | 13 (too few to say) | 38.5 | -0.0866 | -0.046 |
| A | zac | mean_reversion | F95 | 13 (too few to say) | 23.1 | -0.6176 | -2.225 |
| A | zac | trend_pullback | 15 | 322 | 32.3 | -0.0518 | -7.801 |
| A | zac | trend_pullback | 30 | 322 | 30.1 | -0.1935 | -23.173 |
| A | zac | trend_pullback | F95 | 322 | 23.9 | -0.8547 | -94.907 |
| B | main | breakout | 15 | 102 | 30.4 | -0.1132 | -6.597 |
| B | main | breakout | 30 | 102 | 30.4 | -0.2601 | -12.516 |
| B | main | breakout | F95 | 102 | 25.5 | -0.9453 | -40.139 |
| B | main | trend_pullback | 15 | 160 | 31.2 | -0.1442 | -9.687 |
| B | main | trend_pullback | 30 | 160 | 30.6 | -0.2861 | -19.372 |
| B | main | trend_pullback | F95 | 160 | 23.8 | -0.9482 | -64.568 |
| B | zac | breakout | 15 | 74 | 40.5 | 0.0275 | 0.904 |
| B | zac | breakout | 30 | 74 | 39.2 | -0.1232 | -3.423 |
| B | zac | breakout | F95 | 74 | 24.3 | -0.8263 | -23.618 |
| B | zac | trend_pullback | 15 | 126 | 30.2 | -0.1378 | -5.206 |
| B | zac | trend_pullback | 30 | 126 | 28.6 | -0.2775 | -12.704 |
| B | zac | trend_pullback | F95 | 126 | 20.6 | -0.9289 | -47.694 |
| C | main | breakout | 15 | 76 | 32.9 | -0.0161 | -1.768 |
| C | main | breakout | 30 | 76 | 32.9 | -0.1603 | -5.778 |
| C | main | breakout | F95 | 76 | 27.6 | -0.8333 | -24.49 |
| C | main | trend_pullback | 15 | 129 | 32.6 | -0.0863 | -3.328 |
| C | main | trend_pullback | 30 | 129 | 31.8 | -0.226 | -10.431 |
| C | main | trend_pullback | F95 | 129 | 25.6 | -0.8782 | -43.58 |
| C | zac | breakout | 15 | 21 (too few to say) | 52.4 | 0.4282 | 3.424 |
| C | zac | breakout | 30 | 21 (too few to say) | 52.4 | 0.2788 | 2.344 |
| C | zac | breakout | F95 | 21 (too few to say) | 33.3 | -0.4184 | -2.695 |
| C | zac | trend_pullback | 15 | 33 | 18.2 | -0.291 | -2.833 |
| C | zac | trend_pullback | 30 | 33 | 18.2 | -0.4462 | -4.785 |
| C | zac | trend_pullback | F95 | 33 | 15.2 | -1.1705 | -13.895 |

Verdict line: CRYPTO, variant C, Zac-can-act ledger, 95 bps fee plus 5 bps each side: edge NOT shown. Net average R -0.878 over 54 trades is at or below zero.

