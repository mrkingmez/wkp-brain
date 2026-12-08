# Overnight gap-down frequencies, 20 watch-list names

Run 2026-12-08. Script: gap_study.py. Definitions: 2026-12-08-gap-study-PREREG.md. IEX daily, split adjusted, NOT dividend adjusted.
Each cell: share (hits / cases, distinct gap events, distinct gap dates). Under 30 distinct gap events = too few.

## 2022-2025: Single overnight opens

| group | regime | n | >0.5% | >1% | >1.5% | >2% | >3% |
|---|---|---|---|---|---|---|---|
| all 20 | all days | 20060 | 22.90% (4594/20060, 4594 gaps on 804 dates) | 11.74% (2355/20060, 2355 gaps on 610 dates) | 6.43% (1290/20060, 1290 gaps on 428 dates) | 3.68% (738/20060, 738 gaps on 298 dates) | 1.48% (297/20060, 297 gaps on 152 dates) |
| all 20 | SPY above 200d | 14440 | 19.10% (2758/14440, 2758 gaps on 580 dates) | 8.80% (1270/14440, 1270 gaps on 419 dates) | 4.51% (651/14440, 651 gaps on 276 dates) | 2.37% (342/14440, 342 gaps on 181 dates) | 0.91% (132/14440, 132 gaps on 87 dates) |
| all 20 | SPY at/below 200d | 5620 | 32.67% (1836/5620, 1836 gaps on 224 dates) | 19.31% (1085/5620, 1085 gaps on 191 dates) | 11.37% (639/5620, 639 gaps on 152 dates) | 7.05% (396/5620, 396 gaps on 117 dates) | 2.94% (165/5620, 165 gaps on 65 dates) |
| ETFs (8) | all days | 8024 | 18.61% (1493/8024, 1493 gaps on 461 dates) | 7.47% (599/8024, 599 gaps on 230 dates) | 2.94% (236/8024, 236 gaps on 112 dates) | 1.50% (120/8024, 120 gaps on 56 dates) | 0.51% (41/8024, 41 gaps on 20 dates) |
| ETFs (8) | SPY above 200d | 5776 | 14.25% (823/5776, 823 gaps on 301 dates) | 4.61% (266/5776, 266 gaps on 133 dates) | 1.37% (79/5776, 79 gaps on 48 dates) | too few (26 gaps) | too few (8 gaps) |
| ETFs (8) | SPY at/below 200d | 2248 | 29.80% (670/2248, 670 gaps on 160 dates) | 14.81% (333/2248, 333 gaps on 97 dates) | 6.98% (157/2248, 157 gaps on 64 dates) | 4.18% (94/2248, 94 gaps on 41 dates) | 1.47% (33/2248, 33 gaps on 16 dates) |
| singles (12) | all days | 12036 | 25.76% (3101/12036, 3101 gaps on 795 dates) | 14.59% (1756/12036, 1756 gaps on 603 dates) | 8.76% (1054/12036, 1054 gaps on 426 dates) | 5.13% (618/12036, 618 gaps on 294 dates) | 2.13% (256/12036, 256 gaps on 150 dates) |
| singles (12) | SPY above 200d | 8664 | 22.33% (1935/8664, 1935 gaps on 573 dates) | 11.59% (1004/8664, 1004 gaps on 413 dates) | 6.60% (572/8664, 572 gaps on 275 dates) | 3.65% (316/8664, 316 gaps on 180 dates) | 1.43% (124/8664, 124 gaps on 86 dates) |
| singles (12) | SPY at/below 200d | 3372 | 34.58% (1166/3372, 1166 gaps on 222 dates) | 22.30% (752/3372, 752 gaps on 190 dates) | 14.29% (482/3372, 482 gaps on 151 dates) | 8.96% (302/3372, 302 gaps on 114 dates) | 3.91% (132/3372, 132 gaps on 64 dates) |

## 2022-2025: 5-session holds with at least one such open

