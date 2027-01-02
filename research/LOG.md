# Research log (newest first)

## 2027-01-01: scheduled research run
Checked: Mosseri year-end statements, Instagram updates since 12-18 (alpinereach, napoleoncat/socialbee/postd listings), GTA VI patches,
Take-Two enforcement, GTA 6 viral-clip trackers (naise.ai, Virlo "everyone plays GTA 6 except me"), clip-page growth guides, GTA 6
campaign board, Instagram MCP servers. 11 searches/fetches. performance.csv still empty: no Reel posted, 23 days after batch 1. Render
artifact "reels" (posts 1-7) still valid until 2027-01-28. Repo still public.
What changed for us:
- Instagram: nothing new. No update after 12-10 (Edits Cloud/Plus) on alpinereach (checked 12-15); Mosseri's only year-end item found is
  Semafor's "What we got wrong" (12-29), about AI predictions, nothing on Reels or originality. His 2025 memo (authenticity, fingerprint real
  media) is already reflected in our rules.
- GTA VI: still no patch after 12-08 (fixes only). No new TV or radio. Nothing to record.
- Enforcement: nothing new. Latest Take-Two actions still leaks, old-map videos, PC ports, AI fakes.
- Trends: naise.ai GTA 6 tracker finds no new viral GTA 6 posts in 30 days; top posts are streamer reactions (@houseofhighlights via
  Kai Cenat) and gameplay. Virlo archived "In this town everyone plays GTA 6 except me" (TikTok audio by grunklyxd, 62.9M views over 337
  videos, 1 post/week now): dead, and its premise is not playing the game. Skip. No in-game TV clip in any tracker: TV is still an open lane.
- Growth guide, new (FindClout "How to scale a clip page to 100k", 2026-12-26): 7-10 Reels/week on one format, under 4 is too few, over 15
  cannibalizes; 2 of every 10 posts are recuts of clips that lost viewers in the first seconds; median of last 10 under 5,000 views = format
  not working yet; in their data 87% of views came from Thursday to Monday posts, Friday best, Tuesday worst (one football-season slice);
  comments weigh more than likes. Added to PLAYBOOK as consensus/vendor. Their repost-fingerprint numbers (crop >20%, rotate >5 deg, flip,
  speed change, 5s+ title screen "break" matching; 10+ flagged reposts in 30 days) are unsourced vendor claims: logged here only, not used.
  Instagram says speed changes do not count as a material edit.
- Campaigns: OpenClip board (checked 2027-01-01): 20 GTA 6 campaigns open (18 Content Rewards, 2 Clipster), $0.30-$2.00 per 1K, $24,040
  left. All music, edit, streamer or brand. Still none for in-game TV clips.
- Tools: two official-Graph-API Instagram MCP servers can publish Reels and read per-post insights (adelaidasofia-instagram-mcp, MIT, v0.1.2
  June 2026; drashrafsaiyed-cyber/instagram-mcp, MIT, 2 stars). Same blocker as everything else: Meta developer app + token. See TOOLS.md.
- Pipeline read: the bottleneck is not research or files, it is the manual posting step. Five runs in a row proposed posting and nothing went
  out. An unattended poster (GitHub Actions + official Graph API, media served from a public release URL, token as repo secret) would post
  1/day and fill performance.csv with no session and no app time. One-time cost for Joshua: create the Meta developer app and token (~30 min).
  Proposed below, not built.
- Skipped: autoclip.dev scoring page (updated 12-04, nothing new), openclip GTA 6 guide rules (unchanged), luminaclippers/3rdandlamar
  originality explainers (restate the April policy).

Proposed experiments (Jan 2 to Jan 8):
1. Start posting Sat Jan 2, 7pm Toronto, 1/day, psa_furries first (files in the "reels" artifact, captions.txt included), scheduled in one
   Meta Business Suite sitting. Keep the 12-30 translation split (Spanish Meta AI translation on posts 1, 4, 5). Measure median views_48h and
   shares per 1K vs the 5.6 bar. Day test for free: posts 4 and 5 land Tue/Wed, the other 5 Thu-Mon; compare views_48h.
2. Recut slot from week 2: the post with the lowest avg_watch_s at 48h gets a new first-second hook in its clip JSON, re-rendered via
   render-clips, reposted 7 days later. Measure recut views_48h vs original. Keep the slot if recuts beat the original 2 times out of 3.
3. Unattended posting: if Joshua makes the Meta developer app + long-lived token and adds it as a repo secret, I build a daily Actions poster
   + insights filler. Measure: 7 of 7 scheduled posts go out without him, and 48h/7d metric columns fill themselves.

