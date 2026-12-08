# Regime shadow replay: heldout

config hash 8d44a12eeaa08b49, code sha256 63769de61707ebd0
Paper replay from fetched bars. Not evidence for real money. Not part of the go-live checklist.
The held-out set can kill this idea. It very likely cannot confirm it.
Net percent and drawdown at the other cost levels re-price the base-run sizes (no re-sizing, no halts), so they can pass 100 percent of the book.

## primary2026, stocks

Buy and hold SPY: 7.38 percent (max drawdown 11.35 percent). Cash: 0.
Share of days per regime (229 days): {'CHOP': 22.7, 'SQUEEZE': 7.0, 'TREND_DOWN': 10.5, 'TREND_UP': 34.1, 'UNCLEAR': 25.8}

| variant | ledger | cost | trades | win % | avg R | net % of book | max DD % | gapped losses | gapped avg R |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | 5 | 192 | 34.4 | -0.0666 | -3.605 | 8.003 | 27 | -1.604 |
| A | main | 30 | 192 | 31.8 | -0.4691 | -26.6 | 28.144 | 27 | -2.096 |
| A | zac | 5 | 163 | 39.3 | 0.1299 | 8.986 | 9.439 | 22 | -1.545 |
| A | zac | 30 | 163 | 36.2 | -0.2723 | -10.841 | 18.153 | 22 | -2.002 |
| B | main | 5 | 91 | 34.1 | -0.1 | -4.126 | 8.972 | 13 | -1.422 |
| B | main | 30 | 91 | 31.9 | -0.5033 | -15.26 | 17.722 | 13 | -1.795 |
| B | zac | 5 | 79 | 26.6 | -0.2372 | -5.947 | 11.807 | 11 | -1.396 |
| B | zac | 30 | 79 | 26.6 | -0.6496 | -15.242 | 19.527 | 11 | -1.852 |
| C | main | 5 | 91 | 34.1 | -0.1 | -2.76 | 6.814 | 13 | -1.422 |
| C | main | 30 | 91 | 31.9 | -0.5033 | -12.303 | 14.507 | 13 | -1.795 |
| C | zac | 5 | 48 | 22.9 | -0.3146 | -5.585 | 8.712 | 6 | -1.52 |
| C | zac | 30 | 48 | 22.9 | -0.722 | -10.778 | 12.864 | 6 | -1.929 |

- A main: exits {'end_of_replay': 2, 'stop': 121, 'target': 45, 'time_stop': 24}; gapped stops 27; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 2
- A zac: exits {'end_of_replay': 2, 'stop': 94, 'target': 47, 'time_stop': 20}; gapped stops 22; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 2
- B main: exits {'stop': 58, 'target': 18, 'time_stop': 15}; gapped stops 13; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- B zac: exits {'stop': 57, 'target': 16, 'time_stop': 6}; gapped stops 11; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C main: exits {'stop': 58, 'target': 18, 'time_stop': 15}; gapped stops 13; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C zac: exits {'stop': 36, 'target': 9, 'time_stop': 3}; gapped stops 6; drawdown halt dates ['2026-06-23']; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0

Split by regime at entry:

| variant | ledger | regime at entry | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | CHOP | 5 | 43 | 30.2 | -0.2003 | -5.706 |
| A | main | CHOP | 30 | 43 | 25.6 | -0.5638 | -10.882 |
| A | main | SQUEEZE | 5 | 12 (too few to say) | 50.0 | 0.4882 | 2.107 |
| A | main | SQUEEZE | 30 | 12 (too few to say) | 50.0 | 0.0282 | 0.71 |
| A | main | TREND_DOWN | 5 | 13 (too few to say) | 38.5 | 0.1752 | 0.467 |
| A | main | TREND_DOWN | 30 | 13 (too few to say) | 30.8 | -0.1833 | -1.099 |
| A | main | TREND_UP | 5 | 75 | 37.3 | -0.0145 | 0.693 |
| A | main | TREND_UP | 30 | 75 | 34.7 | -0.4301 | -8.412 |
| A | main | UNCLEAR | 5 | 49 | 28.6 | -0.2289 | -1.166 |
| A | main | UNCLEAR | 30 | 49 | 28.6 | -0.6432 | -6.917 |
| A | zac | CHOP | 5 | 34 | 41.2 | 0.0716 | 0.833 |
| A | zac | CHOP | 30 | 34 | 35.3 | -0.2627 | -3.258 |
| A | zac | SQUEEZE | 5 | 15 (too few to say) | 66.7 | 0.9816 | 4.629 |
| A | zac | SQUEEZE | 30 | 15 (too few to say) | 60.0 | 0.606 | 2.821 |
| A | zac | TREND_DOWN | 5 | 19 (too few to say) | 52.6 | 0.4354 | 3.177 |
| A | zac | TREND_DOWN | 30 | 19 (too few to say) | 42.1 | 0.0739 | 0.826 |
| A | zac | TREND_UP | 5 | 62 | 27.4 | -0.1745 | -4.418 |
| A | zac | TREND_UP | 30 | 62 | 27.4 | -0.5963 | -11.948 |
| A | zac | UNCLEAR | 5 | 33 | 39.4 | 0.1991 | 4.765 |
| A | zac | UNCLEAR | 30 | 33 | 39.4 | -0.2721 | 0.718 |
| B | main | CHOP | 5 | 11 (too few to say) | 27.3 | -0.2842 | -2.618 |
| B | main | CHOP | 30 | 11 (too few to say) | 27.3 | -0.6017 | -3.866 |
| B | main | SQUEEZE | 5 | 3 (too few to say) | 33.3 | 0.0778 | 0.272 |
| B | main | SQUEEZE | 30 | 3 (too few to say) | 33.3 | -0.3227 | -0.102 |
| B | main | TREND_UP | 5 | 77 | 35.1 | -0.0806 | -1.781 |
| B | main | TREND_UP | 30 | 77 | 32.5 | -0.4963 | -11.293 |
| B | zac | CHOP | 5 | 10 (too few to say) | 30.0 | 0.0093 | 0.879 |
| B | zac | CHOP | 30 | 10 (too few to say) | 30.0 | -0.3066 | -0.224 |
| B | zac | TREND_UP | 5 | 69 | 26.1 | -0.273 | -6.826 |
| B | zac | TREND_UP | 30 | 69 | 26.1 | -0.6993 | -15.018 |
| C | main | CHOP | 5 | 11 (too few to say) | 27.3 | -0.2842 | -1.243 |
| C | main | CHOP | 30 | 11 (too few to say) | 27.3 | -0.6017 | -1.815 |
| C | main | SQUEEZE | 5 | 3 (too few to say) | 33.3 | 0.0778 | 0.2 |
| C | main | SQUEEZE | 30 | 3 (too few to say) | 33.3 | -0.3227 | -0.077 |
| C | main | TREND_UP | 5 | 77 | 35.1 | -0.0806 | -1.716 |
| C | main | TREND_UP | 30 | 77 | 32.5 | -0.4963 | -10.411 |
| C | zac | CHOP | 5 | 4 (too few to say) | 25.0 | -0.1605 | 0.037 |
| C | zac | CHOP | 30 | 4 (too few to say) | 25.0 | -0.516 | -0.147 |
| C | zac | TREND_UP | 5 | 44 | 22.7 | -0.3286 | -5.622 |
| C | zac | TREND_UP | 30 | 44 | 22.7 | -0.7408 | -10.631 |