| group | regime | n | >0.5% | >1% | >1.5% | >2% | >3% |
|---|---|---|---|---|---|---|---|
| all 20 | all days | 19960 | 67.63% (13499/19960, 4594 gaps on 804 dates) | 41.07% (8198/19960, 2355 gaps on 610 dates) | 24.74% (4938/19960, 1290 gaps on 428 dates) | 15.05% (3003/19960, 738 gaps on 298 dates) | 6.51% (1299/19960, 297 gaps on 152 dates) |
| all 20 | SPY above 200d | 14340 | 61.02% (8750/14340, 2999 gaps on 613 dates) | 33.56% (4813/14340, 1422 gaps on 449 dates) | 18.94% (2716/14340, 741 gaps on 294 dates) | 10.77% (1544/14340, 401 gaps on 196 dates) | 4.48% (643/14340, 156 gaps on 95 dates) |
| all 20 | SPY at/below 200d | 5620 | 84.50% (4749/5620, 2043 gaps on 258 dates) | 60.23% (3385/5620, 1189 gaps on 218 dates) | 39.54% (2222/5620, 693 gaps on 172 dates) | 25.96% (1459/5620, 420 gaps on 132 dates) | 11.67% (656/5620, 177 gaps on 75 dates) |
| ETFs (8) | all days | 7984 | 59.86% (4779/7984, 1493 gaps on 461 dates) | 28.86% (2304/7984, 599 gaps on 230 dates) | 11.95% (954/7984, 236 gaps on 112 dates) | 5.92% (473/7984, 120 gaps on 56 dates) | 2.07% (165/7984, 41 gaps on 20 dates) |
| ETFs (8) | SPY above 200d | 5736 | 50.75% (2911/5736, 899 gaps on 322 dates) | 20.64% (1184/5736, 310 gaps on 143 dates) | 7.06% (405/5736, 106 gaps on 56 dates) | 2.58% (148/5736, 41 gaps on 21 dates) | too few (14 gaps) |
| ETFs (8) | SPY at/below 200d | 2248 | 83.10% (1868/2248, 741 gaps on 182 dates) | 49.82% (1120/2248, 355 gaps on 110 dates) | 24.42% (549/2248, 161 gaps on 69 dates) | 14.46% (325/2248, 95 gaps on 43 dates) | 5.20% (117/2248, 33 gaps on 16 dates) |
| singles (12) | all days | 11976 | 72.81% (8720/11976, 3101 gaps on 795 dates) | 49.22% (5894/11976, 1756 gaps on 603 dates) | 33.27% (3984/11976, 1054 gaps on 426 dates) | 21.13% (2530/11976, 618 gaps on 294 dates) | 9.47% (1134/11976, 256 gaps on 150 dates) |
| singles (12) | SPY above 200d | 8604 | 67.86% (5839/8604, 2100 gaps on 606 dates) | 42.18% (3629/8604, 1112 gaps on 443 dates) | 26.86% (2311/8604, 635 gaps on 293 dates) | 16.23% (1396/8604, 360 gaps on 195 dates) | 6.92% (595/8604, 142 gaps on 94 dates) |
| singles (12) | SPY at/below 200d | 3372 | 85.44% (2881/3372, 1302 gaps on 256 dates) | 67.17% (2265/3372, 834 gaps on 217 dates) | 49.61% (1673/3372, 532 gaps on 171 dates) | 33.63% (1134/3372, 325 gaps on 129 dates) | 15.98% (539/3372, 144 gaps on 74 dates) |

Non-overlapping check (every 5th entry day, all regimes):

- all 20 (n=4000): >0.5% 68.42%, >1% 41.48%, >1.5% 25.00%, >2% 15.12%, >3% 6.62%
- ETFs (8) (n=1600): >0.5% 60.56%, >1% 29.38%, >1.5% 12.12%, >2% 5.81%, >3% 2.25%
- singles (12) (n=2400): >0.5% 73.67%, >1% 49.54%, >1.5% 33.58%, >2% 21.33%, >3% 9.54%

## 2022-2025 design months only: Single overnight opens

