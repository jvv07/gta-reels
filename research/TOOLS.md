# Tools evaluated (reuse before building)

| Tool | What it does | Verdict | Notes |
|---|---|---|---|
| artbyjazi/autoclip (GitHub, MIT) | Local clipper: transcribe, LLM picks moments, 9:16 reframe, animated captions, review UI | To test first | Fully offline option (Whisper + Ollama); speaker tracking built for people, may misframe cartoons |
| mutonby/openshorts (GitHub, MIT, ~7k stars) | Clip generator + YouTube studio, faster-whisper word captions | To test | Face-tracking crop (MediaPipe/YOLO): check fallback for animated content |
| SamurAIGPT/AI-Youtube-Shorts-Generator | Whisper + LLM highlight ranking + vertical crop | Backup | Simple, scriptable |
| ClipsAI/clipsai | Python library: WhisperX transcript-based clip finding | Building block | Good if we need custom ranking |
| OpusClip (paid) | Hosted clipper | Not now | $29/mo Pro covers 3h; tuned for talking heads |

Open: find what GTA/gaming clip pages and r/clipping actually use for auto-posting to Instagram.
