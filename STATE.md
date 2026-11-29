# arcroad — STATE

> **21 Nov 2026 22:19 IST — landmark photos LIVE 7c0a579a (rollback bcff9293):** 3 blurred landmark photos added to /field/ (S11 U-turn sign, S11 turning through the gap, S12 median blocks); 5 photos total. Rule: every scored place gets 2-3 blurred landmark photos from that day's review. 21 Nov photos: 485 reviewed (Sheet tab "Photos 21 Nov"); leads: S01 possible unmapped U-turn ~600 m (IMG_8679-8681), S14 signal junction at the stop.

> **21 Nov 2026 18:35 IST — S11 B→A LIVE bcff9293 (rollback 87da6026; Rohit confirmed turnaround at Allwyn X Road public junction):** loop rule, 325.2 m in 73 s vs model 347.4 m, MATCH; loop closes on last fix of a file, scored on the joined day track as always. Headline 7 of 10 strict, 10 of 10 lenient, 8 days. S11 A→B still not driven cleanly (several attempts just outside the 10 m reach). Fuel-station forecourt shortcut near S11 (~57 m) logged as an observation, not scored. Crashfree draft still says 6 of 9; arcroad-open needs a refresh.

> **21 Nov 2026 01:17 IST — Art 1q pixel batch 2 LIVE 87da6026 (rollback 87ca04ce):** measured fixes from the night pixel pass (report: ~/arcroad-nights/pixel-kit/REPORT-2026-11-21.md): AA contrast on cost faint text (#767F8A), drive accent (#BE511D) and the proof notice (opacity removed; finenote.py fixed in ~/Sites/_proof); <main> on home and cost; drive fix chips use aria-selected only; /data/ CLS 0.18 -> 0; CSP hashes rebuilt. Open decisions: cost CLS 0.30 (render baselines at build), hairline token, jury gradients flat, drive intermittent CLS, home LCP 2.6-2.9 s.

> **21 Nov 2026 00:50 IST — Art 1q pixel batch 1 LIVE 87ca04ce (rollback 960c9a7b):** variant B chosen by Claude on Rohit's delegation (previews pixel-a / pixel-b). OKLCH twins for every :root hex token behind @supports (identical render), global -webkit/-moz font smoothing removed, 3D HUD text off-white, hero dots fade on an opacity layer, glare meter follows the finger, field photos 640w + srcset; builders updated; kit at ~/arcroad-nights/pixel-kit/pixel_kit.py (idempotent). Art 1q exception: hover colour fades of 200 ms or less allowed. Next: measured pixel pass (Lighthouse, DPR 1-3, banding) in daylight.

> **21 Nov 2026 00:30 IST — S13 published — LIVE 960c9a7b (Rohit's go 21 Nov 00:03; rollback 73413b49, earlier a3868830):** 20 Nov evening drive scored under the fixed rules: S13 A→B MATCH by the loop rule (940 m in 383 s vs model 976.1 m); S11 A→B and S12 B→A POOR_TRACK (23 s gap), not counted. Headline now 6 of 9 strict, 9 of 9 counting the three post-hoc; 7 places, 7 days. data/field/2026-11-20-results.json; field builder keeps its build mark and renders day photos (2 S13 photos, plates/faces/phone numbers blurred, dashboard cropped, no EXIF); cost baselines rebuilt (9 passes, 7 places); test_drive_places ignores rejected later passes. Open: S11 A→B re-drive; S15 P56 median-end sign check; home findings band shows the lenient 9/9 (label now names the strict 6 of 9).

> **18 Nov 2026 — Mozilla R1 (branch mozilla-r1, not live; Rohit's go needed):** headline uses the strict count everywhere (5 of 8 under rules fixed before the drives; 8 of 8 only counting S08 B→A, S10 A→B, S12 A→B), from the field builder; 8 meta descriptions cut to 155 characters or fewer; new /terms/ and /privacy/ pages (privacy facts checked against the code: no cookies, no storage, no analytics) linked from every footer via site_nav.py and in the sitemap; tests/test_mozilla_r1.py. Next (R2, after the jury show 28 Nov): minified scripts with comments stripped and CSP hashes rebuilt. Open: S11 A→B listed as matched (2.17 km vs 1.84 km) while the ledger wants a re-drive.

> **5 Nov 2026 evening — main 12398bd** (site deploy pending Rohit: #83-#85; last live 533e4331, rollback 0933833c). Today: #79 agent caveat, #80 repeat-rule honesty fix, #81/#82 research runner (shapely; quick jobs first, openings last; polls to 12:30 IST; retry dropped places; WorldPop full-download fallback; container 1acc3d67, rollback 054c03ae; MAPILLARY_TOKEN and ANTHROPIC_API_KEY set), #83/#84 home "What you can do" (purpose line, three moments, short/long-term fixes, details behind +), #85 reuse terms on every page + /reuse/, no framing (_headers), AI-training crawlers disallowed; copy/right-click deliberately not blocked (test). **4 Nov night results (internal):** routercheck model error 6.1% vs OSRM 7.4%, Valhalla 14.3% on 9 driven directions, no method change; both routers longer nowhere; worth driving S11 A→B (both routers ~16% longer) and S19 (highest crowding proxy, internal only); hotspots NOT REPORTABLE (WorldPop did not run); openings INCONCLUSIVE; mapwatch re-check S04, S06, S11, S13. **Next:** read 5 Nov night (all seven jobs), Bengaluru candidate preview on its own URL for Rohit's review before any outreach; Anmol Garg draft to Gmail drafts only after that; Rohit: Cloudflare "block AI bots" + hotlink protection toggles, 1 Nov GPX.

> **5 Nov 2026 — honesty fix (PR, this change; Rohit's yes 09:46 IST):** from the 5 Nov devil's-advocate review. (1) **Repeat rule:** R now needs a pass in the *same* direction (docs/PREREG-repeat-rule.md, declared method change re-applied to every drive): S12 A→B and B→A go back to S, candidate; nothing else changes; 9 of 9 unchanged. (2) /drive/ J-turn text gets the US-results caveat (test extended to the 2D page). (3) remote.py: any photo sorted "gap visible" puts the place on a dispute_list for a person, whatever the routers say (PREREG-remote amended before any photo was sorted). Agent PR #79 merged (US-results caveat on /drive/3d/).

> **5 Nov 2026 — agent: US-results caveat on the J-turn card (PR, this change):** the /drive/3d/ "Signal-free U-turn" guidance now says the FHWA Missouri figures (35% fewer crashes, 54% fewer injury crashes) are US results, not an expected result for Hyderabad or this place (devil's-advocate review 4 Nov, overclaim watch; rule 3). No number changed. New test tests/test_fix_cards_foreign_results.py fails if any fix-card text quotes a percentage without that caveat. Still open from the same review: post-hoc split of the 9 of 9 headline, the 65 h figure's stop check, fuel-figure unification (all need Rohit's yes).

> **4 Nov 2026 22:25 IST — LIVE deeec571** (main 275621b; rollback c561ac7b, earlier ba53c16c; frozen pre-4-Nov copy at baseline.arcroad-org.pages.dev from 8892827). **Drive it v3 live (#77):** web/drive/index.html is the 2D map view (all six driven places, light/dark, site nav themed to match; driven figures refresh from places.json, typed fallbacks tested by test_drive_places.py). The 3D ride moved to web/drive/3d/ (assets stay in web/drive/vendor and media); old /drive/ links with dive, fix or q forward there; "Open in 3D" shows only for S18 and S12. **4 Nov evening drive (#76):** S12 B→A 919.9 m / 338 s vs model 981.3 m, MATCH, scored under rules fixed before the drive; S12 now has passes on two days (labelled corroborated that night; reversed 5 Nov, see above). Passed along the road only: S01, S03, S04, S06, S11, S14, S15. Site reads 9 of 9, 6 places, 4 days. **Open:** Rohit sets MAPILLARY_TOKEN and ANTHROPIC_API_KEY, then redeploys the research runner (5 Nov morning, after the night run); 1 Nov GPX for the loop-rule re-check; fuel-figure unification still needs Rohit's yes.

> **3 Nov 2026 — wrong-way riding (PR, this change):** evidence page gains three sources for the "Wrong-side driving" lesson (Mohanty & Bhushan 2026: most wrong-way movements at Indian crash sites intentional, mostly 2W/3W, to save distance; young riders: a far U-turn makes it feel easier; MoRTH series: wrong-side deaths 8,764 → 9,432, 2018–2023) and states arcroad never counts it per place or links a crash to a road feature. /drive/ gets a short "The shortcut against traffic" section linking there. Draft docs/METHOD-street-counts.md (not live): two-counter volunteer tallies of wrong-way vehicles and people crossing on foot, with a pre-registered place-vs-control comparison; the only route by which foot-overbridge/underpass options could ever appear.

> **3 Nov 2026 — Dive into 3D + signal-free fix (PR, this change):** /drive/ gets a **Dive into 3D** button (full screen via the Fullscreen API with a full-window CSS fallback for iPhone; drag to look around in any view, eases back to the road after 2.5 s; Exit 3D button and Esc), deep links from the home films (?dive=1 pulses the button and scrolls to the stage — the browser needs a tap to go full screen; ?place=S12; ?fix=auto opens the fixes on Auto; ?light=night|day), and a fifth fix, **A signal-free U-turn with a bay** (U-turn-only opening ~300 m away with a loon; US J-turn / RCUT, FHWA proven safety countermeasure, Missouri study −35% crashes, −54% injury crashes, FHWA-HRT-17-082; notes IRC:62 keeps openings to intersections). Home teaser link reads "Dive into 3D →" and each film opens its matching scene. Pedestrian FOB/underpass options declined for now (AGENTS.md: nothing about walking) pending a measured crossing-count method.

> **3 Nov 2026 — home films (PR, this change):** the home teaser plays six films, never the same twice in a row, starting on a random one each visit; nothing is stored (test_home_films.py checks no storage APIs, all five sizes and a poster per film, every file under the Pages 25 MiB limit). Films (tools/films/, rendered offline frame by frame at 3840×2160, encoded 480/720/1080/1440/2160 by encode.sh): **drive** (the /drive/ scene, re-rendered at 4K), **night** (S12, 1.95 km to cross 17 m, after dark as driven 2 Nov; drawn level), **orbit** (dot globe from Natural Earth land via world-atlas, 29 cities, down to S18), **thread** (the S18 a→b route drawn as one line of light, 0 → 1,580 m, then 13 m), **blueprint** (nearer U-turn 410 m, signal 27 m, underpass 230 m: lengths measured on the same drawing as /drive/, "illustration, not a design"), **timelapse** (one day on S18, then a year of crossing: 818 km, 65 h, ₹1,901 two-wheeler fuel, same inputs as ticker.js). Every on-screen number is measured or derived (sources in films.js header). Teaser widened to the 1,068 px content column; size picked from box width × screen density, one step sharper on a fast link, smallest on slow links, none under reduced motion or data saver; per-film caption and link (orbit → globe, blueprint → /drive/#fix, timelapse → cost). Old preview-*.mp4 removed. 67 MB of media in the repo.

> **3 Nov 2026 — v0.5 drive modes (PR, this change):** LIVE 92c212be (v0.4 solutions, deployed 10:53 IST); rollback 8e42686c. /drive/ gets: a **place picker** (driven, matched passes only: S18 both ways, S12 north→south after dark; the other 22 Hyderabad places listed disabled as "not driven yet" with a Volunteer link; page text, pins, result card, facts and method notes follow the place; S12 notes that it is drawn level though the real road is a flyover; its other direction says "not driven yet", no modelled figure); **Day / Night** (same road and clock; sodium lamps with road pools, lit windows, head and tail lights as one point cloud each, own headlight beam; S12 opens at night because it was driven at night); **High-beam glare** (night, driver's view: veil from the CIE 146:2002 young-eye term Lveil = 10·E/θ², two 30,000 cd lamps, same equation as /roads/glare/, labelled an illustration); **fixes play by themselves** in random order every 9 s when opened from "What could fix this" (an Auto toggle in the tabs; choosing an option or moving the slider stops it; the cards below still open one option). Bug fixed on the way: the Back and Auto buttons in the option tabs also fired the option handler (SOL.k = null, a console error). New test tests/test_drive_places.py ties every offered pass to data/field/*-results.json.

> **3 Nov 2026 00:21 IST — v0.2 LIVE.** Production e8466501 (main e0318b5, PR #48). Rollback: ee5f8a1f (street search). Preview 0b3de616 checked by Rohit on his phone. In it: write to the people responsible (officials directory, hi/te drafts), glare drive, report-a-change form, headline tied to driven place S18 with its selection rule, per-direction calculator links, declared scorer change (S12 counted, disclosed). Not yet on the site: S12 as a 4th driven place (needs the field page rebuild).

> **3 Nov 2026 10:30 IST — LIVE 8e42686c** (S12 fourth place); rollback 0cae9efd. **v0.4 solutions (this change):** /drive/ gets "What could fix this": the same 3D street switches to a dark blueprint view and transforms per option. 1 a nearer U-turn opening with a live slider (detour = the route length on the drawing), 2 a signal-controlled opening at the place (signal heads cycling), 3 a U-turn underpass (x-ray road, ghost box and ramps, route dips under), 4 why not a gap everywhere (pulsing conflict rings). Every option: guidance citation (IRC:62, IRC:93, IRC:SP:87; IIT course text for 500 m; directional-opening crash research abroad), one-line trade-off, "illustration, not a design", road owner named, link to the letter kit. Opening the median is now rebuildable (buildMedian(gaps)); route(L) lane-change length scales for short U-turns. Sources still to read in full before any figure moves from the drawing into a claim.

> **3 Nov 2026 10:15 IST — LIVE 0cae9efd** (nav v2, help, HD preview; main 10022c2); rollback 94e5b02d. **S12 (this change):** 2 Nov night GPX (from Rohit's phone, kept private, not in git) scored with the amended pairing rule: S12 A→B 1,951 m in 245 s vs model 2,028.9 m (places.json; the 2,031.1 in the field-day sample CSV was a different export) = MATCH, level 1, candidate; S06 A→B 10.8 m < 36.9 m straight = REJECTED (pair runs along NH-65, geometry review open). data/field/2026-11-02-results.json; field page now combines all days with a Date column and states the post-hoc rule in its lead; globe shows each place's own drive date and S12's note; home counts 4 places / 6 of 6. Open: Cloudflare Email Address Obfuscation is on for arcroad.org (Rohit to switch off).

> **3 Nov 2026 — nav v2 + help (PR, this change):** one menu built by tools/site_nav.py on every page (the field builder imports it): arcroad · Drive it · Findings ▾ · Your cost ▾ · Take part ▾ · Help, sub-pages with one-line descriptions; desktop panel on hover/focus/click (no dimming), phones slide sub-links into the same row; Escape and outside click close. New /help/ page (contact, corrections, report, accessibility, privacy facts checked against the code). hello@arcroad.org live (Cloudflare Email Routing, 3 Nov) and on the home page. Razorpay "Support arcroad" button built but OFF (SUPPORT_URL = None) until the payment page exists and Razorpay confirms in writing that optional support for a free information site is allowed; overrides the 16 Nov rule for arcroad by Rohit's choice (Web Analytics is off here, so that rule had no data for arcroad).

> **3 Nov 2026 09:48 IST — LIVE 94e5b02d** (main 133db33, PR #53, yearly S18 cost on the home page); rollback dacd9533.

> **3 Nov 2026 09:45 IST — v0.3 polish LIVE** (production dacd9533, main b9a425a, PR #52; rollback 3f46de04). **Ticker (this change):** supersedes branch v03-ticker. Shipped as a static "a year at this rate" figure, not a running counter "since 1 January": nobody has measured how long the crossing has been closed, and a running cost counter sits close to the Art 1c red line on counters. Fuel figures now match the cost calculator (50 / 16 km a litre). Open: the kit and globe still use 45 / 15 km a litre, so the site carries two fuel-economy sets; unify as a declared method change (needs Rohit's yes).

> **3 Nov 2026 — v0.3 polish (PR, this change):** one nav on every page (home link on the globe, cost, access and act; current page marked); home-page drive preview (self-rendered 11 s loop, 0.9 MB, poster first, plays only when visible, never under reduced motion or data saver); tighter copy on the home and drive intros (no fact or caveat removed); Google Fonts replaced by self-hosted Inter and JetBrains Mono (OFL), so the site makes no third-party font requests. Still waiting on inputs: S12 4th-place field rebuild (needs the public-safe pass summary from the iMac), S06/S11 pairing geometry and map-lag list (model data), ticker (Rohit's go), hello@arcroad.org (Rohit sets up routing).

> **3 Nov 2026 09:30 IST — /drive/ LIVE.** Production 3f46de04 (main 07d17de, PR #50). Rollback: e8466501 (v0.2). /drive/ added: immersive 3D ride of the S18 detour (both directions), distances and clock from data/field/2026-11-01-results.json, road drawn straight at driven length (OSM geometry is a v1.1 swap), made-up traffic matched to each pass's average speed, no walking claim. Open check (rule 4): the S18 b→a 692 s pass needs the personal-stop check before more is built on it.

Read this first; it replaces reconstructing status from the history. Update it in
the same commit as any change that makes it wrong. Longer history and decisions
live in the ledger (Drive: Anthropic / Hyderabad Mobility Atlas, Doc 03).

Last updated: 1 Nov 2026.

## Where things stand

- **Site:** arcroad.org on Cloudflare. Nothing modelled is published as a
  finding: every Detour Index value is a **candidate** until the drive below.
- **Hyderabad model:** the 25 Oct extract (v08 export) is the current model.
- **Multi-city:** all 29 cities (21 state/UT capitals, 8 hill capitals
  excluded with reasons) collected green with detour on 28 Oct, run
  40637057361 (`multicity.yml`), wall 40 min at 4 in parallel. Raised to 6 in
  parallel (PR #11); go to 8 only after a green run at 6.

## The one blocker: Phase 2b, ground truth

Nothing publishes until a driven track confirms or refutes the model. Field
Day 1 (west corridor, 26 stops: 2 photo targets + 24 crossings, seed 20261031)
is planned for the week of 28 Oct.

- Stops: `data/field/field_day_1_stops.json`.
- Scoring: `pipeline/groundtruth.py`, run with `tools/score_drive.py`.
- The gate (MATCH / SHORTER / LONGER / BETWEEN / NOT_DRIVEN / POOR_TRACK) and
  its hypothesis vs competing explanation are written in the module docstring,
  **before** any drive was scored. Do not change them after seeing results.
- Raw GPX never enters this repo (`.gitignore`); only per-stop numbers leave
  the scoring step.
- Still needed before scoring: the model's A -> B `network_m` for each stop,
  exported from v08 as `id,network_m` and kept off the field page.

## Remote verification, 31 Oct to 1 Nov 2026 (notebook v02, results in Drive)

- 96 checks (24 flagged stops + 24 generated controls, both directions).
- Public OSM traces: no passes anywhere. Microsoft imagery and Overture: failed to load
  (notebook bugs; Overture geometry must be read back with `ST_AsWKB`).
- Mapillary: 25 "SHORTER" passes, all physically impossible (3-21 m "driven" against
  13-58 m straight). Cause **B-15**: `find_pass` took "nearer to B" for "at B", so a car
  on one carriageway, with A and B offset along the road, made a false pass. Fixed: a
  pass must come within `END_REACH_M` (10 m) of both points, and callers can veto a side
  with `accept` (the notebook checks the sample sits on side B's carriageway in the
  graph). Added after seeing the run, as a bug fix that can only remove passes.
- Net: zero independent confirmations. Every value stays a **candidate**.
- Rohit is driving 8 stops (S04, S01, S24, S23, S11, S12, S18, S16) on 1 Nov; those
  drives also measure how often the fixed remote check agrees with a real drive.

## Next, in order

1. Score Field Day 1 when the track arrives; publish nothing until the
   results are reviewed against the gate.
2. NH-65 Vijayawada baseline capture: the pre-works state disappears when
   works start in January.
3. B-08: the v1.1 street-level probe slices `TARGETS[:5]` and skips the
   controls. Move the probe logic into `pipeline/` with a test (the notebook
   is presentation only), then fix.
4. Mapillary probe: the query returned zero even for London; retry with the
   `Authorization: OAuth` header.
5. Performance budget and viewport/a11y checks in CI.
6. Next multi-city run at 6 in parallel; record its wall time here.

## Decisions (Claude API features, 28 Oct 2026)

Recorded in "arcroad × Claude API" (Claude Docs). Claude handles language
only; every measured number stays in code.

- Retention: the visitor chooses 3, 12 or 24 months (12 pre-selected); never
  beyond 24; the delete code works at any time.
- Display: a point's total shows from 5 answers; breakdowns and themes from 10.
- Language: the visitor picks; English and Telugu first, each city's language
  added at that city's launch after a fluent reader checks the templates.
- Spending: one shared USD 100/month across Rohit's projects, funded by the
  Max plan's monthly API credit (auto-reload off, so requests stop at zero);
  each project's Worker cap sits inside it.

## Build backlog from the 1 Nov 2026 field day (Rohit approved "add them to the build")
1. Ground-truth lock: every driven spot becomes a fixed CI fixture (MATCH/SHORTER/LONGER + driven distance); a model change that flips one fails the build.
2. Evidence: driven spots shown as level 1 "Driven by arcroad" with date; model-vs-driven gap used to correct similar spots, labelled as estimate.
3. Commute campaign: scheduled morning message (Mon-Fri 07:47 IST) batches 4 spots per leg; D1-D2 cover the remaining 16 of 24; later batches added as "QUEUE D<n>" lines in Drive doc "arcroad commute drives", including no-detour control spots (rule 5).
4. Potholes: 100 Hz accelerometer + GPS -> speed-normalised vertical-jolt events; pothole vs speed-breaker classifier; candidate until a second pass or photo; routed to the road owner (NHAI / ORR operator / corporation).
5. Immersive detour ride (v1 shipped 3 Nov 2026 at /drive/, S18 instead of S01 because S01 did not pass the 10 m gate; the end card drops "walk across" per the never-claim rule): driver's-eye 3D replay of a real drive (GPS path + timing + bumps), procedural original vehicles (trucks, buses, autos, two-wheelers), road rebuilt from photos as reference only (no faces/plates/brands shown); end card with distance, time, fuel vs "walk across in 15 s"; first prototype S01 Patancheru.
6. Photo pipeline: EXIF (time, GPS, heading, altitude) read in place on the iMac; originals private; web copies ~200 KB with faces/plates blurred and metadata stripped.
7. Colab: read secrets in the first cell while Rohit is present (v04 Mapillary step timed out on a locked screen).
8. Claude's own ideas: proposed 2 Nov 2026 after the first commute recording; Rohit approved "all that is necessary" (Claude's call). Order, after v0.2 goes live:
   a. Drop-and-forget drive uploads (smaller Sensor Logger export: Location, Barometer, Accelerometer, Gravity, Gyroscope; processed on the iMac; one short message afterwards).
   b. NH-65 before/after: commute drives are the baseline before the January works (time-limited).
   c. Measured time cost per stretch and time of day (feeds the cost calculator; Patancheru crawl 2 Nov: ~300 m in 4 min).
   d. Detour minutes on driven places (queues included), beside the model distance.
   e. Wait-time map: stops over 15 s split into signal waits and jams.
   f. Waterlogging watch: barometer low points (2 Nov: a ~13 m dip on the Isnapur-Patancheru stretch) + dated rain reports.
   g. Road roughness map once the phone is mounted; feeds the letters.
   h. Private weekly commute card (later, shareable pattern once volunteers join).
9. Further ideas, all approved by Rohit 2 Nov 2026 (19:06 IST), after items 8a-8h:
   a. Places near schools (OSM schools within 500 m of a long-detour place; the letter says so).
   b. Bus stops with no way across (facing stops on a divided road, no crossing between them).
   c. Ambulance minutes (detour as extra minutes to the nearest hospital; reuses the hospital module).
   d. Letters-sent count (opt-in, anonymous) and a 30-day no-reply prompt to the RTI request.
   e. One-page constituency report per MLA seat (places, detours, cost, letters sent).
   f. "Report a dark streetlight" (reuses /report/; pairs with the glare experience).
   g. Embeddable place card for journalists (always shows date and evidence level).
   Drive 2 Nov 2026 17:48-18:45 IST Isnapur -> Hafeezpet, 20.4 km, avg ~21 km/h; no crossings driven (pass-by only at S01, S04, S06, S11, S12); S11 needs a deliberate U-turn check; motion sensors unusable (phone handled); scorer pass-by fix 6a3199a.

## Field day 1 lessons (1 Nov 2026; detail in the private field report, not in git)

- **Confirmed passes:** T2 (both directions), S16, S18 (both directions), S23, S24.
- **Not confirmed under the fixed rule:** S01 and S04. The B side was reached within 15 m, but the rule is 10 m. This is kept as is; the threshold is not changed.
- **Not recorded:** S11 and S12. Both apps stopped at 18:19 and restarted at 19:36.
- **Road class:** S23 and S24 are on the ORR mainline (access-controlled). Their detours go via an interchange by design. Tag road class before scoring, and never present access-controlled detours as civic failures.
- **Surface:** the repeat-confirmed rough stretch is on NH-65 Isnapur–Chitkul (about 2 km, 3 passes). It needs photos and a pass with the phone mounted. A phone handheld for photos inflates jolts.
- **Behaviour:** a hard-brake hotspot near the NH-65 Muthangi U-turn repeats across 31 Oct and 1 Nov (3 passes). It is the first behaviour candidate confirmed by repeat passes.
- **Fieldkit fixes to make, with tests:**
  - photo EXIF fallback when exiftool is missing;
  - try both pass directions and keep every pass;
  - one primary GPS source with gap fill only (two interleaved sources make false brakes);
  - swerve v2 with smoothing and event spacing, declared as a method change; the 1 Nov swerves are not used;
  - flag passes that contain a personal stop;
  - tag road class.
- **Next drives:**
  - mount the phone;
  - Sensor Logger at 50 Hz, with the camera, orientation, magnetometer and uncalibrated sensors off;
  - a fresh GPX file per day;
  - use the annotation tap for potholes and barricades.

## Field day 1 published (2 Nov 2026)

- **Scoring:** `pipeline/fieldscore.py` (tests in `tests/test_fieldscore.py`) scores public-safe pass summaries with the unchanged groundtruth thresholds, evidence levels and triangulation kinds.
- **Results:** `data/field/2026-11-01-results.json`.
- **Public page:** `web/field/` (built by `tools/build_field_page.py`).
- **Globe:** `web/globe/` is now in the repo, with the driven places marked.
- **What the drive showed:**
  - 5 of 5 comparable directions matched the model: S16 B→A, S18 both directions, S24 both directions. That is 3 places at evidence level 1.
  - S18 B→A is corroborated (S+P). Every other drive so far is a single kind (candidate) until repeated.
- **Gate:** the AGENTS.md gate ("no absolute value until a modelled route is checked against a driven one") is now met for the model as a whole. Candidate values may be shown labelled as candidates, per docs/METHOD-evidence.md.
- **Still open:**
  - tag road class (S23 and S24 are ORR mainline);
  - repeat passes on other days;
  - the site is still noindex until the home page copy moves off "staging".

- **Notebook v05** (2 Nov 2026): notebooks/arcroad_Verify_Remote_v05.ipynb. Changes from v04:
  - secrets are read in cell 1;
  - Mapillary sanity rules: reject passes shorter than the straight line or with no heading reversal, and cap the match radius at half the A–B gap;
  - Mapillary U-turn signs (Evidence E) and OSM turn restrictions (F) added;
  - own drives read in from data/field;
  - road class per place;
  - KartaView stub, off by default.
  - Run 2 Nov 2026 as v05.1 (results 09:17Z), scored in data/verify/2026-11-02-v05_1/SCORE.md: controls 46/48 clean (C01 placement), all 5 driven directions MATCH, S03 and S20 show no meaningful detour, outside evidence empty this run.
- **Street search** (2 Nov 2026): web/search.js + web/search.css on the home page and the globe list; road and area names from OpenStreetMap via tools/road_names.py (run on any machine with internet; writes web/globe/data/road_names.json); results link to the globe (?spot=) and the cost calculator (prefilled km, and minutes for driven places); no match points to Volunteer.
- **v0.2 "Write to the people responsible"** (2 Nov 2026, branch v02-write, preview only): letter, email (To: owning office, CC: regional head, traffic police, MLA, MP), WhatsApp/X share, draft Hindi/Telugu, /report/ page. Officials directory data/officials/2026-11-02.json (official sources only, each dated; built by tools/build_kit_data.py into web/kit/pairs.js; entries named on official pages without a mailbox are named, not addressed). Facts: GHMC split 11 Feb 2026 (GO 55) into GHMC, Cyberabad MC (Serilingampally, Kukatpally, Quthbullapur zones; commissioner G. Srijana) and Malkajgiri MC. Gaps: 5 places without assembly/Lok Sabha (S07, S17, S18, S19, S23), NH65 owner unconfirmed, no CMC/NHAI mailbox, no RTI officers, no corporators. Network from the cloud blocked several official sites; re-check from the iMac.


## 3 Nov 2026 — share cards and logged-crash evidence
- Every page now has Open Graph and Twitter tags pointing at a 1200×630 card in `web/og/` (7 cards, rendered by `tools/og/make_og.py` from the films). Links shared on WhatsApp, LinkedIn and X now show a thumbnail.
- `/evidence/#logged`: official Hyderabad and Cyberabad crash totals (MoRTH 2023 city tables; Cyberabad 2025 annual report and Q1 2026 figures as reported). City-wide totals only; no place attribution.

## 3 Nov 2026 — phone interface pass (all mobile browsers)
- /drive/: phone layout with a taller stage, a two-row dash (Fixes · Above · Skip / Dive · Drive) that fits 320 px, intro card clamped to two lines (tap to expand), slimmer progress rail, wider intro orbit in portrait so both pins are in frame, touch wording in Dive.
- Device tier like 13point8: starting resolution from screen, density and memory (`?q=low` forces low), then frame time steps it down or up by 0.25 between 1 and the cap.
- /report/: form no longer wider than the screen (was 480 px on a 320 px phone).
- /globe/: place and city buttons are 40 px tall on touch screens.
- Nav: fades at the right edge while there is more to scroll.

## 3 Nov 2026 — hotspots job in the research runner
- New nightly job `hotspots` (research/runner/app/hotspots.py, docs/PREREG-hotspots.md): crossing-pressure proxies from GHSL residents (WorldPop cross-check), OSM daytime destinations and main-road supply; per place and on a 500 m city grid. Two pre-registered gates (triangulation ρ ≥ 0.70; composite must differ from population-only). Output to R2 `nights/<date>/hotspots.json`, not published.
- Dockerfile now installs rasterio (the bengaluru job also needed it for GHSL).

## 3 Nov 2026 — router cross-check and map-edit watch
- Found: the detour model counts OSM turn restrictions but does not obey them, so it could route through a banned U-turn. Declared in docs/PREREG-routercheck.md; any fix is a dated method change applied to every place and drive.
- New nightly jobs: `mapwatch` (edits within 1 km in 48 h, re-check list) and `routercheck` (OSRM + Valhalla vs model vs drives, ±15% agreement, both-longer flag). Order: openings, mapwatch, routercheck, hotspots, bengaluru.
- Standing rule (Rohit, 3 Nov): input from other AI tools is sorted critically; useful parts are adopted and the rest set aside with reasons.

## 3 Nov 2026 (late) — loop rule; drive 3 published
- Loop rule (docs/PREREG-loop-rule.md, declared post-hoc): at places where A and B are ≤40 m apart and pairing finds no pass, a pass is a closest approach within 10 m, out ≥60 m, a turn of ≥120°, and back within 10 m in 30 min; the starting side comes from the direction of travel (keep left). pipeline/groundtruth.find_loops, tests/test_loop_rule.py, tools/loops.py.
- Re-applied: 2 Nov finds S12 A→B 1,990 m (same direction as the published 1,951 m; unchanged). 3 Nov (Sensor Logger, 1 s): S10 A→B 1,121 m vs 1,126 m MATCH; S08 B→A 404 m vs 432 m MATCH. Published in data/field/2026-11-03-results.json: 6 places driven, 8 of 8 comparable directions matched. 1 Nov still to be re-run on the iMac with tools/loops.py.
- Field page generator now writes its own share-card tags.

## 4 Nov 2026 — contrast
- Faintest text colour #6E767F (4.2:1 on the page background) raised to #7D858E (5.2:1 on the background, 4.9:1 on card surfaces), meeting WCAG AA 4.5:1. From the 4 Nov research handover.

## 4 Nov 2026 — decisions on the research handover (delegated to Claude by Rohit)
1. /drive/ becomes two layers: a 2D version of every mode for every phone, 3D on tap. Prototype v3 next.
2. Test phone: borrow an entry-level Android first; meanwhile CI emulates a low-end phone (4× CPU throttle, Slow 4G).
3. Previews move to an arcroad.org subdomain and Email Obfuscation goes off (Rohit's Cloudflare actions).
4. Telugu, Hindi and Urdu stay drafts until native readers are named.
5. Home keeps model values, each block tagged "Modelled · not yet driven" with a link to driven results (done).
6. No Cloudflare Web Analytics (it adds a script); a server-side count with no script or cookie instead.
7. S18 B→A 692 s check waits for the 1 Nov GPX.
8. Voice memo now carries the time of day; commute task rewritten (Apple Maps links, picks undriven spots from places.json, full U-turn loop, no Google links).
- Home film: a pause/play control (WCAG 2.2.2), slower 1.2 s cross-fade, stronger caption scrim. Theme follows the device (light/dark) in the v3 redesign, not before.

## 4 Nov 2026 — structures in medians
- New nightly job `structures` (docs/PREREG-structures.md): fixed structures between two carriageways (every faith and kind counted the same way). Public total only; breakdown and locations internal; nothing named, mapped or pictured; never called a cause. Order: openings, mapwatch, routercheck, structures, hotspots, bengaluru.
- 4 Nov commute drive (13:58-14:46 IST, Sensor Logger + GPX): passed S01, S06, S11, S12 along the road only; no loops, nothing to score.

## 4 Nov 2026 — v3 prototype and baseline
- web/v3/drive/: 2D Drive it prototype for every phone (SVG, no WebGL): place picker for the six driven places, A→B/B→A, day/night, high-beam glare, the five fixes with a live U-turn slider, theme follows the device, "Open in 3D" to the current page. noindex, not linked, not in the sitemap.
- Rollback rule (Rohit): the current site is always kept as a baseline. Before v3 is promoted, the current production build is deployed to the Pages branch `baseline` (baseline.arcroad-org.pages.dev); Rohit may attach baseline.arcroad.org himself.

## 4 Nov 2026 — remote corroboration (Art 4g)
- New nightly job `remote` (docs/PREREG-remote.md): routers + map edits + Mapillary photos sorted by Claude (sorting only, cap 96/night). Review list only; "Corroborated remotely" needs a person to confirm the photo. Keys via `wrangler secret put` (MAPILLARY_TOKEN, ANTHROPIC_API_KEY), passed to the container as env vars; without them the job records SKIPPED.

## 21 Nov 2026 (late): effort and cost card on /field/ LIVE 5a37eba4 (rollback 7c0a579a)
- data/field/effort.json: per-drive list (10 drives, 9 days, 296+ km, 233 km on GPS; rest from photo positions), 47 crossing attempts incl. uncounted, costs for 25 Oct-21 Nov (Rs 12,200-15,400; subscriptions and home costs at a one-third share, same rule as Forwarded; Adobe and Docker at public prices until Rohit gives actuals).
- Clock times stripped from all field results JSONs (backups: arcroad-nights/backups/results-pre-times/); builder backup build_field_page.effort2.bak.
- Open: half-share option, ChatGPT/Grok/GitHub/tolls/parking/car wear not counted, refresh arcroad-open after live.
- 21 Nov 23:10 IST: late 21 Nov recording (started 18:26 IST, left running at home) added: 23.6 km / 71 min moving counted (drive home 18.0 km + short drive 5.6 km); parked stretches and 1.9 km of at-home GPS jitter excluded. No new crossings: S11 and S06 only passed along the road (S06 pair still suspect). Card now 319+ km (256 on GPS), 14+ h, costs Rs 12,400-15,700. Raw track kept in the container only. Needs a live deploy; arcroad-open copy synced, not yet pushed.
- 21 Nov drive home, hotspot timings (private; crawl = under 9 km/h for 45 s or more, gaps under 60 s merged): Muthangi NH-65 17.0 min for 1.36 km (worst recorded so far, about 5 km/h; 2 Nov Patancheru was 300 m in 4 min); Hafeezpet Mythri Nagar 3.4 min / 276 m; Madeenaguda NH-65 3.1 min / 222 m; RC Puram NH-65 near S06 1.8 min / 182 m; Isnapur Indrakaran Road 6.1 min / 448 m (later short drive); start near S11 5.3 min (pulling out, not a hotspot). Drive home 18.0 km in 85 min door to door, about 31 min of it crawling. Feeds idea c (measured time cost) and the NH-65 before/after baseline.
- 21 Nov 23:25 IST: /field/ gets 'Where the 21 Nov drive slowed down' (data/field/hotspots.json): 4 public hotspots with crawl minutes cross-referenced to 3,085 labelled drive photos within 200 m; S11 start and the near-home Isnapur road kept private. Rohit asked for it on the site (overrides the hold-findings-until-28-Nov rule for this item). Pending live deploy.
- 22 Nov 00:30 IST: independent review (Console agent, Opus 5.5, $4.32) verified: all 10 in-scope scored directions MATCH (median driven/model 0.96, mean abs error 6%), 7 under pre-set rules; photo labels fail reliability except day/night, signal, glare (3 of 27); after day adjustment parking/vendors/shops/construction not over-represented on slow photos; 9 of 19 real attempts lost. Staged (not live): headline reworded to "all 10 matched, none failed, 7 under rules fixed before driving" on home (meta and og too), /field/, /moves/, /jury/; test_mozilla_r1 headline test updated to the new decision; hotspot section reduced to crawl minutes and speed only (photo "seen" lists removed). Open: 12-13 Nov drives missing from effort log; photos_labelled 2608 vs 2443 in label file. Fable recommendations session running.
- 22 Nov 00:30 IST: 12 and 13 Nov drives added from photo positions (29.2 and 15.7 km; recorder kept disconnecting), 7 Nov raised to 21.6 km from photos (2.2 km GPS); builder now reads gps_km per mixed drive (was a hard-coded 8.5). Staged, pending deploy.
- 22 Nov 00:27 IST LIVE a5740bc2 (rollback 96b94980, before that 5a37eba4): new headline (all 10 matched, 7 under pre-set rules) on home, /field/, /moves/, /jury/; hotspot section crawl minutes only; effort card 384+ km, 11 days, 12-13 Nov from photos. 327 tests passed on the iMac. arcroad-open copy synced, push pending.
- 22 Nov 00:35 IST: arcroad-open pushed 56d1820 (matches live a5740bc2); ruleset 'protect main' active on arcroad-open (no deletion, no force push; normal pushes allowed). GitHub CLI now installed on the iMac at ~/bin/gh (2.105.0), signed in as rrmlogs8896 via browser.
- 22 Nov 12:30 IST: Sunday late-morning NH-65 reading (personal trip to Karimnagar, recording from home through Miyapur and on): Muthangi 1.4 km stretch 3.1 min (vs 17.0 min Sat 21 Nov evening); home side to Miyapur 16.9 km in 33 min (about 31 km/h) vs 2 Nov weekday evening 20.4 km in 57 min; short crawls at Patancheru (about 1 min x2), Hafeezpet (1.4 min), Bachupally (about 4 min in three bursts). No crossings (S01, S04, S06, S13 passed along the road). Effort card: 22 Nov corridor 16.9 km GPS added (staged, not live). Raw track kept in the container only.
- 22 Nov 15:23 IST: Rohit registered to attend Cyberabad Moves 2026 (Google form, organisers' query email cyberabadmoves@gmail.com) and as an individual volunteer (expertise and on-ground support). Challenge entry already in (19 Nov form); shortlist decision 24 Nov; only shortlisted entries are exhibited.
- 23 Nov 03:40 IST: night reading (return from Karimnagar, 01:53-03:33 IST, recorder started in Secunderabad): Miyapur to home 16.0 km in 30 min; Muthangi 1.4 km stretch 8.8 min around 03:10 (vs 17.0 Sat evening, 3.1 Sun late morning) - slow even at night, likely the works diversion; no crossings (S03, S04 passed along). Effort card +16.0 km corridor (staged). Muthangi readings now 3 (17.0 / 3.1 / 8.8 min).

## 26 Nov 2026, 01:10 IST: event patch (tools/event_patch.py)
- Shortlist banner on every page (wording from the organisers' 24 Nov email: shortlisted, displayed 26 to 28 Nov at T-Hub, Raidurg). Text only, no organiser logos. Remove after 28 Nov: python3 tools/event_patch.py --remove-banner
- Drive-by-drive list replaced by one line (13 days: 1 in late Oct, 12 in Nov). Commute, work, home, night and evening wording removed from pages, effort.json and builders. Field-day list in titles now "November 2026".
- Footer: "Made by Rohit and Team arcroad." Jury page: "within 24 hours" now "promptly" (matches print).
- Same patch applied to arcroad-open. Old commute wording stays in public git history (force-push is blocked by the ruleset); decide later.
- Backup: arcroad-nights/backups/event-26nov/mirror-before.tgz
- Deferred to after the event: assistant, sentiment, volunteer sheet, email auto-reply, live counter, tour, music, logo, roadmap tab, loop container job, photo and sensor-log review, 13point8 and Nageshwar authorship check.

## 26 Nov 2026, 01:40 IST: preview build (arcroad-nights/preview-web), not live
- Ask arcroad (ask.js/ask.css/ask-index.json): on-device helper on every page; checked answers + full-site search; mood line from typed words on the device; tour; home-screen steps; opt-in soft sound made in the browser. Nothing sent or stored.
- Detour clock (clock.js) on home, moves and cost: live estimate from the calculator example (Rs 63.5 crore and 2,426 t a year for 50,000 commuters, spread evenly); runs only in the browser.
- Report a change: 8 more categories; on-device photo blur tool (report/blur.js); report emails now go to hello@arcroad.org (was blank) with an on-device reference AR-R-...
- Volunteer sign-up and feedback forms (intake.js): email from the visitor's own app with references AR-V-/AR-F-; feedback type suggested on device.
- Intake: private sheet "arcroad intake (private)" in Drive/Anthropic; Gmail label arcroad/intake; scheduled task every 3 hours files new emails (no replies sent).
- /roadmap/: phases 1 to 3 (planned, open to pilot partners), friction map without percentages, Outer Ring Road lesson.
- Home-screen: manifest.webmanifest, icons 180/192/512.
- Privacy page: Ask arcroad section; intake spreadsheet disclosure.
- Prepared, not deployed: email auto-acknowledgement Worker (preview-tools/email-ack), needs Rohit's go and an Email Routing change.
- Promote: npx wrangler pages deploy preview-web --project-name=arcroad-org --branch=main (from ~/arcroad-nights). Then sync preview-web changes into the mirror and tests.

## 26 Nov 2026, 01:20 IST: footer fixes
- Fine-print proof line sat outside the page column on home, access and act (bottom-left). Moved inside the footer column.
- Home provenance line "drives to 7 Nov 2026" now "drives to November 2026" (inline script hash rebuilt with tools/build_csp.py).
- Fine print no longer links proof-ledger.pages.dev: that page lists arcroad, 13point8 and professornageshwar.com side by side (links the sites to one maker) and was last updated 6 Nov, so "every release" was not true. New wording: "The original files are fingerprinted and independently timestamped...". Ledger page itself unchanged; decide later (project codes only, or private). _proof/finenote.py still has the old wording for new pages.
- Mirror now includes everything live (preview-web synced in, build marks added, ask index carries _build).

## 26 Nov 2026, 01:30 IST: nav and references
- Two menus could show at once (one open by click/focus, another by hover). nav.css: a hovered group hides others not opened by tap; nav.js: entering a group closes the others and drops their focus.
- Form references used the UTC date (25 Nov after midnight IST); now the visitor's local date.
- "What comes next" (/roadmap/) added to the Take part menu on every page via tools/site_nav.py.
- TV video v6 rendered (4K, 99 s) from make_video_v6.py: 10 of 10 (7 strict), no fixed timings, no "74 junctions". Sent to Rohit in chat.
- 28 Nov 10:10 IST: LIVE 77e94300, private head aa1712b, public arcroad-open 70e764b (286 tests). Today: one-tap help choice inside the join card (no redirect); one "+" style for every expandable block; long text folds (runs, lists, single paragraphs after the first sentence; never credits, licences, Privacy, Terms); /changes/ page plus footer link; tools/open_sync.sh runs after every deploy (updates tracked public files only, privacy screen, public tests, then one "Release" commit; new files listed for review); blur tool fixed for iPhone (pointer input, tap to blur, copy made inside the tap, press-and-hold copy shown, Save off until a box). Volunteers: 2. Open: iPhone check of the blur tool by Rohit; build_sources.py and candidate-area files held back from the public repo; B-19/B-20 redesign; fueltest result 29 Nov 07:05.

## 28 Nov 2026, 23:00: privacy and dead-end pass (batch 1)
- Live before this pass: f987c200 (12:28). Backups in arcroad-nights/_work/bak-1128night/.
- Privacy:
  - effort.json drive dates cut to the month, with a day index so the count stays 13;
  - field page date range now reads "late October to late November";
  - jury page shows month only;
  - "after dark" removed from the S12 texts in the 3D drive.
- Dead ends: act.html taken out of the menu (the kit is not open yet); the stale volunteer line removed and a join card added on /volunteer/.
- Join counter: shows a number only from 50 people.
- b04e705: /how/ now refers to public releases; /moves/ says plainly that the version is not yet in the public copy.
- /how/: one line that the detour distance is a measure of exposure.
- open_sync: exclusion list widened (from earlier today).
- Known, not fixed: dated result file names and per-pass dates stay in the public repo and its history (force-push is blocked). New drives should use month-level names.
- Note: rebuilding the field page with build_field_page.py brings back exact dates; run event_patch.py after any rebuild.

## 28 Nov 2026, 23:30: batch 2 and calm home page
- Batch 1 went live as ec6137fa and was committed as e9cbcd6. That commit also caught the early batch 2 edits.
- Counts:
  - home says "7 places driven · 13 days of driving";
  - /drive/ says "six of the seven places";
  - /data/ says "8 Indian cities so far (the globe shows 29)".
- Headline: 12,585 points now carries "about 11,000 of them inside the study area" (12.2% outside, as disclosed further down).
- Worst areas: Padamati Sai Guda (likely a map gap) moved from #1 to the bottom of the list, still flagged.
- Cost: the home card shows ₹3,700 to ₹12,700 (fuel and wear alone, up to time at ₹120 an hour). The 50,000-commuter CO₂ total and the live clock are gone from home, /moves/ and /cost/; clock.js is kept but unused.
- /how/:
  - the route code no longer claims "only legal turns";
  - it discloses that mapped turn bans are not read, and that OSRM and Valhalla (which do read them) are used as cross-checks.
- /roads/: a blur or takedown line with hello@arcroad.org.
- /volunteer/:
  - the duplicate join card was taken back out (the page already has its own sign-up form);
  - "Run a city" no longer promises a public notebook;
  - the section heading was renamed.
- Home layout: the top "Driven results" strip moved under the findings band (one banner left); the green cost card moved out of the hero; the Hyderabad label now lines up with the brand.
- Public README (arcroad-open): no longer points to notebooks/ or AGENTS.md, which are not public. To be committed there.
- ask-index rebuilt.
- 29 Nov 10:40 IST: fuelstudy-v1 written (docs/PREREG-fuelstudy.md, research/runner/app/fuelstudy.py, tests/test_fuelstudy.py), queued for the 29 and 30 Nov nights, first in the queue. Same points as areascan; petrol inputs are web/cost's (50 / 16 km a litre, Rs 116.15, 16 Oct). Every job now records peak memory in status.json (peak_mb). Needs Rohit's runner deploy.
- 29 Nov 14:55 IST: Gemini 4 Neon review loop run 1 (new chat, review pack in review/, screenshots of current build incl. undeployed batch 2). Live unchanged: ec6137fa; batch 2 still staged. Adopt (queued, not built): fix Ask arcroad pill overlapping buttons on phone (04, 08); proper mobile menu instead of clipped nav; one data file for every figure; codes to place names; methodology one tap down on /field/; "per day" on /cost/ is annual/365 while the year uses 300 days, relabel "per calendar day" or use working days; reword "petrol two-wheeler (about 73% of Telangana's vehicles)" to "two-wheelers are about 73% of vehicles" (source: TG Transport May 2023, 1.13 of 1.54 crore); register reasons only from official orders or RTI replies; wrong-side comparison framed as design evidence, never an excuse; start accountability with 2 tracks (median register, KPHB U-turn audit). Set aside: S18 "1.53 km at 8 km/h contradicts 1.58 km" (two directions: A to B 1.58 driven, B to A 1.53 extra at peak; fix is labelling the direction, not the number); T2 evidence-level wording to check, not an error yet. Rohit's calls: rotating headline vs lead with the detour hook (Gemini says weak); light theme everywhere vs current dark; Telugu toggle now or later. Queued: road search placement check (exists on home, below the fold).
- 29 Nov 15:25 IST: batch 3 built from the Gemini review (Rohit: "proceed basis Gemini findings and your judgement"). Home: words-only headline, one of six by day (IST, no storage, web/hero.js), proof line filled from globe/data/places.json (S18 driven A to B). Phone: "Menu" button folds the nav (nav.js, nav.css; overrides the pages' inline nowrap); Ask arcroad becomes a 48 px round button that steps aside while scrolling down (ask.css, ask.js). /field/: lead reworded to plain words with both counts (builder and test updated to match); table shows area name with code underneath (place_cell in build_field_page.py). /cost/: "per day you cross" = year / days (was year / 365); 73% wording fixed in builder and baselines.json. /drive/: description cut to 134 characters (test). Checks: 37 tests in the bridge subset pass; phone and desktop screenshots of home, field, cost, drive, evidence: no script errors, no overflow, no tap target under 44 px in the menu. Decisions taken by Claude: rotation kept but secondary; theme unification and a Telugu toggle deferred to the next batch (one Telugu line to be checked by Rohit first). Backups: _work/bak-1129b3. Rollback: the live deployment before this one (ec6137fa unless batch 2 went out separately).