| group | regime | n | >0.5% | >1% | >1.5% | >2% | >3% |
|---|---|---|---|---|---|---|---|
| all 20 | all days | 13400 | 22.64% (3034/13400, 3034 gaps on 530 dates) | 11.66% (1562/13400, 1562 gaps on 402 dates) | 6.31% (846/13400, 846 gaps on 284 dates) | 3.82% (512/13400, 512 gaps on 206 dates) | 1.61% (216/13400, 216 gaps on 109 dates) |
| all 20 | SPY above 200d | 9440 | 18.43% (1740/9440, 1740 gaps on 374 dates) | 8.19% (773/9440, 773 gaps on 266 dates) | 4.06% (383/9440, 383 gaps on 179 dates) | 2.22% (210/9440, 210 gaps on 123 dates) | 0.86% (81/9440, 81 gaps on 58 dates) |
| all 20 | SPY at/below 200d | 3960 | 32.68% (1294/3960, 1294 gaps on 156 dates) | 19.92% (789/3960, 789 gaps on 136 dates) | 11.69% (463/3960, 463 gaps on 105 dates) | 7.63% (302/3960, 302 gaps on 83 dates) | 3.41% (135/3960, 135 gaps on 51 dates) |
| ETFs (8) | all days | 5360 | 18.34% (983/5360, 983 gaps on 309 dates) | 7.56% (405/5360, 405 gaps on 152 dates) | 3.02% (162/5360, 162 gaps on 71 dates) | 1.68% (90/5360, 90 gaps on 40 dates) | 0.58% (31/5360, 31 gaps on 15 dates) |
| ETFs (8) | SPY above 200d | 3776 | 13.53% (511/3776, 511 gaps on 196 dates) | 4.10% (155/3776, 155 gaps on 85 dates) | 0.98% (37/3776, 37 gaps on 27 dates) | too few (11 gaps) | too few (2 gaps) |
| ETFs (8) | SPY at/below 200d | 1584 | 29.80% (472/1584, 472 gaps on 113 dates) | 15.78% (250/1584, 250 gaps on 67 dates) | 7.89% (125/1584, 125 gaps on 44 dates) | 4.99% (79/1584, 79 gaps on 31 dates) | too few (29 gaps) |
| singles (12) | all days | 8040 | 25.51% (2051/8040, 2051 gaps on 526 dates) | 14.39% (1157/8040, 1157 gaps on 397 dates) | 8.51% (684/8040, 684 gaps on 282 dates) | 5.25% (422/8040, 422 gaps on 204 dates) | 2.30% (185/8040, 185 gaps on 108 dates) |
| singles (12) | SPY above 200d | 5664 | 21.70% (1229/5664, 1229 gaps on 371 dates) | 10.91% (618/5664, 618 gaps on 262 dates) | 6.11% (346/5664, 346 gaps on 178 dates) | 3.51% (199/5664, 199 gaps on 122 dates) | 1.39% (79/5664, 79 gaps on 58 dates) |
| singles (12) | SPY at/below 200d | 2376 | 34.60% (822/2376, 822 gaps on 155 dates) | 22.69% (539/2376, 539 gaps on 135 dates) | 14.23% (338/2376, 338 gaps on 104 dates) | 9.39% (223/2376, 223 gaps on 82 dates) | 4.46% (106/2376, 106 gaps on 50 dates) |

## 2022-2025 design months only: 5-session holds with at least one such open

