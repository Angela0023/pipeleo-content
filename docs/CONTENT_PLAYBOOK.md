# Pipeleo content playbook

Rules and know-how for making Pipeleo YouTube content. Read this and `PIPELEO.md` before writing or rendering anything. Brand facts live only in `PIPELEO.md`.

Owner: Angela. Last updated: 14 Dec 2026.

---

## 1. Goal and audience

- **Goal:** scalable YouTube content (long videos + Shorts) that is engaging, valuable and curiosity-driven, and that presents Pipeleo as the honest, checkable choice in B2B lead generation.
- **Audience:** founders, sales leaders and owners of B2B companies (agencies, IT services/MSPs, SaaS, recruitment, manufacturing suppliers) who need more sales conversations.
- **Every video must:** teach one useful idea the viewer can apply today, show how Pipeleo does it (one short section, never the whole video), and end with the CTA.

## 2. Formats

| Format | Size | Length | Notes |
|---|---|---|---|
| Long video | 1920x1080, 30 fps | 2:00 to 3:30 (330 to 480 words at ~145 wpm) | Chapters, burned-in subtitles copy + soft subtitles |
| Short | 1080x1920, 30 fps | 0:45 to 1:30 | Built from a subset of the long script's sentences, title on top, big captions |

Each long video ships as: `Name.mp4` (master with soft subtitles), `Name_subtitled.mp4` (burned in), `Name.en.srt`, `Name_Short_vertical.mp4`.

## 3. Script rules

- **Structure:** Hook (3 sentences) -> the problem -> the idea, step by step -> how Pipeleo does it (1 to 3 sentences) -> a takeaway the viewer can do this week -> "Visit Pipeleo dot com and book a call." -> "We find your buyers. You take the warm calls."
- **Hook:** open a loop in the first 10 seconds (a question, a surprising claim, a familiar pain). Don't answer it until later.
- **Sentences:** short, spoken English, one idea each. Each sentence becomes one caption and one animation beat, so write for pictures.
- **Facts:** only claims from `PIPELEO.md`. Benchmarks need a named public source, shown on screen and in the description.
- **Examples:** illustrative companies must be labelled as examples with names hidden.
- **No em dashes** anywhere (scripts, titles, descriptions). Use full stops or commas.
- **Spoken spellings** (handled in `production/tts.py`): Pipeleo -> "Pipe-Leo", DKIM -> "Dee-Kim", DMARC -> "Dee-Mark", SPF -> "S P F". Write numbers as words when they're spoken ("forty emails a day").
- **Shorts:** pick 12 to 17 sentences from the long script that still make sense alone. Must include the hook, the core idea, the CTA and the tagline. Each scene header that a kept beat depends on must also be kept.

## 4. Titles (curiosity-gap rule, hard rule)

- Keep the **topic explicit** (lead with the search keyword where natural) but **withhold the key detail**. A title that gives everything away removes the reason to click.
  - Good: "Cold Email Copywriting: The Mistake That Quietly Kills Your Replies"
  - Bad: "Your Cold Email Asks for 4 Things, Ask for 1 Instead"
- Max ~70 characters for long videos so it doesn't truncate. Shorts end with ` #Shorts`.
- The Short's on-screen title (`TITLE_V`) is a 2-line version of the Short title.
- Never promise what the video doesn't deliver.

## 5. Tags (hard rule)

- Fill **480 to 499 characters** of YouTube's 500-character tag limit.
- YouTube counting: each tag's length, +2 for any tag containing a space (YouTube adds quotes), +1 per comma separator.
- Use keywords with **real search volume and low competition** (vidIQ competition score under ~30; prefer long tails under 20). Mix: 3 to 5 head terms, then long tails, then broad niche terms. `pipeleo` always last.
- Process: `vidiq_keyword_research` on the topic -> keep terms with volume and competition < 30 -> order by relevance -> fill with `fit_tags()` (see `production/batch2_meta.py`) until 480 to 499.
- Record the main keywords with volume and competition in the item's `notes` field on the hub.

## 6. Descriptions (template)