Split by setup:

| variant | ledger | setup | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | breakout | 5 | 22 (too few to say) | 45.5 | 0.1971 | 3.582 |
| A | main | breakout | 30 | 22 (too few to say) | 36.4 | -0.2194 | 0.948 |
| A | main | mean_reversion | 5 | 11 (too few to say) | 36.4 | 0.0781 | -0.441 |
| A | main | mean_reversion | 30 | 11 (too few to say) | 36.4 | -0.2595 | -1.711 |
| A | main | trend_pullback | 5 | 159 | 32.7 | -0.113 | -6.747 |
| A | main | trend_pullback | 30 | 159 | 30.8 | -0.5181 | -25.837 |
| A | zac | breakout | 5 | 20 (too few to say) | 50.0 | 0.4708 | 5.749 |
| A | zac | breakout | 30 | 20 (too few to say) | 40.0 | 0.0909 | 3.303 |
| A | zac | mean_reversion | 5 | 7 (too few to say) | 42.9 | 0.4563 | 3.122 |
| A | zac | mean_reversion | 30 | 7 (too few to say) | 42.9 | 0.1499 | 2.335 |
| A | zac | trend_pullback | 5 | 136 | 37.5 | 0.063 | 0.115 |
| A | zac | trend_pullback | 30 | 136 | 35.3 | -0.3475 | -16.48 |
| B | main | breakout | 5 | 16 (too few to say) | 37.5 | 0.0809 | 1.789 |
| B | main | breakout | 30 | 16 (too few to say) | 37.5 | -0.3473 | -0.189 |
| B | main | mean_reversion | 5 | 11 (too few to say) | 27.3 | -0.2842 | -2.618 |
| B | main | mean_reversion | 30 | 11 (too few to say) | 27.3 | -0.6017 | -3.866 |
| B | main | trend_pullback | 5 | 64 | 34.4 | -0.1135 | -3.297 |
| B | main | trend_pullback | 30 | 64 | 31.2 | -0.5254 | -11.206 |
| B | zac | breakout | 5 | 10 (too few to say) | 30.0 | 0.0696 | 1.889 |
| B | zac | breakout | 30 | 10 (too few to say) | 30.0 | -0.3893 | 0.687 |
| B | zac | mean_reversion | 5 | 10 (too few to say) | 30.0 | 0.0093 | 0.879 |
| B | zac | mean_reversion | 30 | 10 (too few to say) | 30.0 | -0.3066 | -0.224 |
| B | zac | trend_pullback | 5 | 59 | 25.4 | -0.331 | -8.715 |
| B | zac | trend_pullback | 30 | 59 | 25.4 | -0.7519 | -15.705 |
| C | main | breakout | 5 | 16 (too few to say) | 37.5 | 0.0809 | 1.686 |
| C | main | breakout | 30 | 16 (too few to say) | 37.5 | -0.3473 | -0.056 |
| C | main | mean_reversion | 5 | 11 (too few to say) | 27.3 | -0.2842 | -1.243 |
| C | main | mean_reversion | 30 | 11 (too few to say) | 27.3 | -0.6017 | -1.815 |
| C | main | trend_pullback | 5 | 64 | 34.4 | -0.1135 | -3.203 |
| C | main | trend_pullback | 30 | 64 | 31.2 | -0.5254 | -10.432 |
| C | zac | breakout | 5 | 10 (too few to say) | 30.0 | 0.0696 | 1.922 |
| C | zac | breakout | 30 | 10 (too few to say) | 30.0 | -0.3893 | 0.844 |
| C | zac | mean_reversion | 5 | 4 (too few to say) | 25.0 | -0.1605 | 0.037 |
| C | zac | mean_reversion | 30 | 4 (too few to say) | 25.0 | -0.516 | -0.147 |
| C | zac | trend_pullback | 5 | 34 | 20.6 | -0.4457 | -7.544 |
| C | zac | trend_pullback | 30 | 34 | 20.6 | -0.8441 | -11.475 |

ETF-only cut (the same trades filtered, not a re-run):

| variant | ledger | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- |
| A | main | 5 | 69 | 24.6 | -0.4074 | -5.022 |
| A | main | 30 | 69 | 20.3 | -0.984 | -13.568 |
| A | zac | 5 | 62 | 33.9 | -0.051 | 0.794 |
| A | zac | 30 | 62 | 32.3 | -0.6212 | -6.974 |
| B | main | 5 | 37 | 27.0 | -0.342 | -2.838 |
| B | main | 30 | 37 | 21.6 | -0.9207 | -7.504 |
| B | zac | 5 | 31 | 19.4 | -0.4397 | -3.327 |
| B | zac | 30 | 31 | 19.4 | -1.0346 | -7.104 |
| C | main | 5 | 37 | 27.0 | -0.342 | -2.796 |
| C | main | 30 | 37 | 21.6 | -0.9207 | -6.977 |
| C | zac | 5 | 20 (too few to say) | 15.0 | -0.5343 | -2.474 |
| C | zac | 30 | 20 (too few to say) | 15.0 | -1.1123 | -4.712 |

Verdict line: STOCKS, variant C, Zac-can-act ledger, 30 bps each side: edge NOT shown. Net average R -0.722 over 48 trades is at or below zero.

## primary2026, crypto

Buy and hold BTC-USD: -31.95 percent (max drawdown 39.64 percent). Cash: 0.
Share of days per regime (334 days): {'CHOP': 12.9, 'SQUEEZE': 10.8, 'TREND_DOWN': 33.8, 'TREND_UP': 17.1, 'UNCLEAR': 25.4}