## 2026-12-30: scheduled research run
Checked: Instagram changes since 12-28 (metricool, postd.ai Dec roundup, gainapp), GTA VI patches, Take-Two enforcement, viral TV moments,
gaming meme page growth guides, clipper Reels guides, Content Rewards campaigns, Meta AI translations for Reels, GTA 6 account growth data,
GitHub insights tools. 12 searches. performance.csv still empty: no Reel posted, 21 days after batch 1. The 12-28 render artifact "reels"
(posts 1-7, 79 MB) is still unexpired (until 2027-01-28); artifact host still blocked for this session, so frames not viewed. Repo still public.
What changed for us:
- Instagram: nothing new since 12-18. metricool page still dated 12-18; postd.ai December roundup (12-02) lists nothing after 11-27.
- Meta AI translations (new to us, not new on IG): every public Instagram account can turn on AI translation per Reel before publishing,
  English, Spanish, Hindi, Portuguese, optional review step, labeled "translated with Meta AI", shown to viewers in their preferred language,
  views broken down by language. (creators.facebook.com/blog/meta-ai-translations, read 12-30; latest dated update 2025-10-09) This is a
  free reach lever for our English ads/PSAs into the Spanish and Portuguese GTA audience. Cost: it dubs the voices, and non-US views lower
  the US share that theme-page campaigns want (>=40%). Test it, do not default it.
- GTA VI: no patch after 12-08 (third title update, fixes only, no TV or radio). (tweaktown) Nothing new to record.
- Enforcement: nothing new. Latest Take-Two actions still leaks, old-map videos, AI fakes.
- Trend data: GTA 6 creator posts in launch window (11-12 to 11-26) averaged 12.7% engagement on TikTok vs 4.7% on Instagram; Rockstar's
  own posts were 43.5M of 40.2B views, so creators carry the conversation. (influencers.club/research/gta-6, modified 11-30) Supports
  cross-posting to TikTok from day 1.
- Growth guides: FindClout gaming meme page guide (11-20): week 1 = 14 posts over 3 formats, rank by shares and saves, drop the weakest,
  then name the best format as a fixed series; a format at 2x page average shares over 3 tests becomes a series, under 0.5x gets dropped.
  Matches our decision rules; added the 2x/0.5x line. clipspeed (2026-04-01): share every Reel to Stories with a poll sticker, carousel
  follow-up after a strong Reel. Weak vendor source, not added.
- Campaigns: Content Rewards (still dated 12-17) unchanged: song, streamer (Lauren Hamden, ArthurTV $1.50/1K, Lacy pool) and creator
  campaigns only. 310babii (NPC memes, closest fit) is paused. Page states in-game TV clips are not allowed. Nothing for us.
- Tools: no new GitHub insights tool found; search returns only paid Apify scrapers. Lebmont8 / our own ~40-line script remain the plan.
- Skipped: OMR static-meme hack (2022, logged), buffer/hootsuite generic Reels tips, notebookcheck Rockstar-follows story (promo rumor).

Proposed experiments (Jan 1 to Jan 7):
1. Post the 7 renders, 1/day at 7pm Toronto from Jan 1, psa_furries first, scheduled in one Meta Business Suite sitting. Measure median
   views_48h and shares per 1K views_48h vs the 5.6 bar; day-4 views in notes.
2. AI translation split: turn on Meta AI translation (Spanish, review on) for posts 1, 4, 5 (psa_furries, tyrone_ai, ad_buckme); leave
   off on 3 and 6 (English) and on 2 and 7 (Megamundo, already Spanish). Measure views_48h of translated vs untranslated English posts and
   the Spanish share from the language breakdown. Keep it on if translated posts reach 1.3x or more and the US share stays at 40% or more.
3. Carry over from 12-28: same 7 files to TikTok and YouTube Shorts (search-phrase titles), and pinned side-taking comment on odd posts only.

## 2026-12-28: scheduled research run
Checked: Instagram changes since 12-25 (metricool, Palverse Dec roundup), GTA VI patches, Take-Two enforcement, Virlo trend data, viral
GTA 6 clips, clip-page growth guides, Content Rewards campaigns, Trial Reels in the Graph API, GitHub schedulers and insights tools.
12 searches. performance.csv still empty: no Reel posted, 19 days after batch 1. Four runs in a row proposed "post 1/day" and nothing
went out. Root cause found: finished MP4s only ever existed inside ephemeral Claude sessions (12-09 note), so Joshua had nothing to post.
What changed for us:
- Pipeline fix (this run): new workflow .github/workflows/render-clips.yml renders any clip ids from both batch files on GitHub's servers
  and returns the MP4s plus captions.txt as a downloadable Actions artifact (30 days). Default ids = posts 1-7. Run 52428309762 rendered
  posts 1-7 in ~4 min (lengths 25-45s), artifact "reels" 79 MB, expires 2027-01-28. Frames not viewed from here (artifact host blocked
  for this session): Joshua checks the hook text on the first file. render.py FONT_DIR is now an env override. Re-render anything later from the Actions tab, no session needed.
