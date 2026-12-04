# Ian Trailer VO Slot Map, 2026-12-03

Source: `Post-Production\reports\Ian-Trailer-v1-Critique-2026-12-03.md`. 24 fps. Timecode HH:MM:SS:FF, frame = round(sec x 24). Anchor checks: 40.04=00:00:40:01, 43.63=00:00:43:15, 45.96=00:00:45:23, end 49.875=00:00:49:21 (all pass).

Method: open slot = 0.20 to 40.00 (alt: 0.20 to cover start) minus silent zones. A slot that begins on a hard cut starts 0.15 s after it. Each extra line inside one slot costs 0.5 s of air before it (capacities below are for the whole slot as one line; subtract 0.5 s x 140/60 = 1.2 words or x120/60 = 1.0 word per extra line). Leak 2.50 to 2.75 is no-start (a line may run through it, not begin in it). Lines should not start in the 0.15 s after a hard cut. Words = length x wpm / 60.

## 1. MAIN map (v1 as is, 49.875 s)

| # | Orig # | In s | In TC | Out s | Out TC | Len | What |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.00 | 00:00:00:00 | 2.500 | 00:00:02:12 | 2.50 | Man under car, wrench turning |
| 2 | 2 | 2.50 | 00:00:02:12 | 2.750 | 00:00:02:18 | 0.25 | Magenta light leak |
| 3 | 3 | 2.75 | 00:00:02:18 | 4.210 | 00:00:04:05 | 1.46 | Ball rolls, bumps the boot (memory) |
| 4 | 4 | 4.21 | 00:00:04:05 | 6.960 | 00:00:06:23 | 2.75 | Man and boy at the truck (still) |
| 5 | 5 | 6.96 | 00:00:06:23 | 9.420 | 00:00:09:10 | 2.46 | R3 wrench hand-off (still) |
| 6 | 6 | 9.42 | 00:00:09:10 | 11.250 | 00:00:11:06 | 1.83 | Dissolve R3 to R3b |
| 7 | 7 | 11.25 | 00:00:11:06 | 12.750 | 00:00:12:18 | 1.50 | R3b (still) |
| 8 | 8 | 12.75 | 00:00:12:18 | 15.790 | 00:00:15:19 | 3.04 | Duffel and gloves |
| 9 | 9 | 15.79 | 00:00:15:19 | 20.290 | 00:00:20:07 | 4.50 | Homecoming hug |
| 10 | 10 | 20.29 | 00:00:20:07 | 24.540 | 00:00:24:13 | 4.25 | Photo tears |
| 11 | 11 | 24.54 | 00:00:24:13 | 26.830 | 00:00:26:20 | 2.29 | Woman at bonfire (still) |
| 12 | 12 | 26.83 | 00:00:26:20 | 30.500 | 00:00:30:12 | 3.67 | Covered car, door rises |
| 13 | 13 | 30.50 | 00:00:30:12 | 34.540 | 00:00:34:13 | 4.04 | Two men on tailgate (still) |
| 14 | 14 | 34.54 | 00:00:34:13 | 37.290 | 00:00:37:07 | 2.75 | Ball rolls toward the car |
| 15 | 15 | 37.29 | 00:00:37:07 | 40.040 | 00:00:40:01 | 2.75 | Man working under car |
| 16 | 16 | 40.04 | 00:00:40:01 | 43.630 | 00:00:43:15 | 3.59 | Cover (still) |
| 17 | 17 | 43.63 | 00:00:43:15 | 45.960 | 00:00:45:23 | 2.33 | Banner photo (still) |
| 18 | 18 | 45.96 | 00:00:45:23 | 49.040 | 00:00:49:01 | 3.08 | Book catalog (still) |
| 19 | 19 | 49.04 | 00:00:49:01 | 49.875 | 00:00:49:21 | 0.84 | Fade to black |

Hard cuts (s): 2.50, 2.75, 4.21, 6.96, 9.42, 11.25, 12.75, 15.79, 20.29, 24.54, 26.83, 30.50, 34.54, 37.29, 40.04, 43.63, 45.96, 49.04. The 2.50 and 2.75 edges are the leak (dip), not hard cuts for line purposes.

