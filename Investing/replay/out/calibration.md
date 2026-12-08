# Calibration: replay variant A against the frozen watchers, 2026-12-01 to 2026-12-07 (never scored)

config hash 8d44a12eeaa08b49

## stocks

live entries 15, replay entries 15, matched on entry 11, of those same exit 11

| ledger | symbol | live entry | live price | replay price | live exit | replay exit | note |
|---|---|---|---|---|---|---|---|
| main | UNH | 2026-12-01T15 | 351.9150 | 351.9150 | target 2026-12-04T14 368.87 | target 2026-12-04T14 368.87 | match |
| main | XLV | 2026-12-01T15 | 183.6100 | 183.6100 | stop 2026-12-01T19 181.52 | stop 2026-12-01T19 181.52 | match |
| zac | UNH | 2026-12-01T15 | 351.9150 | 351.9150 | target 2026-12-04T14 368.87 | target 2026-12-04T14 368.87 | match |
| main | IWM | 2026-12-01T16 | 275.1600 | 275.1600 | stop 2026-12-07T19 271.45 | stop 2026-12-07T19 271.45 | match |
| main | AMZN | 2026-12-02T15 | 263.8400 | 263.8400 | stop 2026-12-03T14 257.37 | stop 2026-12-03T14 257.37 | match |
| zac | IWM | 2026-12-02T15 | 277.1100 | 277.1100 | stop 2026-12-07T15 273.40 | stop 2026-12-07T15 273.40 | match |
| zac | XLF | 2026-12-02T15 | 57.5400 | 57.5400 | stop 2026-12-03T14 56.12 | stop 2026-12-03T14 56.12 | match |
| zac | XLV | 2026-12-02T15 | 184.2300 | 184.2300 | stop 2026-12-03T14 182.14 | stop 2026-12-03T14 182.14 | match |
| main | GOOGL | 2026-12-02T18 | 293.5800 | 293.5800 | stop 2026-12-04T15 287.29 | stop 2026-12-04T15 287.29 | match |
| main | XOM | 2026-12-03T15 | 162.1700 | none | open | none | LIVE ONLY |
| zac | XOM | 2026-12-03T15 | 162.1700 | none | open | none | LIVE ONLY |
| main | DIA | 2026-12-04T15 | 511.9600 | none | stop 2026-12-04T18 508.81 | none | LIVE ONLY |
| main | META | 2026-12-04T15 | 637.3800 | 637.3800 | open | open | match |
| zac | DIA | 2026-12-04T15 | 511.9600 | none | stop 2026-12-04T18 508.81 | none | LIVE ONLY |
| zac | META | 2026-12-07T15 | 648.1300 | 648.1300 | open | open | match |
| main | XLE | 2026-12-03T15 | none | 63.1900 | none | stop | REPLAY ONLY |
| main | DIA | 2026-12-04T16 | none | 511.6600 | none | stop | REPLAY ONLY |
| zac | DIA | 2026-12-07T15 | none | 507.9500 | none | stop | REPLAY ONLY |
| zac | XLE | 2026-12-04T15 | none | 62.5600 | none | open | REPLAY ONLY |

## crypto

live entries 5, replay entries 5, matched on entry 5, of those same exit 3

| ledger | symbol | live entry | live price | replay price | live exit | replay exit | note |
|---|---|---|---|---|---|---|---|
| main | BTC-USD | 2026-12-01T16 | 60986.6700 | 60969.7500 | BAR_BACKSTOP 2026-12-03T14 60000.76 | stop 2026-12-01T22 59993.64 | match |
| main | ETH-USD | 2026-12-01T16 | 1698.0900 | 1697.5400 | BAR_BACKSTOP 2026-12-03T14 1664.74 | stop 2026-12-01T22 1664.57 | match |
| main | SOL-USD | 2026-12-01T16 | 73.3900 | 73.3700 | BAR_BACKSTOP 2026-12-03T14 72.09 | stop 2026-12-01T22 72.07 | match |
| zac | BTC-USD | 2026-12-01T17 | 60633.9900 | 60660.5000 | STOP_WINDOW 2026-12-03T17 54018.32 | stop 2026-12-01T23 59806.25 | exit differs |
| zac | SOL-USD | 2026-12-01T17 | 73.1800 | 73.2200 | STOP_WINDOW 2026-12-03T17 68.42 | stop 2026-12-01T23 72.42 | exit differs |

