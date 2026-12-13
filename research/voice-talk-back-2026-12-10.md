# Voice Talk-Back Plan (working source, 2026-12-10, software-director)

Question: can a voice front door become the "speaking part" of our build so Zac and Jarvis talk without typing when he is home. Research and plan only. Nothing bought, installed, downloaded or posted.

## 1. What Mars most likely is
Source: the creator's own video text (docx Zac sent, Dec 8 2026). It says only: $10 Echo Dot from a garage sale, "had Claude flash new software", connected to Home Assistant, named Mars, own voice and personality, reads texts, schedule, 3D print time, and once logged into a shift app and started a swap.
Verified from primary sources this session:
- Home Assistant Voice Preview Edition is an ESP32-S3 device with XMOS audio chip, ESPHome firmware, on-device wake word (microWakeWord: "Okay Nabu", "Hey Jarvis", "Hey Mycroft"), price listed at $59 (home-assistant.io/voice-pe, fetched today). It can "run local or in the cloud".
- Wyoming is the open peer-to-peer protocol Home Assistant uses to link mics, wake word, speech-to-text (Faster Whisper, Whisper.cpp, Vosk), text-to-speech (Piper). It has no authentication or encryption by design: trusted network only (OHF-Voice/wyoming README).
- openWakeWord is an open-source wake word library, pip install, trainable custom words (dscripka/openWakeWord README).
Best guess (NOT verified): the Echo Dot runs replacement Linux/Android-style firmware as a Home Assistant voice satellite (mic and speaker only). Home Assistant's voice pipeline sends the words to an LLM (Claude) with tools. The text, schedule and shift-swap abilities are the LLM plus tool connections, not the Echo itself. The hardware is NOT an ESP32 (the Voice PE is the ESP32 product).
Could not verify: the exact Echo Dot generation, the flashing method, whether it is Wyoming or something custom, whether the creator published steps. The video does not say. Echo Dot flashing methods I recall (older MediaTek models can be rooted) were not confirmed by a source today.

## 2. Options for OUR build
Our real need is a voice into THIS Claude Code session and its agents. Home Assistant is a house-control product; we have no smart home on file, so it only matters as a microphone body.

| Opt | What | Cost | Effort | Risk |
|---|---|---|---|---|
| 0 | Claude Code `/voice` dictation at the PC (hold or tap a key, text lands in the prompt). Docs: needs a claude.ai login and a local mic, audio goes to Anthropic for transcription, not local, not in cloud or SSH sessions. | $0 | one setting | audio leaves the machine; no spoken reply; Zac must be at the PC |
| B | Phone: Claude app voice mode (all plans, mobile and desktop per Claude Help Center) for talking to Claude; Remote Control (claude.ai/code or the Claude app drives the session on the PC, PC must stay on, API keys unsupported). Phone keyboard dictation also works inside that session. | $0 | 10 minutes | voice mode talks to a general Claude, not Jarvis unless it is the Remote Control session; typing/dictation, spoken replies not confirmed for Remote Control |
| A | PC mic and speakers: wake word (openWakeWord) then local GPU Whisper (already used by wwd-video-transcriber) then a bridge script to Claude then local TTS (Kokoro files are on disk) or ElevenLabs. | $0 with Kokoro; ElevenLabs uses credits on his plan | 2 to 4 evenings | echo/false wakes, TV triggers, GPU shared with transcription and ComfyUI |
| C | Home Assistant Voice PE ($59) or any ESP32 satellite, house-wide. Needs Home Assistant running somewhere (the PC or a small box) and a bridge anyway. | $59+ and a host | a weekend | spend (needs Zac yes), network exposure (Wyoming has no auth) |
| D | Flash an old Echo | $10 | high | bricking, warranty void, rooted audio device on the home network, no verified recipe, unknown Echo generation. Not recommended. |

Ranking: 0 and B today (free, minutes), then A as the real build, C only if Zac wants other rooms, D no.

## 3. The bridge
- Headless: `claude -p "text" --continue` or `--resume <id>`, `--output-format` for structured output (Claude Code headless docs, fetched today). Each call is a new process that resumes saved history. It reaches the same files and agents but is NOT the live window Zac is looking at.
- Agent SDK (Python or TypeScript) does the same with tool-approval callbacks, which is the clean place to put the speak-back confirm gate.
- Typing into the live interactive session (keystroke injection) is brittle; not recommended.
- Reply path: write the answer to text, speak the first two sentences, send the rest to the phone with SendUserFile or leave in logs.
- Latency (ESTIMATES, not measured): wake word under 0.3 s, GPU Whisper 0.5 to 1.5 s, Claude 4 to 30 s (more with agent calls), TTS 0.5 to 2 s. Expect 6 to 30 s round trip.
- Cost: speech-to-text, wake word and Kokoro cost no tokens. Tokens come only from the Claude call, drawn from the same subscription limit that is near 91 percent weekly. NOT verified: whether `claude -p` runs count against the subscription limit or need an API key (Remote Control and /voice both say API keys unsupported; check before building). Keep it cheap: a small local router answers time, status and "read me TASKS" with no model call; use a small model for the voice front; a short voice-only system prompt; cap reply length; "tell Jarvis" escalates to the full session; no loading of the big CLAUDE.md for chit-chat.

## 4. Safety
- Voice can only read, summarize, queue and draft. Spend, post, send, delete, schedule and git are blocked at the tool allowlist, not by a polite prompt. A spoken confirm is a later phase and needs: a read-back of the exact action, a separate confirm phrase that is not the wake word, and Zac's voiceprint match (voiceprints exist at D:\WKP\voiceprints).
- Wife and house: local wake word only (nothing streams until it fires), a visible and audible "listening" cue, a mute key, off by default at night, a way to turn it off that she can use. TV and guest voices must not act: speaker check before any action.
- Audio: kept in memory, not saved. Only text transcripts go to a local log (logs\voice\), no audio files. Option 0 and ElevenLabs send audio or text off the machine; Option A with Kokoro sends only the Claude text.
- Network: nothing exposed to the internet; no Wyoming port open beyond localhost; nothing on other networks (same rule as PAWS: Columbia County network never).
- Credit rule: no keys in files, environment variables only.

## 5. First build, small testable steps
1. Today, $0: Zac turns on `/voice` in Claude Code, tests it with the PC headset. Pass: a spoken sentence lands as text.
2. Today, $0: Zac starts Remote Control from the Claude phone app on his phone and sends one line. Pass: the phone drives the PC session.
3. Measure: record the real latency and token cost of 5 spoken questions through step 1.
4. Prototype (no installs without a yes): wake word, Whisper and speak-back in a throwaway venv in D:\WKP\scratch\voice, text-only, no tools, console log. Pass: "Jarvis, what is on TASKS today" reads back correctly.
5. Bridge: `claude -p --resume` with a read-only tool allowlist and the reply cap. Pass: 20 questions, zero actions taken.
6. Add Kokoro voice (needs the license check and decision FREEAI-2026-12-10-01 only if the ComfyUI add-on is used; Kokoro alone is files plus a small runner).
7. Only then: spoken confirm for low-risk actions (add a task, queue a decision). Money and posting stay manual.
Zac must tell us: what mic and speakers the PC has, which Android phone, whether the PC stays on at home, whether he wants other rooms (Option C), and yes to each install (queued as VOICE-2026-12-10-01).
Not done: no QA round (Zac order), no devils-advocate.
