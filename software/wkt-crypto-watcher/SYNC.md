# SYNC: what was copied from the stock watcher and what differs

Stock watcher: `D:\WKP\software\wkt-alpaca-watcher\` (frozen for its counted week, NEVER edited from here). Copied 2026-11-30.
A parity test (`tests\test_crypto.py`, class TestParity) fails if a copied file or function differs from the stock original, and prints a NOTICE if the stock file changed since the copy (hash not in this file).

| Crypto file | Stock file | Stock SHA-256 at copy | Treatment |
|---|---|---|---|
| wkt_crypto/indicators.py | wkt/indicators.py | 41a257cff626588e78d47068957445007ce9dfa6f98406a62bc174ef22ee8460 | COPIED byte for byte |
| wkt_crypto/scoring.py | wkt/scoring.py | 1ecc96a448a0fc689dd9443d3fa913f333f4d6f39b0238b80d61c45c358e75a1 | COPIED byte for byte (hard filters, market mood, three setups, scores) |
| wkt_crypto/stats.py | wkt/stats.py | 6d458be9208ab8d43e942464feea9f2857e93bb272ef0d9b7cde221473851784 | COPIED byte for byte (`net_at` prices a round trip at any haircut) |
| wkt_crypto/risk.py | wkt/risk.py | fd739a2782068d55a0d85e37dde2518672c706c4a09cda806dffc76a57a75e23 | FIVE FUNCTIONS COPIED verbatim: `risk_pct_for`, `loss_limit_hit`, `kill_switch_tripped`, `weekly_limit_hit`, `gate_reason`. NEW: `size_crypto`. DROPPED: `size_shares`, `step_up_check`, `pdt_block` |
| wkt_crypto/logio.py | wkt/logio.py | 23727d137667491e5d6fb9d096120d53295a4afca93d5fdad7acbac3d35bbf70 | COPIED then CHANGED: new trade columns, state shape check for ledgers, no other change to the journal logic |
| wkt_crypto/config.py | wkt/config.py | 38b4285666a2ce9fb5b3aa26cea2e0e97778099f1e5e88b6278a095ebad93b56 | COPIED then REWRITTEN: new key list, secret-looking value check, code hash |
| wkt_crypto/guards.py | wkt/guards.py | ce5e7ab79f162c5a86516784bfb539f9adf56f83cfb3e69cda6903831b7975ae | `counted_gate` copied. Alpaca URL assert replaced by paper-mode, allowlist and source-scan asserts |
| wkt_crypto/engine.py, demo.py, scorecard.py | wkt/engine.py, demo.py, scorecard.py | not copied | NEW. Loop shape and demo idea only |
| (none) | wkt/alpaca.py, wkt/regime.py | not copied | Alpaca client not reused. Regime detector cut from this build (see CHANGES-2026-11-30.md) |

Deliberate divergences from the stock behavior:
1. Fills use a live ask and bid (the stock watcher fills at a bar open).
2. The `zac` ledger treats stops and targets as NOT resting orders (variant A) and triggers on the haircut-adjusted bid.
3. No PDT counter, no session hours, no step-up.
4. Every log line carries `config_hash`, `code_sha256` and `commit`.