| variant | ledger | cost | trades | win % | avg R | net % of book | max DD % | gapped losses | gapped avg R |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | 15 | 182 | 24.2 | -0.3006 | -17.476 | 19.044 | 0 | n/a |
| A | main | 30 | 182 | 24.2 | -0.4753 | -27.873 | 29.004 | 0 | n/a |
| A | main | F95 | 182 | 20.9 | -1.2907 | -76.391 | 76.466 | 0 | n/a |
| A | zac | 15 | 121 | 20.7 | -0.6167 | -24.194 | 24.194 | 46 | -1.716 |
| A | zac | 30 | 121 | 19.0 | -0.7923 | -30.458 | 30.458 | 46 | -1.889 |
| A | zac | F95 | 121 | 10.7 | -1.6118 | -59.693 | 59.693 | 46 | -2.696 |
| B | main | 15 | 41 | 29.3 | -0.129 | -1.392 | 5.499 | 0 | n/a |
| B | main | 30 | 41 | 29.3 | -0.3127 | -3.927 | 6.836 | 0 | n/a |
| B | main | F95 | 41 | 24.4 | -1.1697 | -15.757 | 16.293 | 0 | n/a |
| B | zac | 15 | 25 (too few to say) | 16.0 | -0.5274 | -4.909 | 5.209 | 9 | -1.787 |
| B | zac | 30 | 25 (too few to say) | 16.0 | -0.7072 | -6.391 | 6.455 | 9 | -1.971 |
| B | zac | F95 | 25 (too few to say) | 12.0 | -1.5461 | -13.304 | 13.304 | 9 | -2.831 |
| C | main | 15 | 41 | 29.3 | -0.129 | -2.053 | 5.487 | 0 | n/a |
| C | main | 30 | 41 | 29.3 | -0.3127 | -4.365 | 6.709 | 0 | n/a |
| C | main | F95 | 41 | 24.4 | -1.1697 | -15.157 | 15.562 | 0 | n/a |
| C | zac | 15 | 25 (too few to say) | 16.0 | -0.5274 | -4.763 | 5.082 | 9 | -1.787 |
| C | zac | 30 | 25 (too few to say) | 16.0 | -0.7072 | -6.121 | 6.225 | 9 | -1.971 |
| C | zac | F95 | 25 (too few to say) | 12.0 | -1.5461 | -12.462 | 12.462 | 9 | -2.831 |

- A main: exits {'stop': 136, 'target': 36, 'time_stop': 10}; gapped stops 0; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- A zac: exits {'stop': 103, 'target': 10, 'time_stop': 8}; gapped stops 46; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- B main: exits {'stop': 27, 'target': 9, 'time_stop': 5}; gapped stops 0; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- B zac: exits {'stop': 21, 'target': 3, 'time_stop': 1}; gapped stops 9; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C main: exits {'stop': 27, 'target': 9, 'time_stop': 5}; gapped stops 0; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C zac: exits {'stop': 21, 'target': 3, 'time_stop': 1}; gapped stops 9; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0

Split by regime at entry:

| variant | ledger | regime at entry | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | CHOP | 15 | 35 | 17.1 | -0.4933 | -5.205 |
| A | main | CHOP | 30 | 35 | 17.1 | -0.6803 | -7.216 |
| A | main | CHOP | F95 | 35 | 17.1 | -1.553 | -16.601 |
| A | main | SQUEEZE | 15 | 18 (too few to say) | 27.8 | -0.1354 | 0.338 |
| A | main | SQUEEZE | 30 | 18 (too few to say) | 27.8 | -0.3504 | -0.696 |
| A | main | SQUEEZE | F95 | 18 (too few to say) | 27.8 | -1.3541 | -5.524 |
| A | main | TREND_DOWN | 15 | 60 | 30.0 | -0.1346 | -2.764 |
| A | main | TREND_DOWN | 30 | 60 | 30.0 | -0.2877 | -6.171 |
| A | main | TREND_DOWN | F95 | 60 | 25.0 | -1.0019 | -22.073 |
| A | main | TREND_UP | 15 | 34 | 26.5 | -0.2255 | -2.502 |
| A | main | TREND_UP | 30 | 34 | 26.5 | -0.4092 | -4.455 |
| A | main | TREND_UP | F95 | 34 | 20.6 | -1.2665 | -13.569 |
| A | main | UNCLEAR | 15 | 35 | 17.1 | -0.5503 | -7.344 |
| A | main | UNCLEAR | 30 | 35 | 17.1 | -0.7204 | -9.335 |
| A | main | UNCLEAR | F95 | 35 | 14.3 | -1.5143 | -18.624 |
| A | zac | CHOP | 15 | 25 (too few to say) | 8.0 | -0.9389 | -6.854 |
| A | zac | CHOP | 30 | 25 (too few to say) | 4.0 | -1.1159 | -8.152 |
| A | zac | CHOP | F95 | 25 (too few to say) | 0.0 | -1.9421 | -14.205 |
| A | zac | SQUEEZE | 15 | 13 (too few to say) | 7.7 | -0.711 | -2.064 |
| A | zac | SQUEEZE | 30 | 13 (too few to say) | 7.7 | -0.929 | -2.718 |
| A | zac | SQUEEZE | F95 | 13 (too few to say) | 7.7 | -1.9462 | -5.774 |
| A | zac | TREND_DOWN | 15 | 33 | 39.4 | -0.2233 | -3.174 |
| A | zac | TREND_DOWN | 30 | 33 | 36.4 | -0.3792 | -4.99 |
| A | zac | TREND_DOWN | F95 | 33 | 21.2 | -1.1067 | -13.467 |
| A | zac | TREND_UP | 15 | 20 (too few to say) | 20.0 | -0.4299 | -2.965 |
| A | zac | TREND_UP | 30 | 20 (too few to say) | 20.0 | -0.6085 | -3.942 |
| A | zac | TREND_UP | F95 | 20 (too few to say) | 15.0 | -1.4417 | -8.504 |
| A | zac | UNCLEAR | 15 | 30 | 16.7 | -0.8648 | -9.137 |
| A | zac | UNCLEAR | 30 | 30 | 16.7 | -1.0405 | -10.656 |
| A | zac | UNCLEAR | F95 | 30 | 6.7 | -1.8607 | -17.743 |
| B | main | SQUEEZE | 15 | 6 (too few to say) | 50.0 | 0.5733 | 1.64 |
| B | main | SQUEEZE | 30 | 6 (too few to say) | 50.0 | 0.3805 | 1.283 |
| B | main | SQUEEZE | F95 | 6 (too few to say) | 50.0 | -0.5194 | -0.387 |
| B | main | TREND_UP | 15 | 35 | 25.7 | -0.2494 | -3.032 |
| B | main | TREND_UP | 30 | 35 | 25.7 | -0.4315 | -5.21 |
| B | main | TREND_UP | F95 | 35 | 20.0 | -1.2812 | -15.371 |
| B | zac | SQUEEZE | 15 | 4 (too few to say) | 0.0 | -0.9724 | -1.048 |
| B | zac | SQUEEZE | 30 | 4 (too few to say) | 0.0 | -1.1714 | -1.279 |
| B | zac | SQUEEZE | F95 | 4 (too few to say) | 0.0 | -2.1001 | -2.356 |
| B | zac | TREND_UP | 15 | 21 (too few to say) | 19.0 | -0.4427 | -3.861 |
| B | zac | TREND_UP | 30 | 21 (too few to say) | 19.0 | -0.6188 | -5.111 |
| B | zac | TREND_UP | F95 | 21 (too few to say) | 14.3 | -1.4406 | -10.948 |
| C | main | SQUEEZE | 15 | 6 (too few to say) | 50.0 | 0.5733 | 1.235 |
| C | main | SQUEEZE | 30 | 6 (too few to say) | 50.0 | 0.3805 | 0.968 |
| C | main | SQUEEZE | F95 | 6 (too few to say) | 50.0 | -0.5194 | -0.277 |
| C | main | TREND_UP | 15 | 35 | 25.7 | -0.2494 | -3.288 |
| C | main | TREND_UP | 30 | 35 | 25.7 | -0.4315 | -5.334 |
| C | main | TREND_UP | F95 | 35 | 20.0 | -1.2812 | -14.88 |
| C | zac | SQUEEZE | 15 | 4 (too few to say) | 0.0 | -0.9724 | -0.785 |
| C | zac | SQUEEZE | 30 | 4 (too few to say) | 0.0 | -1.1714 | -0.958 |
| C | zac | SQUEEZE | F95 | 4 (too few to say) | 0.0 | -2.1001 | -1.763 |
| C | zac | TREND_UP | 15 | 21 (too few to say) | 19.0 | -0.4427 | -3.978 |
| C | zac | TREND_UP | 30 | 21 (too few to say) | 19.0 | -0.6188 | -5.164 |
| C | zac | TREND_UP | F95 | 21 (too few to say) | 14.3 | -1.4406 | -10.698 |

