# Research log (newest first)

## 2026-12-09 (evening): scheduled research run
Checked: Instagram originality rules, Content Protection, Trial Reels, Nov/Dec feature changes; top GTA 6 Reels; in-game TV
coverage; enforcement; campaigns; clipping advice; GitHub clippers. 14 searches. performance.csv still empty.
What changed for us:
- CORRECTION, the big one: Instagram's own page lists subtitles as NOT a material edit, next to borders and watermarks, and
  says on-screen text must do more than describe. Our playbook counted burned captions and English subs as protection.
  They are not. Most batch 1 and 2 hooks are labels ("GTA 6 gun safety PSA", "Right Wing's riddle") and likely fail.
  (creators.instagram.com/blog/rewarding-original-creators-on-instagram, /original-content-guidelines)
- CORRECTION: Content Protection matches can be partial, so reframing does not make us safe. A match is not a strike.
  (contentrewards.com 2026-11-26)
- Trial Reels need 200+ followers on a professional account. Off the table at launch. (superprofile.bio citing IG Help)
- Holiday content is live in game: a Thanksgiving radio ad was found on WKTT, reported 2026-12-02. Nothing confirmed on TV.
  Christmas TV ads would be fresh footage few pages have. (pushsquare.com)
- Enforcement: nothing found on released-game TV clips. Latest action is DMCAs on 11 GitHub repos of unofficial PC ports
  (shazoo.ru 2026-12-04, headline only).
- Theme page and Reddit advice: generic or vendor claims, no usable evidence. Nothing adopted.
Not reachable: YouTube view counts (rate limited), X trend page (blocked), so show-by-show demand is still unmeasured.

Fact bank for hooks (adds information, which is what Instagram asks for):
- Where Does It Hurt? / iguana clip: cold-stunned iguanas really do fall out of trees in Florida. [general knowledge]
- Telenovela: Rockstar wrote about 40 minutes of it, parody of Pasion de Gavilanes. (cut.pro 2026-11-23, citing Polygon)
- Megamundo: Marisol (telenovela) and Yarelis (doctor) are the same actress, Camila Moreno; Tony Chiroldes and J. Eddie
  Martinez also play in both shows. (geekradar.co 2026-12-06)
- The Doctor Will See You Now: the doctor is J.B. Smoove. (inverse.com 2026-12-04)
- Tyrone Show: ranked #1 GTA 6 show by Inverse; The Boondocks creator Aaron McGruder wrote for GTA 6. Do not claim he wrote
  Tyrone, the source does not say so. (inverse.com 2026-12-04)
Pipeline to do: render.py draws one hook at 112pt for the whole clip, about 2 short lines before it covers the video.
Fact hooks need smaller type or a second timed text line. Rewrite batch hooks before posting.

Proposed experiments (first 7 posts; small samples, so treat results as direction, not proof):
1. Fact hook vs "devs knew" hook: 3 ads/PSAs each, similar length. Measure avg_watch_s / length_s and
   reach_nonfollowers_48h. Keep the style that wins on both. Every post must pass the remove-our-text test.
2. Telenovela series: "I paused GTA 6 for a soap opera, Ep 1, 2, 3", 3 posts over a week. Measure follows_48h per 1K views
   vs ads/PSAs. Continue if clearly higher.
3. Ranked countdown: "Leonida PSAs ranked", 5 clips, under 45s, once. Measure shares_48h per 1K views vs single PSAs.
Guardrail: check Account Status on day 7. If flagged, stop single clips and post only narrated or ranked formats.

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
