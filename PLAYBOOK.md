# Playbook v1.1 (2026-12-07)

Tags: [verified] = official source, [consensus] = repeated across clipper guides, [hypothesis] = untested idea.
Our own numbers override everything here once we have them.

## Account setup
- Fresh account, new Gmail not linked to other IG accounts. Do not buy an account: against Instagram ToS,
  common scams (locked accounts), bought followers don't engage with GTA content. [consensus]
- Switch to Creator account on day 1 (needed for scheduling and API). [consensus]
- Joshua is in Toronto: already a Tier-1 IP. No VPN/proxy/region tricks needed. [verified: location]
- Warmup before first post: ~3 days, ~1h/day watching GTA 6 Reels only; like ~every 2nd, save ~every 5th,
  follow ~5 accounts total; watch to completion. Liking everything looks as fake as liking nothing. [consensus]
  Sources: cliptai.com/blog/instagram-warming-up, clippa.net/blog/account-warmup-guide
- Ramp: 1 Reel/day week 1, then 2-3/day. New accounts that post/follow heavily on day 1 get limited. [consensus]
- Reels can take 7-30 days to start getting reach on a new account. Don't judge before day 30. [consensus]

## Originality (the biggest reach risk)
- Since Apr 2026, accounts that mostly repost others' content are ineligible for recommendations
  (Explore, Reels feed). Materially edited content counts as original; watermarks, borders, credits do not.
  Eligibility returns when most posts in a 30-day window are original. [verified]
  Sources: creators.instagram.com/blog/rewarding-original-creators-on-instagram, techcrunch 2026-04-30
- Therefore every clip gets material edits: on-screen hook text, burned captions, tight re-cuts,
  English subs on Megamundo, and compilation/ranking formats. [hypothesis: enough to stay eligible]
- Check Account Status in the IG app weekly for recommendation-eligibility flags.
- Content Protection (launched 2026-11-17): enrolled creators get fingerprint matches on uploads identical to
  theirs and can track, hide, or force a credit link. Identical GTA TV footage is posted by many accounts, so never
  upload an unaltered segment. [verified: tool exists] Source: tubefilter.com 2026-11-17
- Make the transformation visual, not only text on top: 9:16 reframe/zoom, re-cut timing, burned captions, hook
  text. Goal: our file is not "identical" to anyone's. [hypothesis: avoids matches]
- AI label rule (2026-12-02): unlabeled realistic AI content loses recommendations; repeat offenders lose it
  profile-wide. Stylized content and minor AI edits exempt. GTA footage and auto-captions need no label; label any
  realistic AI-generated visual or voice. [verified] Source: techcrunch.com 2026-12-02

## Rights / enforcement (accepted risk, monitor only)
- Rockstar policy (last updated 2025-01-10) names in-game TV/comedy shown in isolation as takedown content.
  Takedown = removal; repeated removals can restrict the account. [verified]
- Identical footage is posted by many accounts; mass claims hit GTA 6 creators in launch weeks. [reported]
- As of 2026-12-07 no report of Take-Two/Rockstar targeting released-game TV clips. Its Aug 2026 DMCA subpoenas
  (Discord, X, YouTube, Microsoft) were about pre-release leaks; Meta not named. Source: torrentfreak 2026-08-23

## Content
- Joshua's ranking (2026-12-09): Megamundo telenovela and the commercials/PSAs are the strongest material. Prioritize them in every batch. [owner input]
- Megamundo needs accurate Spanish (large-v3, language=es, transcribe-ranges.yml) plus hand-written English subs that keep the melodrama; machine-literal translation kills the jokes. [verified in batch 2]
- Source pool: 3 channels (Weazel, Megamundo, Visit Leonida); episodes 6-8 min; ads are self-contained
  15-60s units. Macca & Friends is the flagship cartoon. Megamundo telenovelas parody Pasion de Gavilanes
  and Betty la fea (Spanish; English subs add value). [reported]
- Full lineup: Weazel = Weazel News, Macca & Friends, Right Wing (superhero satire), Barnyard Blue (animal cops),
  The Johnsons (family sitcom), The Tyrone Show (live-action sitcom). Megamundo = El Destino Extiende Sus Alas
  (telenovela), Where Does It Hurt? (medical comedy). Visit Leonida = state PSAs, tourism/business infomercials.
  [reported] Source: gfinityesports.com 2026-11-25
- The Tyrone Show trended on X for its full sitcom episodes: priority show if it is in our recording. [reported]
- Format ideas to test: single punchline clip, "every X ranked" compilation, part 1/part 2 series,
  subtitled telenovela drama moments, ad of the day. [hypothesis]
- Hook in first second; punchline setup must not need prior context. [consensus]
- Length 20-45s; under 15s loops but converts poorly; past 60s completion drops. Cut on the reaction so it loops.
  [consensus] Source: autoclip.dev FAQ, updated 2026-11-20
- Same niche only: every post GTA 6. [consensus]

## Posting mechanics
- Max 5 hashtags per post (cap since 2025-12-18). [verified] Source: keywordseverywhere IG change tracker
- ~45% of recommended Reels are under a day old (Meta Q3 call 2026-10-21): steady daily posting, no batch dumps.
  [verified]
- 2-3/day after ramp, spaced several hours apart; test 6-9pm local first. [consensus] Source: autoclip.dev 2026-11-20
- Instagram API: Creator/Business account, 50 API posts per rolling 24h (irrelevant at our volume). [verified]
- Plan: batch of clips + captions, scheduled via Meta Business Suite or Graph API. [plan]

## Open questions to research
- Best Reel length for comedy clips in this niche (consensus says 20-45s; confirm with our data).
- Does a reframed/edited clip still trigger Content Protection matches? Watch for "credit required"/hidden notices.
- What GTA 6 TV pages already exist on IG and which formats they get views with.
- Does trending audio help on clips with original dialogue? (probably keep original audio)