Split by setup:

| variant | ledger | setup | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | breakout | 15 | 53 | 34.0 | 0.0253 | 0.359 |
| A | main | breakout | 30 | 53 | 34.0 | -0.1457 | -2.559 |
| A | main | breakout | F95 | 53 | 28.3 | -0.9434 | -16.173 |
| A | main | mean_reversion | 15 | 4 (too few to say) | 0.0 | -1.0878 | -1.502 |
| A | main | mean_reversion | 30 | 4 (too few to say) | 0.0 | -1.2648 | -1.744 |
| A | main | mean_reversion | F95 | 4 (too few to say) | 0.0 | -2.0906 | -2.869 |
| A | main | trend_pullback | 15 | 125 | 20.8 | -0.4136 | -16.332 |
| A | main | trend_pullback | 30 | 125 | 20.8 | -0.5898 | -23.57 |
| A | main | trend_pullback | F95 | 125 | 18.4 | -1.4123 | -57.349 |
| A | zac | breakout | 15 | 32 | 15.6 | -0.7778 | -8.178 |
| A | zac | breakout | 30 | 32 | 15.6 | -0.9499 | -9.79 |
| A | zac | breakout | F95 | 32 | 6.2 | -1.753 | -17.312 |
| A | zac | mean_reversion | 15 | 2 (too few to say) | 100.0 | 0.4338 | 0.204 |
| A | zac | mean_reversion | 30 | 2 (too few to say) | 100.0 | 0.2443 | 0.116 |
| A | zac | mean_reversion | F95 | 2 (too few to say) | 0.0 | -0.6403 | -0.294 |
| A | zac | trend_pullback | 15 | 87 | 20.7 | -0.5816 | -16.219 |
| A | zac | trend_pullback | 30 | 87 | 18.4 | -0.7582 | -20.784 |
| A | zac | trend_pullback | F95 | 87 | 12.6 | -1.5822 | -42.088 |
| B | main | breakout | 15 | 18 (too few to say) | 38.9 | 0.1846 | 1.996 |
| B | main | breakout | 30 | 18 (too few to say) | 38.9 | 0.0046 | 0.953 |
| B | main | breakout | F95 | 18 (too few to say) | 33.3 | -0.8354 | -3.914 |
| B | main | trend_pullback | 15 | 23 (too few to say) | 21.7 | -0.3744 | -3.387 |
| B | main | trend_pullback | 30 | 23 (too few to say) | 21.7 | -0.5609 | -4.88 |
| B | main | trend_pullback | F95 | 23 (too few to say) | 17.4 | -1.4313 | -11.843 |
| B | zac | breakout | 15 | 10 (too few to say) | 10.0 | -0.8148 | -2.189 |
| B | zac | breakout | 30 | 10 (too few to say) | 10.0 | -0.9887 | -2.707 |
| B | zac | breakout | F95 | 10 (too few to say) | 10.0 | -1.8002 | -5.127 |
| B | zac | trend_pullback | 15 | 15 (too few to say) | 20.0 | -0.3358 | -2.72 |
| B | zac | trend_pullback | 30 | 15 (too few to say) | 20.0 | -0.5195 | -3.683 |
| B | zac | trend_pullback | F95 | 15 (too few to say) | 13.3 | -1.3768 | -8.177 |
| C | main | breakout | 15 | 18 (too few to say) | 38.9 | 0.1846 | 1.472 |
| C | main | breakout | 30 | 18 (too few to say) | 38.9 | 0.0046 | 0.551 |
| C | main | breakout | F95 | 18 (too few to say) | 33.3 | -0.8354 | -3.747 |
| C | main | trend_pullback | 15 | 23 (too few to say) | 21.7 | -0.3744 | -3.525 |
| C | main | trend_pullback | 30 | 23 (too few to say) | 21.7 | -0.5609 | -4.916 |
| C | main | trend_pullback | F95 | 23 (too few to say) | 17.4 | -1.4313 | -11.409 |
| C | zac | breakout | 15 | 10 (too few to say) | 10.0 | -0.8148 | -1.864 |
| C | zac | breakout | 30 | 10 (too few to say) | 10.0 | -0.9887 | -2.306 |
| C | zac | breakout | F95 | 10 (too few to say) | 10.0 | -1.8002 | -4.368 |
| C | zac | trend_pullback | 15 | 15 (too few to say) | 20.0 | -0.3358 | -2.898 |
| C | zac | trend_pullback | 30 | 15 (too few to say) | 20.0 | -0.5195 | -3.815 |
| C | zac | trend_pullback | F95 | 15 (too few to say) | 13.3 | -1.3768 | -8.094 |

Verdict line: CRYPTO, variant C, Zac-can-act ledger, 95 bps fee plus 5 bps each side: edge NOT shown. 25 trades is too few to say (average R -1.5461).

## interleaved, stocks

Buy and hold SPY: 33.1 percent (max drawdown 11.89 percent). Cash: 0.
Share of days per regime (333 days): {'CHOP': 10.8, 'SQUEEZE': 6.6, 'TREND_DOWN': 13.8, 'TREND_UP': 41.1, 'UNCLEAR': 27.6}