| group | regime | n | >0.5% | >1% | >1.5% | >2% | >3% |
|---|---|---|---|---|---|---|---|
| all 20 | all days | 13300 | 67.53% (8981/13300, 3368 gaps on 587 dates) | 41.32% (5495/13300, 1764 gaps on 449 dates) | 25.09% (3337/13300, 966 gaps on 320 dates) | 15.95% (2121/13300, 578 gaps on 228 dates) | 7.53% (1002/13300, 249 gaps on 122 dates) |
| all 20 | SPY above 200d | 9340 | 60.65% (5665/9340, 2123 gaps on 439 dates) | 33.18% (3099/9340, 1018 gaps on 323 dates) | 18.91% (1766/9340, 531 gaps on 219 dates) | 11.18% (1044/9340, 299 gaps on 152 dates) | 5.19% (485/9340, 126 gaps on 78 dates) |
| all 20 | SPY at/below 200d | 3960 | 83.74% (3316/3960, 1535 gaps on 195 dates) | 60.51% (2396/3960, 910 gaps on 166 dates) | 39.67% (1571/3960, 524 gaps on 128 dates) | 27.20% (1077/3960, 323 gaps on 95 dates) | 13.06% (517/3960, 141 gaps on 55 dates) |
| ETFs (8) | all days | 5320 | 59.72% (3177/5320, 1097 gaps on 341 dates) | 29.57% (1573/5320, 463 gaps on 172 dates) | 12.48% (664/5320, 185 gaps on 80 dates) | 7.09% (377/5320, 103 gaps on 45 dates) | 2.48% (132/5320, 36 gaps on 17 dates) |
| ETFs (8) | SPY above 200d | 3736 | 50.37% (1882/3736, 633 gaps on 232 dates) | 20.77% (776/3736, 225 gaps on 104 dates) | 6.50% (243/3736, 72 gaps on 37 dates) | 2.78% (104/3736, 31 gaps on 17 dates) | too few (10 gaps) |
| ETFs (8) | SPY at/below 200d | 1584 | 81.76% (1295/1584, 555 gaps on 136 dates) | 50.32% (797/1584, 279 gaps on 82 dates) | 26.58% (421/1584, 132 gaps on 52 dates) | 17.23% (273/1584, 80 gaps on 33 dates) | too few (29 gaps) |
| singles (12) | all days | 7980 | 72.73% (5804/7980, 2271 gaps on 582 dates) | 49.15% (3922/7980, 1301 gaps on 442 dates) | 33.50% (2673/7980, 781 gaps on 318 dates) | 21.85% (1744/7980, 475 gaps on 226 dates) | 10.90% (870/7980, 213 gaps on 121 dates) |
| singles (12) | SPY above 200d | 5604 | 67.51% (3783/5604, 1490 gaps on 435 dates) | 41.45% (2323/5604, 793 gaps on 317 dates) | 27.18% (1523/5604, 459 gaps on 218 dates) | 16.77% (940/5604, 268 gaps on 151 dates) | 8.14% (456/5604, 116 gaps on 78 dates) |
| singles (12) | SPY at/below 200d | 2376 | 85.06% (2021/2376, 980 gaps on 194 dates) | 67.30% (1599/2376, 631 gaps on 165 dates) | 48.40% (1150/2376, 392 gaps on 127 dates) | 33.84% (804/2376, 243 gaps on 94 dates) | 17.42% (414/2376, 112 gaps on 54 dates) |

Non-overlapping check (every 5th entry day, all regimes):

- all 20 (n=2660): >0.5% 69.70%, >1% 42.52%, >1.5% 25.75%, >2% 16.47%, >3% 7.97%
- ETFs (8) (n=1064): >0.5% 61.94%, >1% 30.92%, >1.5% 12.88%, >2% 7.24%, >3% 2.91%
- singles (12) (n=1596): >0.5% 74.87%, >1% 50.25%, >1.5% 34.34%, >2% 22.62%, >3% 11.34%

## 2026 Jan-Nov (check): Single overnight opens

| group | regime | n | >0.5% | >1% | >1.5% | >2% | >3% |
|---|---|---|---|---|---|---|---|
| all 20 | all days | 4580 | 24.34% (1115/4580, 1115 gaps on 210 dates) | 12.53% (574/4580, 574 gaps on 157 dates) | 6.88% (315/4580, 315 gaps on 115 dates) | 4.26% (195/4580, 195 gaps on 94 dates) | 1.75% (80/4580, 80 gaps on 52 dates) |
| all 20 | SPY above 200d | 4180 | 24.02% (1004/4180, 1004 gaps on 194 dates) | 12.08% (505/4180, 505 gaps on 144 dates) | 6.63% (277/4180, 277 gaps on 104 dates) | 3.92% (164/4180, 164 gaps on 84 dates) | 1.58% (66/4180, 66 gaps on 46 dates) |
| all 20 | SPY at/below 200d | 400 | 27.75% (111/400, 111 gaps on 16 dates) | 17.25% (69/400, 69 gaps on 13 dates) | 9.50% (38/400, 38 gaps on 11 dates) | 7.75% (31/400, 31 gaps on 10 dates) | too few (14 gaps) |
| ETFs (8) | all days | 1832 | 20.14% (369/1832, 369 gaps on 155 dates) | 8.62% (158/1832, 158 gaps on 82 dates) | 3.66% (67/1832, 67 gaps on 47 dates) | 1.75% (32/1832, 32 gaps on 26 dates) | too few (9 gaps) |
| ETFs (8) | SPY above 200d | 1672 | 19.62% (328/1672, 328 gaps on 142 dates) | 8.19% (137/1672, 137 gaps on 74 dates) | 3.35% (56/1672, 56 gaps on 41 dates) | too few (24 gaps) | too few (6 gaps) |
| ETFs (8) | SPY at/below 200d | 160 | 25.62% (41/160, 41 gaps on 13 dates) | too few (21 gaps) | too few (11 gaps) | too few (8 gaps) | too few (3 gaps) |
| singles (12) | all days | 2748 | 27.15% (746/2748, 746 gaps on 203 dates) | 15.14% (416/2748, 416 gaps on 156 dates) | 9.02% (248/2748, 248 gaps on 113 dates) | 5.93% (163/2748, 163 gaps on 94 dates) | 2.58% (71/2748, 71 gaps on 52 dates) |
| singles (12) | SPY above 200d | 2508 | 26.95% (676/2508, 676 gaps on 188 dates) | 14.67% (368/2508, 368 gaps on 143 dates) | 8.81% (221/2508, 221 gaps on 102 dates) | 5.58% (140/2508, 140 gaps on 84 dates) | 2.39% (60/2508, 60 gaps on 46 dates) |
| singles (12) | SPY at/below 200d | 240 | 29.17% (70/240, 70 gaps on 15 dates) | 20.00% (48/240, 48 gaps on 13 dates) | too few (27 gaps) | too few (23 gaps) | too few (11 gaps) |

