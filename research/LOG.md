# Research log (newest first)

## 2026-12-09: source in, batch 1 rendered
- Source: RH9wmbJiB74 (3h25m, 1080p60 AV1) stored as release source-1. Analysis (transcripts + scene cuts) in release analysis-1, made by analyze-source.yml (9 parallel runners, ~8 min).
- Batch 1: 32 clips (pipeline/clips_batch1.json), rendered with pipeline/render.py (~40s per clip on 2 CPUs). Review page: https://claude.ai/artifact/W1r7fB8ZcYxZEKHBjSWkeu
- Release creation/asset upload via the session proxy is refused; full-quality clips live only in the session workspace. Re-render from source + clips json when needed.
- Spanish (Megamundo telenovela) transcripts are rough; English subs need a translate pass before those clips are usable.

## 2026-12-07: scheduled research run
Checked: Instagram confirmed changes since Oct 2026, Content Protection launch, AI-label rule, GTA VI TV coverage,
Take-Two enforcement, clipper length/frequency guidance, Graph API posting libs. ~10 searches. performance.csv empty, no own data yet.
- NEW 2026-11-17: Instagram Content Protection. Enrolled creators get fingerprint matches on uploads "identical" to their
  video and can track, hide, or force a credit link. Many accounts post the same GTA TV footage, so a raw segment can be
  matched to whoever enrolled first (or Rockstar). Means: never post an unaltered segment; reframe/zoom + re-cut + burned
  text so our upload is not identical. (tubefilter 2026-11-17)
- NEW 2026-12-02: unlabeled realistic AI content loses recommendations; repeat = whole profile ineligible. Stylized
  content and minor AI edits exempt. GTA footage + Whisper captions are fine; label anything realistic AI-generated.
  (techcrunch 2026-12-02)
- Meta Q3 call 2026-10-21: ~45% of recommended Reels are under a day old; Reels ranks sequences. Means: steady daily
  cadence beats batch dumps. (keywordseverywhere confirmed-changes tracker, checked 2026-12-06)
- Hashtag cap of 5 per post since 2025-12-18 was missing from PLAYBOOK. Added.
- GTA VI TV lineup is bigger than our notes: Weazel also airs Right Wing, Barnyard Blue, The Johnsons and live-action
  The Tyrone Show (trending on X for full sitcom episodes); Megamundo airs El Destino Extiende Sus Alas and Where Does It
  Hurt?; Visit Leonida = PSAs + infomercials. (gfinityesports 2026-11-25, X trending)
- Enforcement: nothing new on released-game TV clips. Take-Two's Aug 2026 DMCA subpoenas (Discord, X, YouTube, Microsoft)
  were about pre-release leaks only; Meta not named. (torrentfreak 2026-08-23)
- Clipper guidance (autoclip.dev, updated 2026-11-20): 20-45s, loop the ending, 2-3/day spaced hours apart, 6-9pm test window.
- Tools: instapost (Graph API, MIT) evaluated, backup only (see TOOLS.md).
Means for us: Content Protection is the one change that touches the pipeline: transformation must be visual, not just
text on top. Check the recording for Tyrone Show and the other new shows; they widen the source pool.

## 2026-12-07: source download lessons
- GitHub Actions + yt-dlp works for fetching source videos (workflow fetch-source.yml), but YouTube requires cookies from GitHub IPs (age gate and "not a bot" check).
- Cookies must be exported from an incognito window that is then closed, and they are burned after one run from a datacenter IP. One export = one run, so batch all URLs into one run.
- Runner needs -4 (no IPv6 route to googlevideo).

## 2026-12-07: initial research
- GTA VI released 2026-11-19 (PS5, Xbox Series). In-game TV: Weazel, Megamundo, Visit Leonida; Macca & Friends.
- Rockstar video policy: isolated in-game TV = takedown category. Joshua accepts the risk.
- Instagram Apr 2026 originality update: reposting accounts lose recommendations; material edits count as original.
- Buying accounts: against ToS; marketplace exists (a Whop campaign "Clip It Up" buys aged US/UK accounts);
  scams common. Decision: fresh account.
- Warmup consensus: 3 days niche viewing before posting. Tier-1 tricks unnecessary (Toronto).
- Clipping campaigns (Content Rewards/Whop): 13 GTA 6 campaigns on launch day, $0.35-$1.50 per 1K views.
  Possible later revenue path using the same pipeline on streamer VODs.
- Could not watch YouTube videos directly (fetch limits, no transcripts). Joshua can paste transcripts.