| variant | ledger | cost | trades | win % | avg R | net % of book | max DD % | gapped losses | gapped avg R |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | 5 | 225 | 37.8 | -0.0862 | -8.927 | 18.534 | 21 | -1.779 |
| A | main | 30 | 225 | 33.8 | -0.4793 | -32.761 | 34.817 | 21 | -2.266 |
| A | zac | 5 | 186 | 38.7 | 0.0599 | 2.355 | 10.059 | 16 | -1.413 |
| A | zac | 30 | 186 | 36.0 | -0.359 | -20.025 | 21.391 | 16 | -1.892 |
| B | main | 5 | 134 | 34.3 | -0.0712 | -3.972 | 6.188 | 14 | -1.293 |
| B | main | 30 | 134 | 32.1 | -0.5008 | -19.354 | 19.702 | 14 | -1.797 |
| B | zac | 5 | 106 | 28.3 | -0.242 | -9.145 | 10.368 | 12 | -1.348 |
| B | zac | 30 | 106 | 28.3 | -0.7099 | -21.593 | 22.223 | 12 | -1.822 |
| C | main | 5 | 134 | 34.3 | -0.0712 | -6.186 | 6.84 | 14 | -1.293 |
| C | main | 30 | 134 | 32.1 | -0.5008 | -19.376 | 19.724 | 14 | -1.797 |
| C | zac | 5 | 106 | 28.3 | -0.242 | -9.14 | 10.066 | 12 | -1.348 |
| C | zac | 30 | 106 | 28.3 | -0.7099 | -19.974 | 20.617 | 12 | -1.822 |

- A main: exits {'stop': 134, 'target': 43, 'time_stop': 48}; gapped stops 21; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 2; closed by end of replay 0
- A zac: exits {'stop': 110, 'target': 45, 'time_stop': 31}; gapped stops 16; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- B main: exits {'stop': 84, 'target': 26, 'time_stop': 24}; gapped stops 14; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- B zac: exits {'stop': 74, 'target': 18, 'time_stop': 14}; gapped stops 12; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C main: exits {'stop': 84, 'target': 26, 'time_stop': 24}; gapped stops 14; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C zac: exits {'stop': 74, 'target': 18, 'time_stop': 14}; gapped stops 12; drawdown halt dates ['2025-11-14']; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0

Split by regime at entry:

| variant | ledger | regime at entry | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | CHOP | 5 | 28 (too few to say) | 53.6 | 0.3754 | 3.215 |
| A | main | CHOP | 30 | 28 (too few to say) | 46.4 | -0.0159 | 0.333 |
| A | main | SQUEEZE | 5 | 11 (too few to say) | 27.3 | -0.2517 | -0.659 |
| A | main | SQUEEZE | 30 | 11 (too few to say) | 27.3 | -0.7357 | -1.819 |
| A | main | TREND_DOWN | 5 | 34 | 38.2 | -0.4768 | -9.347 |
| A | main | TREND_DOWN | 30 | 34 | 29.4 | -0.7611 | -12.935 |
| A | main | TREND_UP | 5 | 93 | 35.5 | -0.1354 | -3.689 |
| A | main | TREND_UP | 30 | 93 | 31.2 | -0.5548 | -13.692 |
| A | main | UNCLEAR | 5 | 59 | 35.6 | 0.0283 | 1.552 |
| A | main | UNCLEAR | 30 | 59 | 35.6 | -0.3701 | -4.649 |
| A | zac | CHOP | 5 | 12 (too few to say) | 25.0 | -0.3381 | -1.684 |
| A | zac | CHOP | 30 | 12 (too few to say) | 16.7 | -0.7515 | -3.159 |
| A | zac | SQUEEZE | 5 | 9 (too few to say) | 55.6 | 0.7446 | 3.252 |
| A | zac | SQUEEZE | 30 | 9 (too few to say) | 44.4 | 0.271 | 2.17 |
| A | zac | TREND_DOWN | 5 | 29 (too few to say) | 41.4 | 0.0341 | -1.189 |
| A | zac | TREND_DOWN | 30 | 29 (too few to say) | 34.5 | -0.2598 | -4.503 |
| A | zac | TREND_UP | 5 | 83 | 30.1 | -0.2234 | -7.592 |
| A | zac | TREND_UP | 30 | 83 | 28.9 | -0.6811 | -17.744 |
| A | zac | UNCLEAR | 5 | 53 | 50.9 | 0.4915 | 9.568 |
| A | zac | UNCLEAR | 30 | 53 | 50.9 | 0.073 | 3.211 |
| B | main | CHOP | 5 | 6 (too few to say) | 83.3 | 1.7466 | 3.793 |
| B | main | CHOP | 30 | 6 (too few to say) | 83.3 | 1.4601 | 3.186 |
| B | main | SQUEEZE | 5 | 11 (too few to say) | 54.5 | 0.7999 | 3.691 |
| B | main | SQUEEZE | 30 | 11 (too few to say) | 54.5 | 0.3895 | 2.467 |
| B | main | TREND_UP | 5 | 117 | 29.9 | -0.2464 | -11.456 |
| B | main | TREND_UP | 30 | 117 | 27.4 | -0.685 | -25.006 |
| B | zac | CHOP | 5 | 3 (too few to say) | 100.0 | 2.0053 | 2.056 |
| B | zac | CHOP | 30 | 3 (too few to say) | 100.0 | 1.6308 | 1.693 |
| B | zac | SQUEEZE | 5 | 13 (too few to say) | 38.5 | 0.2354 | 1.499 |
| B | zac | SQUEEZE | 30 | 13 (too few to say) | 38.5 | -0.2156 | -0.039 |
| B | zac | TREND_UP | 5 | 90 | 24.4 | -0.3859 | -12.7 |
| B | zac | TREND_UP | 30 | 90 | 24.4 | -0.8593 | -23.247 |
| C | main | CHOP | 5 | 6 (too few to say) | 83.3 | 1.7466 | 1.404 |
| C | main | CHOP | 30 | 6 (too few to say) | 83.3 | 1.4601 | 1.168 |
| C | main | SQUEEZE | 5 | 11 (too few to say) | 54.5 | 0.7999 | 2.766 |
| C | main | SQUEEZE | 30 | 11 (too few to say) | 54.5 | 0.3895 | 1.864 |
| C | main | TREND_UP | 5 | 117 | 29.9 | -0.2464 | -10.356 |
| C | main | TREND_UP | 30 | 117 | 27.4 | -0.685 | -22.408 |
| C | zac | CHOP | 5 | 3 (too few to say) | 100.0 | 2.0053 | 0.72 |
| C | zac | CHOP | 30 | 3 (too few to say) | 100.0 | 1.6308 | 0.58 |
| C | zac | SQUEEZE | 5 | 13 (too few to say) | 38.5 | 0.2354 | 1.2 |
| C | zac | SQUEEZE | 30 | 13 (too few to say) | 38.5 | -0.2156 | 0.066 |
| C | zac | TREND_UP | 5 | 90 | 24.4 | -0.3859 | -11.06 |
| C | zac | TREND_UP | 30 | 90 | 24.4 | -0.8593 | -20.62 |

Split by setup:

