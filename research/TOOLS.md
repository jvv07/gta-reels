# Tools evaluated (reuse before building)

| Tool | What it does | Verdict | Notes |
|---|---|---|---|
| artbyjazi/autoclip (GitHub, MIT) | Local clipper: transcribe, LLM picks moments, 9:16 reframe, animated captions, review UI | To test first | Fully offline option (Whisper + Ollama); speaker tracking built for people, may misframe cartoons |
| mutonby/openshorts (GitHub, MIT, ~7k stars) | Clip generator + YouTube studio, faster-whisper word captions | To test | Face-tracking crop (MediaPipe/YOLO): check fallback for animated content |
| SamurAIGPT/AI-Youtube-Shorts-Generator | Whisper + LLM highlight ranking + vertical crop | Backup | Simple, scriptable |
| ClipsAI/clipsai | Python library: WhisperX transcript-based clip finding | Building block | Good if we need custom ranking |
| pedroluz/instapost (PyPI, MIT, v0.2.1 Feb 2026) | Python posting of Reels via official Graph API | Backup | Auto-uploads local files to Catbox (public host) to get a URL. No scheduling. Meta Business Suite stays simpler at our volume. Evaluated 2026-12-07 |
| AgriciDaniel/claude-shorts (GitHub, MIT, 764 stars) | Claude Code skill: faster-whisper, Remotion karaoke captions, 9:16 reframe | No | Face, cursor or speaker tracking only, no documented mode for cartoons/TV; adds Node + Remotion. render.py already does our layout. Read docs only, 2026-12-09 |
| KyaniteLabs/kinocut (GitHub, Apache-2.0, 231 stars) | FFmpeg MCP server/CLI: shorts, subtitles, pre-publish quality checks | No for now | Its `video_quality_check` could catch bad renders if we go unattended at 2-3/day. Nothing else beats render.py. Read docs only, 2026-12-09 |
| gitroomhq/postiz-app (GitHub, AGPL-3.0) | Scheduler for IG, TikTok, YouTube + 11 more; public API, n8n node | Not now | Self-host needs Postgres, Redis and our own Meta/TikTok/YouTube developer apps (approval can take weeks). Cloud tier ~$20/mo. Worth it only if daily 3-platform posting gets tedious. One case (ashen_one, 2026-07) sends TikTok to drafts and posts by hand to avoid shadowbans. README only, 2026-12-11 |
| OpusClip (paid) | Hosted clipper | Not now | $29/mo Pro covers 3h; tuned for talking heads |

Open: find what GTA/gaming clip pages and r/clipping actually use for auto-posting to Instagram.