- Repo is public, and Releases hold the full GTA VI TV recording (source-1). Take-Two has sent GitHub DMCAs before (PC ports, 12-01/12-03),
  so a public 2GB recording is an easy target. Setting the repo private keeps every workflow working (2,000 free Actions min/month; a
  7-clip render is ~10-15 min).
- Instagram: nothing new since 12-18. metricool page still dated 12-18; Palverse December roundup lists nothing after 12-18 (Edits
  copyright check, Edits for iPad, AI label enforcement, all early Dec).
- Trial Reels via API: the official publishing API takes trial_params.graduation_strategy = MANUAL or SS_PERFORMANCE (auto-graduates if it
  performs well). Added Dec 2025. Same 200-follower bar. Lets us A/B two hooks of one clip without manual app work once we pass 200.
  (blotato.com 2026-12-02, quoting Meta docs; not verified against Meta directly)
- GTA VI: no patch after 12-08 (01.003.001, bug fixes only, no TV or radio). (rockstarintel) No new TV content to record.
- Enforcement: nothing new. Latest Take-Two actions still leaks, old-map videos, PC ports, AI fakes.
- Trend: Virlo data to 12-25, every GTA 6 topic steady or fading; 1 December video in the top 10 (@legends6k, TikTok, 5.7M, Dec 1).
  Top Reel @juliantaytm 11.8M. No in-game TV content in any list. Mainstream angle still alive: CNN syndicated "How GTA VI's Vice City
  stacks up to the real Florida" (keyt.com 2026-11-19), supports real-Florida fact hooks.
- Clip guide (openclip.app, updated 2026-11-30): render a separate file per platform from source, never re-upload one platform's export;
  pick Reels clips for shareability, TikTok for hook shock, Shorts for searchability; check reach split at 24h, 72h, 7d. Our clean render
  already satisfies the first rule.
- Campaigns: nothing new for TV clips on Content Rewards.
- Tools: see TOOLS.md (ig-publisher, instagram-reels-autopublisher, instazap, Instagram-Insights-Collector). None readable this run
  (outside GitHub scope); native schedulers stay.
- Skipped: socialmediatoday "Reels performance tips" (2024 test), gamesradar UGC monetization rumor (2026-04-10, no clip program).

Proposed experiments (Dec 29 to Jan 4):
1. Post the 7 renders from the render-clips run, scheduled in one sitting in Meta Business Suite, one per day at 7pm Toronto from 12-29,
   psa_furries first. Measure median views_48h of posts 1-7 and shares_48h per 1K views_48h vs the 5.6 bar; day-4 views in notes.
2. Platform split: same 7 files to YouTube Shorts with search-phrase titles ("GTA 6 furry PSA", "GTA 6 telenovela") and to TikTok with the
   hook as caption. Measure views_48h median per platform after 7 posts; the winner gets the second daily slot in week 2.
3. Pinned side-taking comment on posts 1, 3, 5, 7 only (e.g. "Worse than real Florida laws? Yes or no"), none on 2, 4, 6. Measure
   comments and shares per 1K views_48h, pinned vs not.

## 2026-12-25: scheduled research run
Checked: Instagram changes since 12-23, Trial Reels, "Your Algorithm" topic controls, GTA VI holiday content and patches, enforcement,
Virlo trend data, GTA 6 page growth, in-game TV coverage, Content Rewards campaigns, clipper guides, Reels insights API. 12 searches.
performance.csv still empty: no Reel posted, 16 days after batch 1.
What changed for us:
- Pipeline: the 7 hooks from 12-23 are now in clips_batch1.json / clips_batch2.json (psa_furries, mm_cliffhanger, hospital_iguana,
  tyrone_ai, ad_buckme, dr_nosedeaf, mm_seventeen). dr_nosedeaf is "The Doctor Will See You Now", the J.B. Smoove show (12-09 entry), so
  that hook is safe. Re-render only these 7 (render.py takes clip ids after the 4 paths). Old label hooks are in git history.
- Instagram: no change since 12-18. metricool news page is dated 12-18 with no newer entry. The 20/day Trial Reels cap that turns up in
  search is a 2025 test, irrelevant at our volume. "Your Algorithm" (viewers add or drop topics across Reels, Explore and feed; feed since
  June 2026) rewards a single clear topic: keep every post GTA 6 and say "GTA 6" in hook or caption. (about.instagram.com, metricool 2026-09-08)
- GTA VI: no holiday content in story mode as of 12-21; no patch after 12-08 reported. Only festive item is the decorated house on Sunset
  Drive, Key Lento (not TV). (theclick.gg 2026-12-21) Holiday watch closed.