| variant | ledger | setup | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | breakout | 5 | 46 | 43.5 | -0.1783 | -6.933 |
| A | main | breakout | 30 | 46 | 37.0 | -0.5429 | -11.779 |
| A | main | mean_reversion | 5 | 6 (too few to say) | 16.7 | -0.5459 | -0.699 |
| A | main | mean_reversion | 30 | 6 (too few to say) | 16.7 | -1.0611 | -1.278 |
| A | main | trend_pullback | 5 | 173 | 37.0 | -0.0457 | -1.295 |
| A | main | trend_pullback | 30 | 173 | 33.5 | -0.4423 | -19.704 |
| A | zac | breakout | 5 | 38 | 52.6 | 0.4977 | 4.802 |
| A | zac | breakout | 30 | 38 | 47.4 | 0.0956 | 0.209 |
| A | zac | mean_reversion | 5 | 4 (too few to say) | 50.0 | 0.0309 | 0.016 |
| A | zac | mean_reversion | 30 | 4 (too few to say) | 50.0 | -0.5716 | -0.475 |
| A | zac | trend_pullback | 5 | 144 | 34.7 | -0.0548 | -2.463 |
| A | zac | trend_pullback | 30 | 144 | 32.6 | -0.4731 | -19.759 |
| B | main | breakout | 5 | 29 (too few to say) | 44.8 | 0.168 | 1.112 |
| B | main | breakout | 30 | 29 (too few to say) | 41.4 | -0.2138 | -2.087 |
| B | main | mean_reversion | 5 | 6 (too few to say) | 83.3 | 1.7466 | 3.793 |
| B | main | mean_reversion | 30 | 6 (too few to say) | 83.3 | 1.4601 | 3.186 |
| B | main | trend_pullback | 5 | 99 | 28.3 | -0.2515 | -8.876 |
| B | main | trend_pullback | 30 | 99 | 26.3 | -0.7037 | -20.453 |
| B | zac | breakout | 5 | 30 | 36.7 | 0.0719 | -1.4 |
| B | zac | breakout | 30 | 30 | 36.7 | -0.3656 | -4.899 |
| B | zac | mean_reversion | 5 | 3 (too few to say) | 100.0 | 2.0053 | 2.056 |
| B | zac | mean_reversion | 30 | 3 (too few to say) | 100.0 | 1.6308 | 1.693 |
| B | zac | trend_pullback | 5 | 73 | 21.9 | -0.4634 | -9.801 |
| B | zac | trend_pullback | 30 | 73 | 21.9 | -0.9476 | -18.387 |
| C | main | breakout | 5 | 29 (too few to say) | 44.8 | 0.168 | 0.56 |
| C | main | breakout | 30 | 29 (too few to say) | 41.4 | -0.2138 | -2.106 |
| C | main | mean_reversion | 5 | 6 (too few to say) | 83.3 | 1.7466 | 1.404 |
| C | main | mean_reversion | 30 | 6 (too few to say) | 83.3 | 1.4601 | 1.168 |
| C | main | trend_pullback | 5 | 99 | 28.3 | -0.2515 | -8.15 |
| C | main | trend_pullback | 30 | 99 | 26.3 | -0.7037 | -18.437 |
| C | zac | breakout | 5 | 30 | 36.7 | 0.0719 | -1.191 |
| C | zac | breakout | 30 | 30 | 36.7 | -0.3656 | -4.119 |
| C | zac | mean_reversion | 5 | 3 (too few to say) | 100.0 | 2.0053 | 0.72 |
| C | zac | mean_reversion | 30 | 3 (too few to say) | 100.0 | 1.6308 | 0.58 |
| C | zac | trend_pullback | 5 | 73 | 21.9 | -0.4634 | -8.669 |
| C | zac | trend_pullback | 30 | 73 | 21.9 | -0.9476 | -16.434 |

ETF-only cut (the same trades filtered, not a re-run):

| variant | ledger | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- |
| A | main | 5 | 67 | 32.8 | -0.2206 | -2.14 |
| A | main | 30 | 67 | 26.9 | -0.7793 | -9.559 |
| A | zac | 5 | 65 | 33.8 | -0.1171 | -1.669 |
| A | zac | 30 | 65 | 29.2 | -0.6961 | -9.656 |
| B | main | 5 | 40 | 30.0 | -0.2001 | -0.633 |
| B | main | 30 | 40 | 30.0 | -0.8743 | -5.479 |
| B | zac | 5 | 43 | 25.6 | -0.298 | -2.509 |
| B | zac | 30 | 43 | 25.6 | -0.97 | -7.7 |
| C | main | 5 | 40 | 30.0 | -0.2001 | -1.682 |
| C | main | 30 | 40 | 30.0 | -0.8743 | -5.894 |
| C | zac | 5 | 43 | 25.6 | -0.298 | -3.284 |
| C | zac | 30 | 43 | 25.6 | -0.97 | -7.9 |

Verdict line: STOCKS, variant C, Zac-can-act ledger, 30 bps each side: edge NOT shown. Net average R -0.7099 over 106 trades is at or below zero.

## interleaved, crypto

Buy and hold BTC-USD: -13.01 percent (max drawdown 52.28 percent). Cash: 0.
Share of days per regime (481 days): {'CHOP': 9.8, 'SQUEEZE': 10.4, 'TREND_DOWN': 20.6, 'TREND_UP': 31.4, 'UNCLEAR': 27.9}

| variant | ledger | cost | trades | win % | avg R | net % of book | max DD % | gapped losses | gapped avg R |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | 15 | 325 | 33.5 | -0.0566 | -8.038 | 20.373 | 0 | n/a |
| A | main | 30 | 325 | 32.3 | -0.1969 | -25.268 | 26.769 | 0 | n/a |
| A | main | F95 | 325 | 28.3 | -0.8517 | -105.677 | 105.677 | 0 | n/a |
| A | zac | 15 | 236 | 34.3 | -0.0539 | -6.712 | 20.398 | 66 | -1.673 |
| A | zac | 30 | 236 | 32.2 | -0.195 | -18.496 | 24.558 | 66 | -1.814 |
| A | zac | F95 | 236 | 25.0 | -0.8535 | -73.486 | 73.486 | 66 | -2.475 |
| B | main | 15 | 148 | 41.2 | 0.1517 | 12.379 | 5.576 | 0 | n/a |
| B | main | 30 | 148 | 38.5 | 0.0071 | 3.0 | 7.464 | 0 | n/a |
| B | main | F95 | 148 | 34.5 | -0.6678 | -40.769 | 41.502 | 0 | n/a |
| B | zac | 15 | 109 | 40.4 | 0.2671 | 15.838 | 3.302 | 19 | -1.571 |
| B | zac | 30 | 109 | 38.5 | 0.1191 | 8.774 | 4.387 | 19 | -1.738 |
| B | zac | F95 | 109 | 32.1 | -0.5718 | -24.19 | 24.517 | 19 | -2.513 |
| C | main | 15 | 148 | 41.2 | 0.1517 | 9.904 | 5.576 | 0 | n/a |
| C | main | 30 | 148 | 38.5 | 0.0071 | 1.561 | 7.343 | 0 | n/a |
| C | main | F95 | 148 | 34.5 | -0.6678 | -37.371 | 38.417 | 0 | n/a |
| C | zac | 15 | 109 | 40.4 | 0.2671 | 15.113 | 3.303 | 19 | -1.571 |
| C | zac | 30 | 109 | 38.5 | 0.1191 | 8.771 | 4.355 | 19 | -1.738 |
| C | zac | F95 | 109 | 32.1 | -0.5718 | -20.826 | 21.563 | 19 | -2.513 |