## 2. SILENT zones (no voice)

Preferred silent (list separately):
- 9.42 to 11.25  [00:00:09:10 to 00:00:11:06]  (1.83 s)  Morph R3 to R3b
- 11.25 to 12.75  [00:00:11:06 to 00:00:12:18]  (1.50 s)  R3b hold

Hard silent:
- 20.29 to 24.54  [00:00:20:07 to 00:00:24:13]  (4.25 s)  Photo tear
- 40.04 to 49.88  [00:00:40:01 to 00:00:49:21]  (9.84 s)  Cover chord, author card, plate card, fade (to end)

No-start: 2.50 to 2.75 [00:00:02:12 to 00:00:02:18] leak.

## 3. OPEN SLOTS, main map

### Strict (R3b hold silent too)

| Slot | Start s | Start TC | End s | End TC | Len s | Words @140 | Words @120 |
|---|---|---|---|---|---|---|---|
| A | 0.20 | 00:00:00:05 | 9.42 | 00:00:09:10 | 9.22 | 21.5 | 18.4 |
| B | 12.90 | 00:00:12:22 | 20.29 | 00:00:20:07 | 7.39 | 17.2 | 14.8 |
| C | 24.69 | 00:00:24:17 | 40.00 | 00:00:40:00 | 15.31 | 35.7 | 30.6 |
| TOTAL | | | | | 31.92 | 74.5 | 63.8 |

Total open 31.92 s; capacity 74.5 words @140, 63.8 words @120 (one line per slot, before air for extra lines).

### Loose (R3b hold open)

| Slot | Start s | Start TC | End s | End TC | Len s | Words @140 | Words @120 |
|---|---|---|---|---|---|---|---|
| A | 0.20 | 00:00:00:05 | 9.42 | 00:00:09:10 | 9.22 | 21.5 | 18.4 |
| B | 11.40 | 00:00:11:10 | 20.29 | 00:00:20:07 | 8.89 | 20.7 | 17.8 |
| C | 24.69 | 00:00:24:17 | 40.00 | 00:00:40:00 | 15.31 | 35.7 | 30.6 |
| TOTAL | | | | | 33.42 | 78.0 | 66.8 |

Total open 33.42 s; capacity 78.0 words @140, 66.8 words @120 (one line per slot, before air for extra lines).

## 4. ALT map (Fix 2 + Fix 4)

Fix 2: ball shot (34.54 to 37.29) removed with ripple; tailgate shot moved ahead of the covered-car/door shot (woman 24.54-26.83, then tailgate, then covered car/door, then working). Fix 4: cut at 43.63 (original), so cover only, banner and catalog gone. ASSUMPTION: the cover keeps its v1 length 3.59 s (about 4 s) and the fade is the 12-frame dip inside that length; the plate card and any longer end hold are NOT in the alt. If the cover is held to a full 4.00 s the end moves to +0.41 s and nothing else changes.