```
<Hook: 1 to 2 sentences restating the video's question with the main keyword>

<Body: 2 to 3 sentences on what the video covers, with 3 to 5 keywords used naturally>

👉 Book a call: https://pipeleo.com

WHAT YOU'LL LEARN:

✅ <5 to 6 bullets>

CHAPTERS:

0:00 <chapter>  (one per script scene, times from the render timeline)

ABOUT PIPELEO

Pipeleo is a B2B lead generation agency that researches every target company from scratch. We don't buy or share lists. Every match comes with a saved quote and a link to the source, every email address is verified, and every reply is reviewed by a person before your team takes over.

🎯 Want to see who we would target for you?
<offer from PIPELEO.md>

🌐 Website: https://pipeleo.com
🔗 LinkedIn: https://www.linkedin.com/company/pipeleo/
📩 Email: chris@pipeleo.com

We find your buyers. You take the warm calls.

💬 <one question that invites a comment>

<5 hashtags, most relevant first>
```

Shorts: 2 to 3 sentences summarising the idea, the link, the tagline, then `#Shorts` + 4 hashtags. Sources go in the description when a figure is used.

## 7. Video style

- **Look:** hand-drawn doodle animation (wobbly chalk strokes that draw on), Kalam handwriting font, on the logo's dark background #15191E. Colours in `PIPELEO.md`.
- **Logo:** `production/logo.png` in the top-left corner (3% inset, 7% of width on long videos, 12% on Shorts, 88% opacity). The end card grows the logo to the centre with "PIPELEO.COM" in brand orange #E55033 and the tagline under it. The end card starts at "Visit Pipeleo dot com".
- **Beats:** one animation beat per sentence. A scene starts with an underlined amber header (`head()`), then icons, badges and short labels appear on the sentence that mentions them. Keep on-screen text short (2 to 6 words), uppercase for labels.
- **Safe zone:** keep everything between x = 300 and x = 1620 (of 1920) so it survives the vertical crop for Shorts.
- **Voice:** Kokoro TTS, voice `am_michael`, speed 0.9 (~145 wpm). Calm, clear, no music over speech peaks (music ducked with sidechain compression).
- **Music:** soft procedural pads (Am-F-C-G), ducked, then loudness-normalised.
- **Shorts:** scene scaled to 0.75 and centre-cropped, 2-line title at the top, big burned-in captions of the current phrase.
- **Never:** real company names or logos in examples, stock photos of people, copyrighted characters, invented stats.

## 8. Production pipeline (`production/`)

| File | What it does |
|---|---|
| `scripts_text.py` | Scripts: `X_LONG = [(scene_key, [sentences])]`, `X_SHORT_IDX = [sentence indexes]` |
| `comp_x.py` | Animation for video X: `@B(i, clear=False)` beats keyed by global sentence index; `TITLE_V` for the Short |
| `art.py` | Doodle library (person, envelope, inbox, browser, database, badge, say, calendar `cal`, coin, scale, hill...) |
| `cutil.py` | Layout helpers: `head`, `checks`, `badges`, `row` |
| `engine.py`, `comp.py`, `timeline.py` | Drawing, beats, timing (lead 0.7 s, gap 0.45 s, scene gap 1.0 s, tail 7 s) |
| `tts.py` | Narration (cached) |
| `render.py` | Renders each scene to mp4, joins them, mixes music + voice |
| `make.py` | `VIDEOS` registry. `python3 make.py X long|short info|stills|render` |
| `package.py` | Builds the final files into `final/` |
| `queue.sh` | `./queue.sh X Y Z` renders long + Short + package for each |
| `sheet.py` | Contact sheet of stills for checking |
| `batch2_meta.py` | Titles, descriptions, chapters, tags for batch 2, with `fit_tags()` |

Setup: Python 3, `cairocffi`, `numpy`, `Pillow`, `kokoro-onnx` (model `kokoro.onnx` + `voices.bin`), `ffmpeg` with libass, Kalam font in `~/.fonts`.