## 2026 Jan-Nov (check): 5-session holds with at least one such open

| group | regime | n | >0.5% | >1% | >1.5% | >2% | >3% |
|---|---|---|---|---|---|---|---|
| all 20 | all days | 4480 | 72.46% (3246/4480, 1115 gaps on 210 dates) | 44.51% (1994/4480, 574 gaps on 157 dates) | 27.30% (1223/4480, 315 gaps on 115 dates) | 17.23% (772/4480, 195 gaps on 94 dates) | 7.46% (334/4480, 80 gaps on 52 dates) |
| all 20 | SPY above 200d | 4180 | 72.13% (3015/4180, 1074 gaps on 203 dates) | 43.56% (1821/4180, 549 gaps on 151 dates) | 26.91% (1125/4180, 300 gaps on 110 dates) | 16.60% (694/4180, 184 gaps on 90 dates) | 7.25% (303/4180, 77 gaps on 50 dates) |
| all 20 | SPY at/below 200d | 300 | 77.00% (231/300, 118 gaps on 19 dates) | 57.67% (173/300, 74 gaps on 16 dates) | 32.67% (98/300, 39 gaps on 12 dates) | 26.00% (78/300, 31 gaps on 10 dates) | too few (14 gaps) |
| ETFs (8) | all days | 1792 | 64.62% (1158/1792, 369 gaps on 155 dates) | 32.09% (575/1792, 158 gaps on 82 dates) | 16.02% (287/1792, 67 gaps on 47 dates) | 7.76% (139/1792, 32 gaps on 26 dates) | too few (9 gaps) |
| ETFs (8) | SPY above 200d | 1672 | 63.22% (1057/1672, 354 gaps on 149 dates) | 30.86% (516/1672, 150 gaps on 79 dates) | 15.31% (256/1672, 62 gaps on 44 dates) | too few (29 gaps) | too few (8 gaps) |
| ETFs (8) | SPY at/below 200d | 120 | 84.17% (101/120, 46 gaps on 16 dates) | too few (22 gaps) | too few (11 gaps) | too few (8 gaps) | too few (3 gaps) |
| singles (12) | all days | 2688 | 77.68% (2088/2688, 746 gaps on 203 dates) | 52.79% (1419/2688, 416 gaps on 156 dates) | 34.82% (936/2688, 248 gaps on 113 dates) | 23.55% (633/2688, 163 gaps on 94 dates) | 10.90% (293/2688, 71 gaps on 52 dates) |
| singles (12) | SPY above 200d | 2508 | 78.07% (1958/2508, 720 gaps on 197 dates) | 52.03% (1305/2508, 399 gaps on 150 dates) | 34.65% (869/2508, 238 gaps on 108 dates) | 22.97% (576/2508, 155 gaps on 90 dates) | 10.81% (271/2508, 69 gaps on 50 dates) |
| singles (12) | SPY at/below 200d | 180 | 72.22% (130/180, 72 gaps on 17 dates) | 63.33% (114/180, 52 gaps on 16 dates) | too few (28 gaps) | too few (23 gaps) | too few (11 gaps) |

Non-overlapping check (every 5th entry day, all regimes):