- Enforcement: nothing new. Take-Two actions remain leaks, old-map videos and AI fakes.
- Trend: Virlo data to 12-24, all GTA 6 topics steady or fading, no December video in the top 10. New top entries: @gta_6.2026 25.3M and
  @gameforensics 21.4M (TikTok, Nov 12 and 19). Top Reel still @dyllieshorts 19.5M.
- Content: Gigantum (2026-11-26) calls Right Wing the one in-game TV show worth watching ("both hilarious and insightful"). We have three
  Right Wing clips (rw_72cents, rw_riddle, rw_border). Use it as a hook source.
- Campaigns: Content Rewards (updated 12-17) lists 6 open GTA 6 campaigns, all song, streamer or creator tied; many closed or out of budget
  (Kai Cenat, Dylan Page, KreekCraft pools). Still none for TV clips.
- Tools: Instagram Graph API Reels insights gives views, reach, shares, saved, ig_reels_avg_watch_time, reels_skip_rate per Reel. Follows and
  non-follower reach are not available per Reel, so those columns stay manual. A small script could fill the rest of performance.csv at
  48h and 7d. Worth it after ~10 posts (see TOOLS.md).
- Rechecked and skipped: organicgrowth.io GTA 6 guide (11-18, generic), autoclip.dev scoring page (updated 12-04, nothing new),
  socialmediaexaminer 12-15 (carousels, Edits storage; nothing for clip pages).

Proposed experiments (Dec 25 to Jan 1):
1. Post 1/day for 7 days starting today with the new hooks, psa_furries first, then the 12-23 order. Measure median views_48h of posts 1-7
   and shares_48h per 1K views_48h vs the 5.6 bar; log day-4 views in notes.
2. Right Wing triple (days 8-10): rw_72cents, rw_riddle, rw_border as standalone numbered posts, hook "Critics call this GTA 6's best TV
   show #1/2/3". Measure follows_48h per 1K views_48h vs median of posts 1-7. If 1.5x or more, Right Wing becomes a weekly slot.
3. Pinned channel poll on every post: "Funniest GTA 6 channel: Weazel, Megamundo or Visit Leonida?" Measure comments per post and which
   channel wins after 7 posts; weight the next batch toward the winner.

## 2026-12-23: scheduled research run
Checked: GTA VI holiday event claim for 12-22, GTA VI patches, Instagram changes since 12-21, enforcement, viral TV/radio moments,
growth tactics, Trial Reels, Content Rewards campaigns, schedulers, subtitle translation tools. 13 searches. performance.csv still empty:
no Reel posted, 14 days after batch 1. Batch 1 hooks are unchanged (label hooks).
What changed for us:
- GTA VI holiday: nothing. gtaboom (12-20/21) says Rockstar Newswire has announced no holiday content for Leonida; the only seasonal
  change remains the Thanksgiving WKTT radio ad. No report that the @Cravingchaoss 12-22 "Winter Snow & Holiday Event" happened. Last
  patch is still 12-08 (fixes only, no content; techloy 12-09). Stop waiting for fresh footage: post the batches we have.
- Instagram: no change since 12-18. keywordseverywhere tracker (updated 12-19) has no newer entry. No ranking, originality or Trial
  Reels change found.
- Enforcement: nothing new. Latest Take-Two actions remain leaks, old-map videos, PC ports, AI fakes.
- Radio ads were among the most-shared launch moments: Brownie Points ("white guilt" service) and Peekhole (OnlyFans parody), posted on
  TikTok (e.g. @blau). (yahoo/Indy, 2026-11-19, no view counts). Our recording is TV only, so we have none of this.
- Campaigns: unchanged. Content Rewards page (modified 12-17): every GTA 6 campaign needs a song, a streamer (ArthurTV, TikTok, $1.50/1K)
  or a creator. None for TV clips.
- Tools: llm-subtrans (to test, see TOOLS.md). Choppity scheduler: pricing not on the page, not evaluated further; native schedulers stay.
- Rechecked and skipped (old or already logged): OMR static-meme-video hack (2022), AI-slop GTA 6 views (games.gg 2026-07-27),
  socialmediatoday aggregator expansion (2026-04-30, already in PLAYBOOK), cut.pro telenovela article (2026-11-23, already in PLAYBOOK).

