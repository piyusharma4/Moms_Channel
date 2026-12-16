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

## Blocker: getting her recording to ElevenLabs
This connector can't upload a file from this machine (it only takes a direct https link). Options:
1. **(Recommended)** Save an ElevenLabs **API key** on the Moms_Channel environment with the secure
   form (never paste it in chat). Then the pipeline uploads straight from here and
   `api.elevenlabs.io` is allowed automatically.
2. Share the recording by public link. It works, but makes her raw audio public to anyone with the
   link.

Before any paid run, get a free `estimate_only` quote and compare it with the remaining credits.