**Steps for a new video:**
1. Pick the idea from the hub (status Idea). Research keywords (section 5) and facts (`PIPELEO.md`).
2. Write the script in `scripts_text.py` and pick the Short sentences.
3. Write `comp_x.py`, register it in `make.py` `VIDEOS`.
4. `make.py X long stills` and `make.py X short stills`, then `sheet.py out/X_long` and check every frame: nothing cut off, no overlaps, every label readable.
5. `./queue.sh X` to render and package.
6. Write title, description (chapters from the timeline), tags (480 to 499).
7. Grab thumbnails, upload video + thumbnail to the hub, set the item to **Ready**.

## 9. Publishing workflow and the hub

- Hub: https://pipeleo-content.pages.dev (and the claude.ai artifact "Pipeleo Content").
- Statuses: Idea -> Scripting -> In production -> Ready -> Approved -> Published. Clicking **Approve** sets status Approved and the `approved` timestamp; Claude uploads Approved videos (scheduled for their planned date) the next time Angela messages it.
- **Approval:** Angela reviews each Ready item in the hub (open the item on the claude.ai page) and clicks **Approve for YouTube**. That sets `approved` (timestamp) on the item. The next time Angela messages Claude, Claude reads the approved items (artifact db, collection `items`) and uploads them through vidIQ as private videos scheduled for their `plannedDate` at 17:00 CET. Unapproved items are never uploaded. vidIQ drafts already prepared are listed in `production/yt_schedule.json` (postId + revision per item). The free vidIQ plan allows 3 YouTube uploads a day.
- **YouTube upload settings (hard rules, every video):**
  - Category: **People & Blogs** by default. Use another category (e.g. Education) only when the video clearly doesn't fit People & Blogs. If Education is used, also fill in its **Type** and **Problems** sections in YouTube Studio.
  - Audience: **No, it's not made for kids.**
  - Paid promotion: **No.**
  - AI use (altered or synthetic content): **No.**
  - Video language, and title and description language: **English.**
  - vidIQ can set category, title, description, tags, thumbnail, privacy and publish time only. Audience, paid promotion, AI use, languages and the Education Type/Problems have to be set in YouTube Studio (or as channel upload defaults), so check them after every upload.
- When publishing, open the item and click **Mark as published**: tick every channel it is on (YouTube, LinkedIn, X), each with its own date and an optional link. Saving on the site needs the team password (Cloudflare secret `EDIT_PASSWORD`, KV binding `CONTENT`).
- A scheduled task runs every night at about 2:33 CET: it moves videos that went live to Published (free vidIQ status check) and, on Mondays only, refreshes views and likes (5 vidIQ credits). It updates `library.json` here and on the claude.ai page.
- Data model (`library.json` items): id, title, type (Long video / Short / LinkedIn post / Script / Idea / Other), status, ytUrl, ytStatus, ytDate, liUrl, liStatus, liDate, xUrl, xStatus, xDate, driveUrl, plannedDate, keywords, desc, transcript, notes, views, likes, comments, duration, assetId, assetType, thumbId, fileName, created.

## 10. Series

- **"Watch Us Find 5 Buyers for a ___ Company":** one industry per episode, 5 illustrative companies (names hidden), each with a public buying signal and why it matters. Episode 1: IT services / MSP. Next (after approval of episode 1): Recruitment agency, Manufacturing supplier, SaaS company. Keep the same structure, title pattern ("<Industry> Lead Generation: 5 <Industry> Buyers Hiding in Plain Sight") and end question.

## 11. Checklist before a video goes to Ready

- [ ] Every claim is in `PIPELEO.md` or has a named source
- [ ] No em dashes in script, title, description
- [ ] Title follows the curiosity-gap rule and includes the main keyword
- [ ] Tags 480 to 499 YouTube characters, `pipeleo` last
- [ ] Chapters match the render
- [ ] Stills checked: logo visible, nothing outside the safe zone, no overlaps
- [ ] Short has the hook, the idea, the CTA and the tagline
- [ ] Thumbnail, video, description and tags uploaded to the hub