Ready hooks for posts 1-7 (discovery or fact, replaces label hooks; check each against the clip before rendering; render.py draws one
112pt hook, so keep line 1 short and put the fact in the caption line 1 if it does not fit):
1. psa_furries: "GTA 6 has a TV channel that bans furries"
2. mm_cliffhanger: "Rockstar hid a 40-minute telenovela in GTA 6" (cut.pro 2026-11-23, citing Polygon)
3. hospital_iguana: "Florida iguanas really freeze and fall from trees" (general knowledge, fact bank 12-09)
4. tyrone_ai: "Inverse ranked this GTA 6's best TV show" (inverse.com 2026-12-04)
5. ad_buckme: "GTA 6's TV ads roast real apps" (assume the BuckMe ad is already posted unaltered on Shorts)
6. dr_nosedeaf: "That's J.B. Smoove voicing GTA 6's doctor" (inverse.com 2026-12-04; confirm this clip is his show first)
7. mm_seventeen: "This telenovela is inside GTA 6. In Spanish. With subs."

Proposed experiments (Dec 23-30):
1. Post 1/day for 7 days starting today with the hooks above, psa_furries first. Measure median views_48h of posts 1-7 and shares_48h
   per 1K views_48h vs the 5.6 bar; log day-4 views in notes.
2. Telenovela vs ads: posts 2 and 7 are Megamundo, the rest ads/PSAs/shows. Measure follows_48h per 1K views_48h, Megamundo vs rest.
   If Megamundo is 1.5x or more, make every third post a telenovela clip.
3. Radio source test (cheap, only if Joshua plays this week): record 20-30 min of in-game radio while driving, cut the Brownie Points or
   Peekhole ad over our own driving footage. Our own gameplay plus ad audio is closer to original than a straight TV re-up. Measure
   views_48h and reach_nonfollowers_48h vs median of posts 1-7.

## 2026-12-21: scheduled research run
Checked: Instagram changes since 12-18, GTA VI holiday content, enforcement, Virlo trend data, GTA 6 paid campaigns, competitor TV-clip
posts, share/hook data, ad-splitting tools. 12 searches. performance.csv still empty: no Reel posted, 12 days after batch 1. Batch 1
hooks in clips_batch1.json are still the label hooks flagged on 12-09 ("GTA 6 gun safety PSA", "Right Wing's riddle").
What changed for us:
- Instagram: one item since 12-18. Mosseri (Threads, 12-18): no secret banned-word list, and "link in bio" in a caption does not limit
  reach. (keywordseverywhere tracker, updated 12-19) Week of 12-10: "Captured with a camera" label and a pre-publish notice when AI is
  detected in a file (stackinfluence 12-10). Neither touches GTA footage. No ranking, originality or Trial Reels change.
- GTA VI: still no Christmas content in story mode as of 12-18; Rockstar has confirmed nothing. Snow seen so far is a mod-menu unlock of
  disabled files. An X account (@Cravingchaoss, 12-16) claims a GTA 6 "Winter Snow & Holiday Event" on 12-22. Unconfirmed, but cheap to
  check tomorrow. (ibtimes.sg 2026-12-18)
- Enforcement: nothing new. Latest Take-Two actions remain leaks, old-map videos and AI fakes.
- Trend: Virlo data to 12-20: every GTA 6 topic still steady or fading, no December video in the top 10. Top Reels remain @dyllieshorts
  19.5M and @juliantaytm 11.8M (both November).
- Competitors: YouTube Shorts already carry GTA 6 TV clips with discovery titles: "GTA 6 has its own TV, and it's unhinged", "Insane GTA 6
  in-game BuckMe Commercial", "GTA 6 commercials never fail to entertain!". View counts not readable (YouTube blocked from this
  session). The BuckMe ad is our ad_buckme: assume it is already out there unaltered, so our version needs the fact text to stand apart.
- Monetization: 31 GTA 6 campaigns open on Content Rewards as of 12-12, $0.30-$2.00 per 1K (median $1.00), ~$49.7K budget left. The three
  named are streamer clip campaigns, mostly TikTok only. The Black Friday Heist contest ended 12-09. Still nothing for TV clips.
  (contentrewards.com/blog/game-awards-2026-clipping, modified 12-15)
- Hook vs timing (weak source: ReachLab Telegram post, undated, n=1,200 Reels, regression): posting time explained 3.8% of reach
  variance, hook/first 3s 31%, save+share rate 27%. Direction matches viral.app: fix hooks before tuning post times.
- Tools: AdSlicer (no: 0 stars, no license, VHS-focused GUI). PySceneDetect/ffmpeg blackdetect not needed: render.py already snaps to
  scenes_*.json cuts.

Proposed experiments (Dec 21-28):
1. Start posting, 1/day for 7 days, hooks rewritten first: replace every label hook in the first 7 clips with a discovery or fact hook
   ("GTA 6 has a TV channel that bans furries"). Measure: median views_48h of posts 1-7 and shares per 1K views_48h vs the 5.6 bar.
2. Holiday check 12-22: boot GTA VI on 12-22 or 12-23, look for snow and tune Weazel/radio for Christmas content. If live, record 20 min
   with fetch-source.yml and post within 24h. Measure: views_48h vs median of posts 1-7.