- A main: exits {'stop': 208, 'target': 74, 'time_stop': 43}; gapped stops 0; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- A zac: exits {'stop': 169, 'target': 42, 'time_stop': 25}; gapped stops 66; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- B main: exits {'stop': 84, 'target': 41, 'time_stop': 23}; gapped stops 0; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- B zac: exits {'stop': 71, 'target': 26, 'time_stop': 12}; gapped stops 19; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C main: exits {'stop': 84, 'target': 41, 'time_stop': 23}; gapped stops 0; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0
- C zac: exits {'stop': 71, 'target': 26, 'time_stop': 12}; gapped stops 19; drawdown halt dates none; losing-day pauses 0; kill or week-limit days 0; closed by end of replay 0

Split by regime at entry:

| variant | ledger | regime at entry | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | CHOP | 15 | 24 (too few to say) | 25.0 | -0.205 | -2.964 |
| A | main | CHOP | 30 | 24 (too few to say) | 25.0 | -0.3651 | -4.244 |
| A | main | CHOP | F95 | 24 (too few to say) | 25.0 | -1.1122 | -10.221 |
| A | main | SQUEEZE | 15 | 27 (too few to say) | 55.6 | 0.5196 | 5.896 |
| A | main | SQUEEZE | 30 | 27 (too few to say) | 48.1 | 0.3624 | 4.407 |
| A | main | SQUEEZE | F95 | 27 (too few to say) | 40.7 | -0.3713 | -2.54 |
| A | main | TREND_DOWN | 15 | 61 | 31.1 | -0.1746 | -3.248 |
| A | main | TREND_DOWN | 30 | 61 | 31.1 | -0.3019 | -6.349 |
| A | main | TREND_DOWN | F95 | 61 | 24.6 | -0.8958 | -20.822 |
| A | main | TREND_UP | 15 | 127 | 39.4 | 0.1057 | 6.222 |
| A | main | TREND_UP | 30 | 127 | 37.8 | -0.0342 | -0.476 |
| A | main | TREND_UP | F95 | 127 | 33.9 | -0.6871 | -31.73 |
| A | main | UNCLEAR | 15 | 86 | 22.1 | -0.3519 | -13.944 |
| A | main | UNCLEAR | 30 | 86 | 22.1 | -0.4912 | -18.606 |
| A | main | UNCLEAR | F95 | 86 | 19.8 | -1.1415 | -40.365 |
| A | zac | CHOP | 15 | 19 (too few to say) | 31.6 | 0.2764 | 0.229 |
| A | zac | CHOP | 30 | 19 (too few to say) | 21.1 | 0.1145 | -0.726 |
| A | zac | CHOP | F95 | 19 (too few to say) | 15.8 | -0.641 | -5.186 |
| A | zac | SQUEEZE | 15 | 16 (too few to say) | 62.5 | 0.6275 | 4.312 |
| A | zac | SQUEEZE | 30 | 16 (too few to say) | 56.2 | 0.4728 | 3.535 |
| A | zac | SQUEEZE | F95 | 16 (too few to say) | 43.8 | -0.2493 | -0.093 |
| A | zac | TREND_DOWN | 15 | 46 | 34.8 | -0.2119 | -3.152 |
| A | zac | TREND_DOWN | 30 | 46 | 34.8 | -0.3379 | -5.306 |
| A | zac | TREND_DOWN | F95 | 46 | 23.9 | -0.9262 | -15.359 |
| A | zac | TREND_UP | 15 | 95 | 40.0 | 0.2606 | 10.29 |
| A | zac | TREND_UP | 30 | 95 | 37.9 | 0.1161 | 5.491 |
| A | zac | TREND_UP | F95 | 95 | 31.6 | -0.5581 | -16.904 |
| A | zac | UNCLEAR | 15 | 60 | 18.3 | -0.717 | -18.391 |
| A | zac | UNCLEAR | 30 | 60 | 18.3 | -0.854 | -21.489 |
| A | zac | UNCLEAR | F95 | 60 | 13.3 | -1.4937 | -35.943 |
| B | main | CHOP | 15 | 1 (too few to say) | 0.0 | -1.0682 | -0.603 |
| B | main | CHOP | 30 | 1 (too few to say) | 0.0 | -1.206 | -0.681 |
| B | main | CHOP | F95 | 1 (too few to say) | 0.0 | -1.8491 | -1.044 |
| B | main | SQUEEZE | 15 | 14 (too few to say) | 64.3 | 0.6901 | 5.082 |
| B | main | SQUEEZE | 30 | 14 (too few to say) | 50.0 | 0.5204 | 4.135 |
| B | main | SQUEEZE | F95 | 14 (too few to say) | 42.9 | -0.2717 | -0.287 |
| B | main | TREND_UP | 15 | 133 | 39.1 | 0.1042 | 7.9 |
| B | main | TREND_UP | 30 | 133 | 37.6 | -0.0378 | -0.454 |
| B | main | TREND_UP | F95 | 133 | 33.8 | -0.7006 | -39.438 |
| B | zac | CHOP | 15 | 1 (too few to say) | 0.0 | -1.9077 | -1.047 |
| B | zac | CHOP | 30 | 1 (too few to say) | 0.0 | -2.0444 | -1.123 |
| B | zac | CHOP | F95 | 1 (too few to say) | 0.0 | -2.6826 | -1.473 |
| B | zac | SQUEEZE | 15 | 9 (too few to say) | 55.6 | 0.5597 | 3.093 |
| B | zac | SQUEEZE | 30 | 9 (too few to say) | 55.6 | 0.3887 | 2.464 |
| B | zac | SQUEEZE | F95 | 9 (too few to say) | 44.4 | -0.4094 | -0.467 |
| B | zac | TREND_UP | 15 | 99 | 39.4 | 0.2625 | 13.793 |
| B | zac | TREND_UP | 30 | 99 | 37.4 | 0.1164 | 7.432 |
| B | zac | TREND_UP | F95 | 99 | 31.3 | -0.5652 | -22.25 |
| C | main | CHOP | 15 | 1 (too few to say) | 0.0 | -1.0682 | -0.237 |
| C | main | CHOP | 30 | 1 (too few to say) | 0.0 | -1.206 | -0.267 |
| C | main | CHOP | F95 | 1 (too few to say) | 0.0 | -1.8491 | -0.41 |
| C | main | SQUEEZE | 15 | 14 (too few to say) | 64.3 | 0.6901 | 3.715 |
| C | main | SQUEEZE | 30 | 14 (too few to say) | 50.0 | 0.5204 | 3.017 |
| C | main | SQUEEZE | F95 | 14 (too few to say) | 42.9 | -0.2717 | -0.24 |
| C | main | TREND_UP | 15 | 133 | 39.1 | 0.1042 | 6.426 |
| C | main | TREND_UP | 30 | 133 | 37.6 | -0.0378 | -1.188 |
| C | main | TREND_UP | F95 | 133 | 33.8 | -0.7006 | -36.722 |
| C | zac | CHOP | 15 | 1 (too few to say) | 0.0 | -1.9077 | -0.419 |
| C | zac | CHOP | 30 | 1 (too few to say) | 0.0 | -2.0444 | -0.449 |
| C | zac | CHOP | F95 | 1 (too few to say) | 0.0 | -2.6826 | -0.589 |
| C | zac | SQUEEZE | 15 | 9 (too few to say) | 55.6 | 0.5597 | 2.293 |
| C | zac | SQUEEZE | 30 | 9 (too few to say) | 55.6 | 0.3887 | 1.824 |
| C | zac | SQUEEZE | F95 | 9 (too few to say) | 44.4 | -0.4094 | -0.362 |
| C | zac | TREND_UP | 15 | 99 | 39.4 | 0.2625 | 13.239 |
| C | zac | TREND_UP | 30 | 99 | 37.4 | 0.1164 | 7.395 |
| C | zac | TREND_UP | F95 | 99 | 31.3 | -0.5652 | -19.875 |