- all 20 (n=900): >0.5% 71.56%, >1% 43.78%, >1.5% 26.78%, >2% 16.89%, >3% 7.22%
- ETFs (8) (n=360): >0.5% 62.78%, >1% 31.67%, >1.5% 16.39%, >2% too few, >3% too few
- singles (12) (n=540): >0.5% 77.41%, >1% 51.85%, >1.5% 33.70%, >2% 23.15%, >3% 10.74%

## Per symbol, 2022-2025, all regimes (single opens / 5-session holds, percent; too few = under 30 distinct gap events)

| symbol | >0.5% | >1% | >1.5% | >2% | >3% | worst gap | worst date |
|---|---|---|---|---|---|---|---|
| SPY | 16.1 / 56.4 | 6.4 / 24.9 | too few / too few | too few / too few | too few / too few | -4.0% | 2024-08-05 |
| QQQ | 20.6 / 63.9 | 8.8 / 35.9 | 4.3 / 18.4 | too few / too few | too few / too few | -5.4% | 2024-08-05 |
| IWM | 22.8 / 74.2 | 9.9 / 36.4 | too few / too few | too few / too few | too few / too few | -5.4% | 2024-08-05 |
| DIA | 14.1 / 48.8 | 3.8 / 15.2 | too few / too few | too few / too few | too few / too few | -3.0% | 2025-04-07 |
| XLK | 23.9 / 70.9 | 11.2 / 44.7 | 4.8 / 20.5 | too few / too few | too few / too few | -6.5% | 2024-08-05 |
| XLF | 17.6 / 54.0 | 5.9 / 21.7 | too few / too few | too few / too few | too few / too few | -3.9% | 2025-04-03 |
| XLE | 21.8 / 68.1 | 11.1 / 40.2 | 5.9 / 22.2 | 3.6 / 14.1 | too few / too few | -5.0% | 2022-06-22 |
| XLV | 11.9 / 42.5 | too few / too few | too few / too few | too few / too few | too few / too few | -2.7% | 2025-04-07 |
| AAPL | 24.6 / 68.0 | 11.4 / 41.0 | 6.3 / 24.9 | 3.3 / 14.4 | too few / too few | -9.4% | 2024-08-05 |
| MSFT | 23.8 / 72.7 | 10.3 / 36.7 | 5.2 / 22.1 | too few / too few | too few / too few | -7.9% | 2022-10-26 |
| NVDA | 33.4 / 84.7 | 23.5 / 72.7 | 15.7 / 54.8 | 10.2 / 38.3 | 4.0 / 17.0 | -14.2% | 2024-08-05 |
| AMZN | 25.5 / 71.2 | 15.2 / 52.6 | 9.3 / 36.4 | 5.1 / 20.4 | too few / too few | -11.8% | 2022-10-28 |
| GOOGL | 26.7 / 76.8 | 14.2 / 51.0 | 7.4 / 29.8 | 3.9 / 17.0 | too few / too few | -7.8% | 2023-10-25 |
| META | 29.8 / 78.7 | 17.6 / 56.8 | 9.9 / 37.1 | 5.5 / 23.1 | too few / too few | -24.5% | 2022-10-27 |
| TSLA | 35.2 / 89.3 | 25.4 / 77.2 | 17.4 / 61.6 | 11.6 / 46.5 | 5.9 / 25.9 | -10.9% | 2024-08-05 |
| JPM | 20.9 / 63.2 | 8.9 / 32.6 | 3.8 / 15.0 | too few / too few | too few / too few | -5.7% | 2025-04-04 |
| XOM | 22.4 / 70.7 | 11.0 / 40.7 | 6.7 / 25.9 | 3.4 / 14.0 | too few / too few | -7.6% | 2023-01-24 |
| UNH | 17.9 / 59.5 | 8.4 / 33.4 | 4.7 / 20.0 | too few / too few | too few / too few | -17.9% | 2025-04-17 |
| COST | 14.2 / 49.8 | 5.3 / 21.5 | 3.0 / 13.9 | too few / too few | too few / too few | -6.2% | 2022-05-18 |
| AMD | 34.6 / 89.1 | 24.0 / 74.5 | 15.8 / 57.7 | 10.0 / 40.9 | 3.6 / 16.1 | -10.0% | 2025-02-05 |