3. "GTA 6 Ad of the Day #N" series for the 6 batch-1 commercials, same title card style, one per day on Reels and Shorts. Measure:
   follows_48h per 1K views for series posts vs the PSA/show posts; if series wins by 1.5x after 6 posts, make every ad a numbered part.

## 2026-12-18: scheduled research run
Checked: Instagram changes since 12-16, Instagram Features and episodic Reels, GTA VI holiday content, enforcement, growth data for
Reels accounts, new-clip-page tactics, campaigns, open-source schedulers. 13 searches. performance.csv still empty: no Reel posted,
9 days after batch 1.
What changed for us:
- Instagram: no ranking, originality or Reels change since 12-16 (keywordseverywhere tracker, last entry 12-09; metricool page 12-11).
- Instagram "Features" (limited test since 2026-10-26): horizontal videos up to 90 min, plus up to 8 Reels that link to the full video.
  Not for us: a full TV episode is an unaltered upload and fails the originality rule. Watch only. (fastcompany, 9to5mac 2026-10-26)
- Episodic Reels (series hub on profile) is still a test with select creators. (socialmediaexaminer 2026-07-09) Keep standalone parts.
- GTA VI: no Christmas content live as of 12-16. Rockstar's Dec 17 to Jan 6 holiday event is GTA Online only and does not mention GTA VI.
  A Christmas House exists in Key Lento (Sunset Drive) per players, not TV. (gamebrief.net 2026-12-16)
- Enforcement: nothing new. Latest Take-Two actions remain leaks, AI fakes and PC-port repos.
- Growth data (viral.app, Oct 2025 to Aug 2026, vendor, correlational):
  - 1K-10K accounts posting 7+ Reels/week grew 16.2%/month in followers vs 3.7% for under 2/week (~3,600 accounts).
  - Breakout Reels (10x account median) had 5.6 shares per 1K views vs 2.0 for below-median Reels; comments per 1K were lower
    (0.20 vs 0.46). Shares, not comments, mark a winner. 4.9% of 1.2M Reels broke out.
  - Hashtags near neutral: tagged Reels 1.05x views of untagged in the same account.
- New clip page tactics (FindClout 2026-11-20, vendor): judge after 30 posts in one format; most views land in the first 4 days, so
  check at 24h and day 4; reply to every comment in the first hour; pin a comment that asks a question or takes a side; keep text
  out of the bottom fifth of the frame.
- New-account pattern (BlackHatWorld thread, Jun to Oct 2026, forum opinion): new IG accounts often get 20-100K views around post 4-5,
  then drop to 1-5K as the test boost ends. Expect it; do not change format on that drop alone.
- Monetization: no GTA 6 or TV-clip campaign found on Content Rewards beyond the song promos logged 12-16. Nothing new.
- Tools: postr (no: 1 star, uses Instagram private API, ban risk), OpenPost (not now: AGPL, ~1.1K stars, needs our own developer
  apps like Postiz). Native free schedulers stay the plan.
- Not found: any named IG page posting GTA 6 TV clips with numbers. Virlo trend page needed approval this run, not read.

Proposed experiments (next 7 days):
1. Post now, 7 Reels in 7 days (psa_furries first, then 1/day). The 7+/week band is where small accounts grew 4x faster. Measure:
   follows per week and median views_48h of posts 1-7; record a day-4 view count in notes.
2. Pinned side-taking comment on every post (e.g. "Is this worse than real Florida laws? Yes or no"), plus first-hour replies to every
   comment. Measure: comments per post and shares per 1K views vs the 5.6/1K breakout benchmark.
3. Share prompt on alternate posts: caption line 1 "Send this to someone who..." on posts 2, 4, 6; none on 1, 3, 5, 7. Measure:
   shares_48h per 1K views_48h, prompt vs no prompt.

## 2026-12-16: scheduled research run
Checked: Instagram changes since 12-14, GTA VI Christmas content, enforcement, GTA 6 trend data, fastest-growing IG accounts,
GTA 6 campaigns, posting and subtitle tools. 12 searches. performance.csv still empty: no Reel posted, 7 days after batch 1.
What changed for us:
- Instagram: no ranking, originality or Reels change since 12-14 (metricool 12-11, postd Dec roundup, gainapp 12-03). Nothing to act on.
- GTA VI: still no Christmas TV or radio live. Only timed content so far is the Thanksgiving radio ad. (insider-gaming 2026-12-01)
- Enforcement: nothing new on gameplay or TV clips. Latest Take-Two actions remain leaks and AI fakes.
- Trend data: the launch wave is over. Virlo (read 12-16): all GTA 6 topics steady or fading on 12-15; top 10 GTA 6 videos all posted
  Nov 8-19 (top Reel @juliantaytm 11.8M); the only December entry is @playerorbgaming 3.6M on TikTok (12-10). Every week unposted
  costs more than any tactic gains. Hooks should target people who never watched the in-game TV, not launch hype.