Split by setup:

| variant | ledger | setup | cost | trades | win % | avg R | net % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | main | breakout | 15 | 119 | 37.0 | 0.0113 | 0.87 |
| A | main | breakout | 30 | 119 | 34.5 | -0.1292 | -5.308 |
| A | main | breakout | F95 | 119 | 30.3 | -0.7851 | -34.139 |
| A | main | mean_reversion | 15 | 5 (too few to say) | 20.0 | -0.3462 | -0.894 |
| A | main | mean_reversion | 30 | 5 (too few to say) | 20.0 | -0.4389 | -1.115 |
| A | main | mean_reversion | F95 | 5 (too few to say) | 20.0 | -0.8714 | -2.147 |
| A | main | trend_pullback | 15 | 201 | 31.8 | -0.0895 | -8.013 |
| A | main | trend_pullback | 30 | 201 | 31.3 | -0.2309 | -18.844 |
| A | main | trend_pullback | F95 | 201 | 27.4 | -0.8906 | -69.391 |
| A | zac | breakout | 15 | 84 | 32.1 | -0.0397 | -1.348 |
| A | zac | breakout | 30 | 84 | 31.0 | -0.1839 | -5.376 |
| A | zac | breakout | F95 | 84 | 23.8 | -0.8565 | -24.171 |
| A | zac | mean_reversion | 15 | 3 (too few to say) | 0.0 | -2.111 | -2.987 |
| A | zac | mean_reversion | 30 | 3 (too few to say) | 0.0 | -2.2077 | -3.121 |
| A | zac | mean_reversion | F95 | 3 (too few to say) | 0.0 | -2.6591 | -3.744 |
| A | zac | trend_pullback | 15 | 149 | 36.2 | -0.0204 | -2.377 |
| A | zac | trend_pullback | 30 | 149 | 33.6 | -0.1607 | -9.999 |
| A | zac | trend_pullback | F95 | 149 | 26.2 | -0.8154 | -45.57 |
| B | main | breakout | 15 | 58 | 41.4 | 0.1059 | 3.844 |
| B | main | breakout | 30 | 58 | 36.2 | -0.0426 | 0.184 |
| B | main | breakout | F95 | 58 | 31.0 | -0.7355 | -16.895 |
| B | main | mean_reversion | 15 | 1 (too few to say) | 0.0 | -1.0682 | -0.603 |
| B | main | mean_reversion | 30 | 1 (too few to say) | 0.0 | -1.206 | -0.681 |
| B | main | mean_reversion | F95 | 1 (too few to say) | 0.0 | -1.8491 | -1.044 |
| B | main | trend_pullback | 15 | 89 | 41.6 | 0.1953 | 9.139 |
| B | main | trend_pullback | 30 | 89 | 40.4 | 0.0531 | 3.497 |
| B | main | trend_pullback | F95 | 89 | 37.1 | -0.6103 | -22.83 |
| B | zac | breakout | 15 | 35 | 42.9 | 0.5052 | 8.713 |
| B | zac | breakout | 30 | 35 | 42.9 | 0.3449 | 6.443 |
| B | zac | breakout | F95 | 35 | 37.1 | -0.4033 | -4.149 |
| B | zac | mean_reversion | 15 | 1 (too few to say) | 0.0 | -1.9077 | -1.047 |
| B | zac | mean_reversion | 30 | 1 (too few to say) | 0.0 | -2.0444 | -1.123 |
| B | zac | mean_reversion | F95 | 1 (too few to say) | 0.0 | -2.6826 | -1.473 |
| B | zac | trend_pullback | 15 | 73 | 39.7 | 0.1827 | 8.173 |
| B | zac | trend_pullback | 30 | 73 | 37.0 | 0.0404 | 3.454 |
| B | zac | trend_pullback | F95 | 73 | 30.1 | -0.6236 | -18.568 |
| C | main | breakout | 15 | 58 | 41.4 | 0.1059 | 2.25 |
| C | main | breakout | 30 | 58 | 36.2 | -0.0426 | -0.86 |
| C | main | breakout | F95 | 58 | 31.0 | -0.7355 | -15.371 |
| C | main | mean_reversion | 15 | 1 (too few to say) | 0.0 | -1.0682 | -0.237 |
| C | main | mean_reversion | 30 | 1 (too few to say) | 0.0 | -1.206 | -0.267 |
| C | main | mean_reversion | F95 | 1 (too few to say) | 0.0 | -1.8491 | -0.41 |
| C | main | trend_pullback | 15 | 89 | 41.6 | 0.1953 | 7.891 |
| C | main | trend_pullback | 30 | 89 | 40.4 | 0.0531 | 2.688 |
| C | main | trend_pullback | F95 | 89 | 37.1 | -0.6103 | -21.591 |
| C | zac | breakout | 15 | 35 | 42.9 | 0.5052 | 7.46 |
| C | zac | breakout | 30 | 35 | 42.9 | 0.3449 | 5.546 |
| C | zac | breakout | F95 | 35 | 37.1 | -0.4033 | -3.381 |
| C | zac | mean_reversion | 15 | 1 (too few to say) | 0.0 | -1.9077 | -0.419 |
| C | zac | mean_reversion | 30 | 1 (too few to say) | 0.0 | -2.0444 | -0.449 |
| C | zac | mean_reversion | F95 | 1 (too few to say) | 0.0 | -2.6826 | -0.589 |
| C | zac | trend_pullback | 15 | 73 | 39.7 | 0.1827 | 8.073 |
| C | zac | trend_pullback | 30 | 73 | 37.0 | 0.0404 | 3.673 |
| C | zac | trend_pullback | F95 | 73 | 30.1 | -0.6236 | -16.856 |

Verdict line: CRYPTO, variant C, Zac-can-act ledger, 95 bps fee plus 5 bps each side: edge NOT shown. Net average R -0.5718 over 109 trades is at or below zero.

