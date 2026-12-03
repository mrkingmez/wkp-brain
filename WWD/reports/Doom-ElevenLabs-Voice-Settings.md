# Doctor Doom Voice: ElevenLabs Settings and Prompt

Original voice only. Do not clone or imitate any real actor (not Robert Downey Jr., not any film Doom).

## 1. Voice Design prompt (paste as is)

Native English with a thick Central European accent, a Latverian ruler from a fictional Eastern European country. Male, 50s. Studio-quality recording. Persona: cold regal tyrant. Emotion: commanding, contemptuous, controlled. Very deep, low-pitched baritone, smooth with a slight gravel. Slow, deliberate, measured pace with weight on every sentence. Theatrical and quiet, menace without shouting.

Guidance scale: start at 30 percent. If the accent comes out too weak, raise it to 40. If the audio sounds thin or harsh, lower it to 20.

Preview text: use Test Line 1 below (a full sentence or short paragraph, not a short phrase).

## 2. Model

- First choice: Eleven v4 (the newest model, supports audio tags). If it is not in your model menu, use Eleven v3.
- Second choice: Eleven v3 (supports audio tags, full emotional range, good for a theatrical read).
- Multilingual v2: fallback only. It is steadier, but a cold, theatrical read is easier to steer with tags on v4 or v3.
- Pauses on v4 and v3: use ellipses and line breaks. Pause tags do not work on those models.

## 3. Starting slider values

| Setting | Start here | If it sounds wrong |
|---|---|---|
| Stability | 55 | Too flat or robotic: lower to 40 to 45. Too wild or the accent drifts between takes: raise to 65. |
| Similarity | 75 | Voice changes between takes: raise to 85. Sounds harsh or noisy: lower to 65. |
| Style exaggeration | 0 | Keep at 0. It adds delay and lowers stability. |
| Speaker boost | On | Turn off if the voice sounds hollow or over-processed. |
| Speed | 0.9 | Too slow: 1.0. Not menacing enough: 0.85. Do not go below 0.8. |

Model notes:
- Eleven v3 has no Similarity, Speaker boost or Speed controls. Use Stability only, and set the pace with commas, ellipses and tags.
- Eleven v4 has Stability and Similarity only. No Style or Speed. Same pace rule as v3.
- Multilingual v2 shows all five settings.

## 4. Audio tags (v4 and v3 only)

Square brackets, placed before the line or phrase. Start with these:

- [low, commanding voice]
- [slow, measured]
- [cold, contemptuous]
- [menacing]
- [calm fury]
- [pause] is not supported, use "..." instead.

Rules:
- Two tags per line at most. Stacking more makes the read theatrical in the wrong way.
- Tags that describe the voice, like [low, commanding voice], are safer than action tags.
- Keep the line text itself unchanged. Add only the tag in front.
- Delete a tag that does nothing. Not every tag works on every voice.

## 5. Test lines (verbatim from the script)

Test Line 1 (Section 2, the name):

Victor von Doom. Born in Latveria to a poor Romani family. Stan Lee and Jack Kirby introduced me in Fantastic Four issue 5, 1962. Lee wanted a name that was simple and menacing. Kirby saw Death in an iron mask. Both were right.

Tagged version for v4 or v3:

[low, commanding voice] Victor von Doom. Born in Latveria to a poor Romani family. Stan Lee and Jack Kirby introduced me in Fantastic Four issue 5, 1962. Lee wanted a name that was simple and menacing. [cold, contemptuous] Kirby saw Death in an iron mask. Both were right.

Test Line 2 (Section 5, the ranking):

Above me, the Tribunal and the Beyonders. Then Thanos with the Gauntlet, Galactus, Molecule Man. I sit with Strange and Reed. For now. An opinion. Doom's.

Tagged version for v4 or v3:

[slow, measured] Above me, the Tribunal and the Beyonders. Then Thanos with the Gauntlet, Galactus, Molecule Man. I sit with Strange and Reed. [menacing] For now. An opinion. Doom's.

## 6. If the voice is wrong

Change one thing at a time.

- Accent too light or too strong: edit the accent words in the prompt, then redo Voice Design.
- Too young or too thin: add "man in his 60s" and "booming, chest resonance".
- Too angry or shouting: remove [menacing], raise Stability to 65.
- Too sleepy: lower Stability to 45 and use [cold, contemptuous] on the first line only.
- Pronounces Latveria oddly: respell once in the text, for example "Lat-VEER-ee-uh", and keep the spelling in the line only for the voice file.