- Clip format still scales: WASTED +1.6M and Wealth +3.5M US followers in Nov 2026, both built on short viral clips; Rockstar +1.8M.
  (netinfluencer.com) Demand signal only; these are large established pages.
- Monetization: the general GTA 6 campaigns on Content Rewards (12-12) are song promos at $0.50-$1.50/1K that need the song over
  action footage. Not usable for TV clips. Streamer campaigns need named-streamer footage.
- Tools: Upload-Post (no: free plan 10 uploads/month, no TikTok), SmartSub (no: duplicates our pipeline), opensubs (backup),
  reels-autopost-skill (not readable, outside GitHub scope). Native free schedulers stay the plan.
- Not found: any named IG page posting GTA 6 TV clips with numbers.

Proposed experiments (next 7 days):
1. Start posting now, with discovery hooks: Reel #1 psa_furries, then 1/day. Alternate hook style per post: discovery ("GTA 6 has a
   whole TV channel that bans furries") vs fact (12-09 fact bank). Measure reach_nonfollowers_48h / views_48h and avg_watch_s / length_s
   per style after 6 posts.
2. Christmas watch: if Christmas TV or radio goes live before 12-26, grab a recording with fetch-source.yml the same day and post
   within 24h. Measure views_48h vs median of all prior posts. Fresh footage is the one edge left now the launch wave has faded.
3. Cross-post each Reel to TikTok and Shorts with the native free schedulers (Meta Business Suite, TikTok web, YouTube Studio).
   Measure views_48h per platform; log in notes. Unchanged from 12-11, still not started.

## 2026-12-14: scheduled research run
Checked: Instagram changes since 12-11, GTA VI updates and Christmas content, Rockstar/Take-Two enforcement, top GTA 6 TikToks,
trending TV moments, collab mechanics, TikTok/YouTube originality rules, auto-posting tools. 13 searches. performance.csv still empty:
no Reel posted yet, 5 days after batch 1 was rendered. Every experiment below waits on the first post.
What changed for us:
- Instagram: no ranking or originality change since 12-11. Trial Reels daily cap (~20/day, unconfirmed test) does not touch us.
  Mosseri: scheduling Reels does not hurt reach. (metricool.com/instagram-news, read 2026-12-14; lindseygamble.com)
- Collab mechanics: collaborators can be added after a Reel is live, up to 5. Cheaper than pre-arranged collabs: post solo, invite
  only on winners. (skedsocial.com, updated 2026-10-09, citing IG Help)
- TikTok: For You excludes "unoriginal or reused material without anything new". So cross-posts need the same fact/joke text as IG,
  or they get no reach. YouTube's reused-content rule only affects monetization. (cut.pro 2026-10-03)
- GTA VI: still no Christmas content live. Last patch 12-08 (fixes only); gta6missions.org (reviewed 12-10) says no seasonal event
  announced. Only holiday content remains the Thanksgiving radio ad. (gameinformer 2026-12-01)
- Enforcement: nothing new on clips. Take-Two GitHub DMCAs (12-01, 12-03) are PC-port repos again. Rockstar's spoiler/cutscene policy
  coverage (maxwanted.com 2026-11-04) cites no actual takedown.
- Trending TV moment: the anti-furry PSA/"Anti-Furry Association" plus the linked fox-suit standoff is the most-covered in-game TV
  content of launch (Kotaku, Newsweek, Vice, Dexerto, PinkNews 2026-11-19; Japanese fan-art remix trend on X, automaton 2026-11-24;
  an X post calls it "the PSA that broke the internet"). No view counts found. We already have it: psa_furries, batch 1.
- TikTok launch week top 10 (tikfuel 2026-11-21): accounts with 647 to 5,946 followers hit 4.4M-15.9M with 5-38s clips; 6 of 10 are
  character moments; a 67s NPC compilation did 14.7M. No TV clip in the top 10.
- Not useful: "Megamundo Clips" on YouTube is a general facts channel, not a competitor. r/clipping search returned only vendor blogs.
- Tools: no new tool evaluated (openshorts social-posting page failed to load; postr, trypost seen in results only).

Proposed experiments (next 7 days, after posting starts):
1. Furry PSA first: post psa_furries as Reel #1 with a fact hook linking it to the mission (e.g. "This GTA 6 PSA is why the cops
   surround a guy in a fox suit"). Measure: views_48h and reach_nonfollowers_48h vs median of posts 1-7. If it is the top post,
   cut a second furry piece (hunter "shoot on sight" message if it is in the recording) within 24h.
