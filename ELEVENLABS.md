# ElevenLabs: what it's for on this channel

Tested on 16 Dec 2026 with zero credits spent: account read, voice list, model list and two price
estimates. Nothing was generated.

## Account
- **Plan:** Free. **10,000 credits/month**, 0 used. 3 custom voice slots, none used.
- Text-to-speech costs **1 credit per character**: a 148-character line on `eleven_v3` was quoted at
  148 credits (~$0.015).
- ⚠️ The free plan is generally for non-commercial use with attribution. Check ElevenLabs' current
  pricing page before using anything from it in a **monetized** video; that needs a paid plan.

## Use it for
| Tool | Why | Where it fits |
|---|---|---|
| **Voice Isolator** (`audio_isolation`) | Strips fan, traffic, echo and TV noise from her phone recording far better than ffmpeg filters, without changing her voice | Step 1, before `clean_audio.py` (which then only levels and limits) |
| **Scribe** speech-to-text (`eleven_scribe_v1`) | Word-level timestamps and possibly better Hinglish than Whisper. Worth one side-by-side test | Optional replacement for `transcribe.py` |
| Sound effects / music | A short intro sting or a soft bed under the end card | Optional, small |

## Don't use it for
- **Cloning or replacing Mom's voice** (Voice Changer, TTS in a cloned voice, Voice Design). The
  channel's whole point is her real voice; that's in PLAN.md as a rule.
- Stock-voice narration of lessons. That turns the channel into the mass-produced AI content
  YouTube demonetizes.

## Getting her recording to ElevenLabs
**Done (16 Dec 2026):** an ElevenLabs API key is saved as a network secret on the Moms_Channel
environment. The proxy adds it to requests to `api.elevenlabs.io`, so the pipeline can upload files
from here directly. Scripts send the header `xi-api-key: proxy-injected` and the proxy replaces it with the real key.
- It's a **restricted key**: account info (`/v1/user/subscription`) is refused with "missing
  permission user_read". That's fine; check credits with the connector's `account_get_usage` instead.
- `/v1/audio-isolation` and `/v1/speech-to-text` accepted the key, and empty test requests stopped
  at the missing-file check (HTTP 422, nothing charged). The first real run confirms the
  permissions fully.
- **First real run (17 Dec 2026, Rectification Part 1): refused.** `/v1/audio-isolation` returned 401
  "missing the permission audio_isolation" (the earlier 422 came before the permission check). Nothing
  was charged (usage still 0 / 10,000). To enable it: ElevenLabs → Developers → API keys → edit the key →
  turn on **Audio Isolation** (and **Speech to Text** for Scribe), then update the value of the network secret
  for `api.elevenlabs.io` in the Moms_Channel environment settings. No code change is needed.
- Cost to plan for: Voice Isolator is billed by audio length, and a chapter is now ~11 minutes of raw
  recording, so check the rate against the 10,000 free credits first and isolate only the kept (edited) sections.

Before any paid run, get a free `estimate_only` quote and compare it with the remaining credits.
