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
| Upload-Post (upload-post.com, hosted API + scheduler) | One upload to IG, YouTube and more; queue and scheduling | No | Free plan: 10 uploads/month, no TikTok. TikTok needs Basic $16-24/mo. Free native schedulers (Meta Business Suite, TikTok web, YouTube Studio) cover 1-3 posts/day. Pricing page only, 2026-12-16 |
| buxuku/SmartSub (GitHub, MIT, 6.3k stars, active) | Desktop app: local Whisper transcribe, subtitle translate, burn-in | No | Same steps render.py and transcribe-ranges.yml already run; machine translation is exactly what kills Megamundo jokes. Search listing only, 2026-12-16 |
| open-subs/opensubs (GitHub, AGPL-3.0, 197 stars) | In-browser Whisper subtitles, translate, style, burn-in, no upload | Backup | Only if Joshua wants to fix subs himself without our pipeline. Search listing only, 2026-12-16 |
| artemiimillier/reels-autopost-skill (GitHub, MIT, 4 stars) | AI-agent skill to auto-post to IG, TikTok, Shorts via official APIs | Not read | Repo outside this session's GitHub scope; appears to wrap a paid posting API. 2026-12-16 |
| danielehrhardt/postr (GitHub, MIT, 1 star) | Node/Python uploader to TikTok, Shorts, Reels with scheduling | No | Uses Instagram private API (account ban risk), 2 commits, unmaintained. GitHub page only, 2026-12-18 |
| getopenpost/openpost (GitHub, AGPL-3.0, ~1.1k stars) | Self-hosted scheduler, 20 networks incl. IG, TikTok, YouTube; Docker | Not now | Same blocker as Postiz: own Meta/TikTok/YouTube developer apps (30-60 min setup each plus approval); hosted $29/mo. Listing page only, 2026-12-18 |
| schwwaaa/AdSlicer (GitHub, no license, 0 stars) | Desktop app (Tauri/OpenCV) that finds commercial breaks in broadcast/VHS captures and exports ads | No | VHS-focused, unvalidated off macOS, no license. render.py already snaps clips to scene cuts (scenes_*.json), so PySceneDetect/ffmpeg blackdetect add nothing. GitHub page only, 2026-12-21 |
| OpusClip (paid) | Hosted clipper | Not now | $29/mo Pro covers 3h; tuned for talking heads |

Open: find what GTA/gaming clip pages and r/clipping actually use for auto-posting to Instagram.