2. Retro collab: when a Reel beats median at 48h, add 2-3 GTA 6 pages under 100k as collaborators on that live Reel via DM ask.
   Measure: acceptances out of asks, views and follows in the 48h after acceptance vs the 48h before.
3. Short vs medium on TikTok: cross-post all clips; tag each in notes as <20s or 25-45s. Measure: TikTok views_48h median per band
   after 7 posts. If <20s wins clearly, add a 10-20s TikTok cut of each clip.

## 2026-12-11: scheduled research run
Checked: Instagram changes since 12-09, GTA VI Dec update and holiday content, enforcement, GTA 6 meme/clip page tactics, telenovela
clip advice, collab data, cross-posting, theme-page campaigns, schedulers. 13 searches. performance.csv still empty (no posts yet).
What changed for us:
- Instagram: no ranking or originality change since 12-09. Only news is Instagram for TV expanding to 7 more countries (2026-12-08,
  Mosseri on Threads). Not relevant to us. (keywordseverywhere.com/news/instagram-algorithm-updates, read 2026-12-11)
- GTA VI: the 2026-12-08 patch is bug fixes only, no new TV or radio. (xboxygen.com 2026-12-08) Dataminers found disabled snow and
  "Christmas radio broadcasts" in the files; nothing live yet. (fandomwire.com 2026-12-09) If Christmas TV/radio appears before 12-25,
  record it the same day: fresh footage nobody has.
- Enforcement: nothing new on released-game clips. Latest is still DMCAs on unofficial PC ports. (respawn.outlookindia.com)
- Platform split: of the 22 top GTA 6 videos tracked by Virlo, 19 are on TikTok, 3 on IG Reels (biggest Reel 19.5M, @dyllieshorts).
  (virlo.ai/trending/gta-6-memes, read 2026-12-11) We post on Instagram only, so we leave most of the niche's views on the table.
- Telenovela: cut.pro (2026-11-23) names the cigar scene (Don Antonio punches a man, then sets him on fire with his cigar) as the
  clip that works with zero context, 20-30s, start at the punch. It is not in batch 1 or 2. Also says a plot summary in your own
  voice (~50s) ages better than a reaction. A narrated recap is also the strongest originality case we have.
- Collabs: Emplifi H1 2026 (520k posts, 3,791 profiles): accounts under 10k followers get ~5x interactions on accepted collab posts
  vs their own posts. Brand data, not gaming, but the gap is large. (emplifi.io, updated 2026-10-28)
- Theme-page campaigns (FindClout): $90-$3,000 per 1M verified views, mid ~$500; need >=40% US audience (60% safer), likes >=1% of
  views, bio-code verification, brand tag in first caption line. No GTA 6 campaign confirmed for theme pages. (findclout.com 2026-11-20)
- Decision rules worth adopting from FindClout's GTA meme guide (vendor source, no data): judge on the median of the last 10 posts;
  3 posts above median in a row = make a 4th of that shape within 24h; a format that misses median 5 times is dropped for 2 weeks.
- Pipeline: one public automation case (ashen_one, Jul 2026, 650k impressions in <30 days, 2 new accounts) schedules TikTok as drafts
  via Postiz and posts manually; auto-posting TikTok risked shadowbans in their view. Postiz evaluated in TOOLS.md: not now.
Nothing found: specific named Instagram GTA 6 TV-clip pages with numbers; still unmeasured.

Proposed experiments (week 1, on top of the 12-09 three; keep the 7-post plan):
1. Cigar scene as the first Megamundo post: find it in the recording, cut 20-30s starting at the punch, English subs plus a fact
   hook. Measure: views_48h and follows per 1K vs the other Megamundo post.
2. Cross-post every Reel to TikTok and YouTube Shorts the same day, from the same render (no IG watermark, ours is clean). Measure:
   views_48h per platform per clip, logged in notes. If TikTok wins on 4 of 7 clips, make TikTok co-primary.
3. Narrated recap: one ~50s "GTA 6 telenovela explained" post with Joshua's voiceover (or a timed text storyline if he won't record).
   Measure: avg_watch_s / length_s and follows_48h vs subbed clips; check Account Status day 7. This is our originality insurance.
Collab (after first post that beats median): DM 5 GTA 6 pages under 100k offering a Collab post; log acceptance and reach.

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

Proposed experiments (first 7 posts: 4 + 2 + 1; small samples, so treat results as direction, not proof):
1. Fact hook vs "devs knew" hook: 2 ads/PSAs each, similar length. Measure avg_watch_s / length_s and
   reach_nonfollowers_48h. Keep the style that wins on both. Every post must pass the remove-our-text test.
2. Telenovela series: "I paused GTA 6 for a soap opera, Ep 1 and 2", 2 posts. Measure follows_48h per 1K views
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