| # | Orig # | In s | In TC | Out s | Out TC | Len | What |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.00 | 00:00:00:00 | 2.500 | 00:00:02:12 | 2.50 | Man under car, wrench turning |
| 2 | 2 | 2.50 | 00:00:02:12 | 2.750 | 00:00:02:18 | 0.25 | Magenta light leak |
| 3 | 3 | 2.75 | 00:00:02:18 | 4.210 | 00:00:04:05 | 1.46 | Ball rolls, bumps the boot (memory) |
| 4 | 4 | 4.21 | 00:00:04:05 | 6.960 | 00:00:06:23 | 2.75 | Man and boy at the truck (still) |
| 5 | 5 | 6.96 | 00:00:06:23 | 9.420 | 00:00:09:10 | 2.46 | R3 wrench hand-off (still) |
| 6 | 6 | 9.42 | 00:00:09:10 | 11.250 | 00:00:11:06 | 1.83 | Dissolve R3 to R3b |
| 7 | 7 | 11.25 | 00:00:11:06 | 12.750 | 00:00:12:18 | 1.50 | R3b (still) |
| 8 | 8 | 12.75 | 00:00:12:18 | 15.790 | 00:00:15:19 | 3.04 | Duffel and gloves |
| 9 | 9 | 15.79 | 00:00:15:19 | 20.290 | 00:00:20:07 | 4.50 | Homecoming hug |
| 10 | 10 | 20.29 | 00:00:20:07 | 24.540 | 00:00:24:13 | 4.25 | Photo tears |
| 11 | 11 | 24.54 | 00:00:24:13 | 26.830 | 00:00:26:20 | 2.29 | Woman at bonfire (still) |
| 12 | 13 | 26.83 | 00:00:26:20 | 30.870 | 00:00:30:21 | 4.04 | Two men on tailgate (still) |
| 13 | 12 | 30.87 | 00:00:30:21 | 34.540 | 00:00:34:13 | 3.67 | Covered car, door rises |
| 14 | 15 | 34.54 | 00:00:34:13 | 37.290 | 00:00:37:07 | 2.75 | Man working under car |
| 15 | 16 | 37.29 | 00:00:37:07 | 40.880 | 00:00:40:21 | 3.59 | Cover, push in, fades out in last 12 frames (ends where banner began) |

Alt file length 40.88 s [00:00:40:21] (v1 minus the 2.75 s ball and minus everything after the cut at 43.63).

Silent zones, alt:
- 9.42 to 11.25  [00:00:09:10 to 00:00:11:06]  (1.83 s)  Morph (preferred silent)
- 11.25 to 12.75  [00:00:11:06 to 00:00:12:18]  (1.50 s)  R3b hold (preferred silent)
- 20.29 to 24.54  [00:00:20:07 to 00:00:24:13]  (4.25 s)  Photo tear
- 37.29 to 40.88  [00:00:37:07 to 00:00:40:21]  (3.59 s)  Cover chord and fade to end

No-start: 2.50 to 2.75 leak. Note: shots 1 to 11 are unchanged, so alt slots A and B equal main.

### Alt open slots (window 0.20 to cover start 37.29)

#### Strict

| Slot | Start s | Start TC | End s | End TC | Len s | Words @140 | Words @120 |
|---|---|---|---|---|---|---|---|
| A | 0.20 | 00:00:00:05 | 9.42 | 00:00:09:10 | 9.22 | 21.5 | 18.4 |
| B | 12.90 | 00:00:12:22 | 20.29 | 00:00:20:07 | 7.39 | 17.2 | 14.8 |
| C | 24.69 | 00:00:24:17 | 37.29 | 00:00:37:07 | 12.60 | 29.4 | 25.2 |
| TOTAL | | | | | 29.21 | 68.2 | 58.4 |

Total open 29.21 s; capacity 68.2 @140, 58.4 @120.

#### Loose

| Slot | Start s | Start TC | End s | End TC | Len s | Words @140 | Words @120 |
|---|---|---|---|---|---|---|---|
| A | 0.20 | 00:00:00:05 | 9.42 | 00:00:09:10 | 9.22 | 21.5 | 18.4 |
| B | 11.40 | 00:00:11:10 | 20.29 | 00:00:20:07 | 8.89 | 20.7 | 17.8 |
| C | 24.69 | 00:00:24:17 | 37.29 | 00:00:37:07 | 12.60 | 29.4 | 25.2 |
| TOTAL | | | | | 30.71 | 71.7 | 61.4 |

Total open 30.71 s; capacity 71.7 @140, 61.4 @120.

Alt note: the critique's third VO line (37.50 to 39.90, 'The car was / the easy part.') no longer fits where it was: the working shot is now 34.54 to 37.29, so that line moves to about 34.74 to 37.09 (inside slot C).

## Totals

- Main strict: 31.92 s open, 74.5 words @140, 63.8 @120.
- Main loose: 33.42 s, 78.0 @140, 66.8 @120.
- Alt strict: 29.21 s, 68.2 @140, 58.4 @120.
- Alt loose: 30.71 s, 71.7 @140, 61.4 @120.
