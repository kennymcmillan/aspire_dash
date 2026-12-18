# Changelog

All notable changes to `aspire_dash`. The library follows
[Semantic Versioning](https://semver.org/) within the 0.x line —
additive minors, breaking changes get a major bump when we get there.

## [0.113.6] - 2026-12-17 (assets always match the library)

### Fixed
- `setup_app` copied a shared file only when the library's date was newer, so an app that keeps copies in git could
  serve old CSS and JS after a library upgrade (Asian Games chat broke on it). It now compares content. App styles
  belong in the app's own files (`10_app.css` and up), not in edited copies of library files.

## [0.113.5] - 2026-12-17 (outline buttons)

### Fixed
- `.btn-outline` (the CSV and Excel `export_buttons`) had no style and showed the browser's black border.

## [0.113.4] - 2026-12-17 (table column lines)

### Fixed
- `data_table`: column lines were broken on rows with two or more text lines; they now run the full row height.

## [0.113.3] - 2026-12-17 (Dash controls in Aspire blue)

### Fixed
- Dropdowns, checklists, radios, sliders, date pickers, tabs and inputs showed Dash 4's default purple (#7f4bc4).
  `--Dash-Fill-Interactive-*` now point at the Aspire blues. Checked on Dash 4.1.0 and 4.5.2.
- `sports.data_table` default `max_width` is 100%, was 880px: a wide table was cut and scrolled with empty space beside it.
  Narrow tables stay as wide as their content. Passing `max_width` works as before.

## [0.113.2] - 2026-12-14 (dark mode off)

- `dark_mode.js` now removes `html.dark` and deletes the saved `aspire-dark-mode` key.
  Every app on posit.aspire.qa shares one origin, so pressing the moon in one app turned
  dark on in apps whose cards have no dark styles (white text on white badges and pills).
- `dark_mode_toggle()` returns a hidden span, so existing callers still build.

## [0.112.0] - 2026-11-07 (custom zone models)

### Added
- `firstbeat.zone_bars(..., config=None)` and `zone_stacked_bar(..., config=None)`: pass your own zone defs
  (`[{"key", "label", "color"}]`) for a model other than Firstbeat's five, e.g. the endurance squad's
  three lab zones (below LT1 / LT1 to LT2 / above LT2). Default unchanged.

## [0.111.1] - 2026-10-31 (icons render again)

### Fixed
- `STYLESHEETS` loads Font Awesome 6.7.2 from jsDelivr (new `FONT_AWESOME` constant). use.fontawesome.com sends its
  webfonts without Access-Control-Allow-Origin, so every icon rendered as an empty box on Connect apps.

## [0.111.0] - 2026-10-20 (rank fixes from the Team Rankings board)

### Added
- `sports.trend_arrow(..., lower_is_better=False)`: pass True for ranks so 48 -> 59 reads as worse (red, down).
  Default unchanged.
- `maps` Asia region draws IRQ, JOR, SYR, LIB (Lebanon), PAK, MGL (IRQ and JOR hold sabre team ranks and were listed but
  never drawn). Asia window starts at lon 34 so Jordan sits inside it.

## [0.110.0] - 2026-10-19 (design board: tidy-fit tables, region rank map, rank small multiples)

From the Fencing Reports design pass (Kenny picked table A "Tidy fit", map A, rankings history A + a toggle to B).

### Changed
- **`sports.data_table` is content-fit by default** (affects every app). New `fit="content"` (default) | `"full"`
  and `max_width="880px"`. Content fit: the scroll wrapper is as wide as the table needs, capped at
  `min(100%, max_width)`, columns stay auto-fit, 36px rows, grey header, and a wide table scrolls inside its own
  box on a phone. `fit="full"` is the old full-width behaviour, unchanged. Tests: `tests/test_data_table.py`,
  `tests/test_design_board_0110.py`.
- `rank_pill`: ranks 1-3 also carry `rank-p1/2/3` (gold, silver, bronze discs). Existing `rank-top10` kept.
- Plotly `aspire` template: `automargin=True` on both axes; hover label is deep navy `#001d3d` with white text.
  Zoom and legend position untouched.

### Added
- `aspire_dash.maps.region_rank_map(rows, region="gulf"|"asia", highlight="QAT", ...)`: choropleth zoomed to the
  region with rank-number bubbles (bands top 8 / 9-16 / 17-32 / 33+ / not ranked), gold ring on the highlight,
  hover rank + points, unranked members drawn as "not ranked". Also `REGIONS`, `RANK_BANDS`, `rank_band`.
- `components.rank_small_multiples(series, mode="lists"|"sources", ...)`: rank history as small multiples, one
  chart per list (own reversed scale) or one per source (lists overlaid); `rank_sources(series)`.
- `docs/design/2026-10-fencing/`: public-data design prototypes.

### Fixed
- `ioc_to_iso3("BRN")` returned `BRN` (Brunei); IOC BRN is Bahrain, so it now returns `BHR` (Brunei is `BRU`).

## [0.109.0] - 2026-10-16 (photo card: broadcast style, band-tinted)

### Added
- `components.squad.photo_card(name, ...)`: a photo-led athlete card in the squash
  PSA-broadcast style, tinted by `band` (the same `ad-band-<key>` variables as
  `tier_card`). Photo fading into the band colour, top-left tab (caption + value,
  e.g. 'Target · 800m PB' / '1:50.85'), `percentile_ring` on the photo, status
  top-right (injury pill, 0-100 recovery ring 67/34 zones, a flag pill), first name
  light over SURNAME caps, meta + chip, up to 3 stats, last result (gold dot for a
  win), attendance bar on the bottom edge and a hover tooltip (`hover`). Every part
  is left out when None. Grid: `.ad-pc-grid`. Styles in `07_squad_bands.css`
  (`ad-pc-*`). First user: endurance Group Overview (Kenny picked option B).

## [0.108.0] - 2026-10-16 (athlete profile: podium, hero, rank over time, ladder)

Promoted from High Management Overview (Kenny: "add anything to aspire dash that we have used"). Bands are the
same data as the 0.107 tier card (`ad-band-<key>`, `--ad-tier*` variables).

### Added
- `components.profile`: `podium` (top N as band-tinted cards, one big number, None when nobody has a number),
  `profile_hero` (tinted frame, ONE big number or "No ranking on file", identity, pills, form strip, next step,
  medals slot, up to six chips), `profile_pill`, `form_strip`, `form_from_results` (W / L / place from a results table).
- `components.rank_chart`: `rank_over_time` + `rank_over_time_figure` (LINEAR axis, best rank on top, career high
  and "now" labelled, titles as stars), `rank_series_from_record` / `rank_titles_from_record` for the Sports API
  record shapes of squash, fencing, padel and table tennis.
- `components.ladder`: `ladder_card` (Steps on desktop >= 900px, vertical Ladder on phone, far rungs fold),
  `season_section` + `season_chart_figure`, `ladder_story`, `first_beaten`, `steps_view`. Reads the API journey
  (`brief?view=page`). `className=` hook for page grids.
- `assets/08_profile.css` (classes `ad-pod-*`, `ad-ph-*`, `ad-rot-*`, `ad-lj-*`, dark mode via `html.dark`) and
  `assets/aspire_ladder.js` (in-view animation via IntersectionObserver, Replay, fold; static under reduced motion
  and in print). Adds the "next rung" pulse keyframes that HMO referenced but never defined.
- Tests: `test_profile.py`, `test_rank_chart.py`, `test_ladder.py` (HMO's ladder tests, ported).

## [0.107.3] - 2026-10-15 (avatar: no alt-text spill)

### Fixed
- `athlete_avatar`: a photo that fails to load no longer prints the athlete's name
  across the circle (alt text drawn invisible on a navy disc, still read by screen
  readers). Faces sit higher in the crop (`object-position: center 20%`).

## [0.107.2] - 2026-10-15 (baseline kit: ids built from a caller prefix)

### Fixed
- `testing.callback_target_problems` now recognises ids built as `f"{prefix}-idx"`
  (component families keyed by a caller id, e.g. `spotlight(id="go")` -> `go-idx`).
  Only the prefix shape `f"go-{x}"` was understood, so endurance's baseline flagged
  `go-idx` / `go-pos` as missing although the spotlight renders them.

## [0.107.1] - 2026-10-15 (spotlight: only first place is a win)

### Fixed
- `spotlight_hero` rows: the gold win chip went on any place starting with "1"
  (10th..19th). Now only 1 / '1st' / 'gold' / 'winner'.
- `asymmetry_card` bar: white divider between the sides and a grey track, as in
  endurance's original.

## [0.107.0] - 2026-10-15 (band cards, band radar, squad tier cards, spotlight)

Promoted from endurance-dashboard (Strength redesign + Group Overview, Kenny
2026-10-15); the squad card API was shaped with High Management Overview so both
apps share it. Styling ships in `assets/07_squad_bands.css` (classes `ad-*`).

### Added
- `components.bands`: `band_gauge` (equal-width band bar, gold marker, names,
  cut-offs; lower-is-better bands detected), `band_gauge_card` (big value, gauge,
  change vs last absolute AND %, gap to next band), `band_radar` (every banded test
  on one 0..N ring scale, dashed previous test), `band_profile` / `band_profile_list`
  (radar + absolute-value list; `radar: False` keeps a row off the radar),
  `metric_panel` / `metric_panels` (tinted per-test container: icon, what it
  measures, date, 'n of m improved' chip; families jump / force / speed),
  `asymmetry_card`, `panel_status`, and the maths `band_index`, `band_position`,
  `gap_to_next`. Bands use the `history_figure(bands=...)` shape.
- `components.squad`: `tier_card` (band strip, avatar, name + sub line, ONE big
  number = optional `percentile_ring` + value/scope, optional position badge,
  status pill, attendance bar, footer slot, whole-card `html.A` or `dcc.Link`),
  `percentile_ring`, `spotlight` + `spotlight_hero` + `spotlight_thumb` +
  `register_spotlight` (clientside prev/next/thumb, optional filter), `view_switch`
  (clientside show/hide of view containers), `stat_chip`, `meta_line`.
  Bands are data: `band="<key>"` -> class `ad-band-<key>` setting `--ad-tier`,
  `--ad-tier-ink`, `--ad-tier-deep`, `--ad-tier-soft`; shipped keys target / future
  / squad, apps add their own in CSS.
- `aspire_tabs(..., keep_row=True)` keeps pills in one row on phones (sets
  `mobile_breakpoint=0`); `persistence="session"` remembers the choice.
## [0.106.0] - 2026-10-15 (draw path, inline ranks, upset star, event pill, bare flags)

Promoted from the Fencing Reports app so every knockout sport draws the same way.

### Added
- `aspire_dash.draw`: an athlete's run through a draw as a horizontal chain. Steps are plain
  dicts built with `lead_step` (pools / group), `win_step`, `loss_step`, `bye_step`, `finish_step`;
  `draw_path(steps)` draws one chain, `draw_rows([(header, steps), ...])` aligns several athletes'
  rounds in shared columns (`draw_columns`). Opponent flag, name and `#rank` under each pill, an
  upset star in the round label, a medal-coloured finish circle. `short_round` ('Table of 64' -> 'T64',
  'Round of 32' -> 'R32') and `round_depth` (draw order) included. CSS `.draw-*`.
- `sports.rank_pills([(label, rank), ...])`: one inline rank per list, unranked skipped.
- `sports.upset_star(title=)`: gold star for a win over a higher-ranked opponent.
- `sports.event_pill("individual" | "team")`: navy INDIVIDUAL EVENT / maroon TEAM EVENT pill.

### Changed (backwards compatible)
- `sports.rank_pill(rank, label=None, *, variant="pill")`: optional list label ('#89 EuroF cadet');
  `variant="inline"` = icon + bold '#89' + muted label, no background, None when unranked.
  Calls without the new arguments render exactly as before.
- `sports.country_flag(..., *, bare=False, className="")`: `bare=True` returns ONE element (the
  `<img>`, or the AIN chip) and None for no code, for inline use in table cells. Default unchanged.

## [0.105.0] - 2026-10-15 (history chart: change vs last, absolute AND %)

### Changed
- `history_figure`: every bar's hover now shows its change vs the previous test as
  absolute AND percentage ('vs last: +463 N (+36.7%)'; first bar 'first test'), and
  the latest-bar label reads the same way. Change precision matches the value
  (0 dp for >=100, 3 dp for seconds, else 2), so no more '-11830.26 N/m'.
  `_hist_fmt_delta` always appends the % when a non-zero previous value exists.

## [0.104.0] - 2026-10-08 (history chart: tidy band labels)

### Changed
- `history_figure(bands=...)`: band labels move OUT of the plot (they collided with
  the bars) into the right margin as tinted chips (name bold + cut-offs), de-collided
  with the mean / benchmark labels in one pass. An open-ended top zone now gets at
  least one typical zone-width of height (no more sliver), and thin white rules
  separate the zones. Margin width ignores the label markup.

## [0.103.0] - 2026-10-08 (history chart: shaded performance bands)

### Added
- `charts.history_figure(..., bands=[(label, low, high[, fill]), ...])`: shaded
  performance zones behind the bars (worst -> best, open ends run to the axis
  edge), each labelled inside the plot. Default fills red -> amber -> light green
  -> green. The history modal passes a record's optional `"bands"` through.
  Additive: no `bands` = the chart is unchanged. First user: Endurance Strength
  (RSAIP Peak Force / Rapid Force: Developing / Good / Very good / Elite).

## [0.102.0] - 2026-10-03 (brand hero: the spinning 3D Aspire badge)

### Added
- **`brand_hero(children=None, *, id, label, min_height, app)`** in `aspire_dash.components`: a full-bleed
  landing hero playing the 3D spinning Aspire Academy badge (8 s seamless loop: chrome crest, blue enamel,
  gleam, "SPORTS DEPT. · DATA ANALYTICS"). Optional `children` render under the badge (buttons, nav cards).
  Visually hidden `<h1>` carries `label`; the video is decorative (`aria-hidden`). `prefers-reduced-motion`
  shows the still poster instead.
- **Seamless at any width.** Chrome/Edge/Firefox play a TRANSPARENT VP9 WebM (alpha) over one solid hero blue
  (#002656) plus a CSS stage glow that fades to that blue. Safari ignores WebM alpha, so the helper JS hands it an
  MP4 composited over a pixel copy of the same stage gradient (BT.709-tagged), then samples the video's corner as
  that browser decodes it and paints the hero that colour (guarded: retries, and only a near-#002656 sample is
  trusted). Verified in Playwright Chromium + WebKit at 1440 and 390 wide: video playing, no overflow, edge delta
  1 level (Chromium) / 4 levels (WebKit).
- **Media in `aspire_dash/media/`** (720 px: alpha WebM 968 KB, Safari MP4 726 KB, poster JPG 45 KB), deliberately NOT in
  `assets/`: `setup_app` copies all of `assets/` into every app, so `brand_hero()` copies the three files into
  `<assets>/aspire-media/` only for apps that use it (`ensure_brand_media(app)`; idempotent, newer wins).
  `brand_media_path(name)` returns the packaged file for reports, decks and emails.
- `assets/06_brand_hero.css` (solid hero blue + stage glow, reduced-motion still, phone layout) and
  `assets/aspire_brand_hero.js` (sets `muted` + `playsinline` as ATTRIBUTES so iOS autoplays inline; React sets
  `muted` only as a property and Dash's `html.Video` has no `playsInline`).
- Render recipe: HyperFrames + Three.js project `videos/aspire-badge-3d` (redrawn vector crest, 2x supersampled).

## [0.101.0] - 2026-10-01 (chat panel: hardened + server relay)

Separate release from 0.100.0 (the app-quality kit) because the default network path changes: after upgrading, the browser
talks to the app, not the engine.

### Changed
- **`backend="relay"` is the default** for `chat_panel` / `register_chat_panel` (checklist 52, slice 2).
  The browser POSTs to the app's own server at `<requests_pathname_prefix>api/agent/ask/stream` (prefix read
  from Dash's `#_dash-config`, so it works under Connect's `/content/<guid>/`); `register_chat_panel` mounts
  that route on `app.server` and relays to `{engine_url}/api/agent/ask/stream` with `Accept:
  text/event-stream` and `Accept-Encoding: identity`, streaming the SSE bytes through unbuffered
  (`stream_with_context`, stdlib `urllib` `read1`, no new dependency). `/api/agent/chips` is relayed too.
  In relay mode `engine_url` is no longer written into the page.
- Identity comes from Posit Connect's `RStudio-Connect-Credentials` header (`{"user", "groups"}`, read via
  `site_feedback.connect_viewer`); a client-sent `user_id` is ignored when the header is present. No header
  = `anon:<browser id>` or `anonymous`. Override with `register_chat_panel(user_id_source=callable)`.
- Header controls: icon + label buttons; under 576px the labels hide and 44px icon buttons stay, so the
  sport picker, New chat and Trace sit on one row at 390px (Trace used to wrap onto its own line).
- `register_chat_panel` engine URL: `engine_url=` > `$ASPIRE_CHAT_ENGINE_URL` > the sports-api default.

### Added
- `aspire_dash.components.chat_relay`: the relay, `RateLimiter`, the done-event sniffer and the local
  backend's per-thread history.
- Audit: `register_chat_panel(audit=callable)` gets ONE event per question `{ts, user, question[:500], sport,
  thread_id, status (ok|error|aborted|incomplete|rejected), agent, tools_used, duration_ms, error, backend}`,
  agent/tools taken from the relayed done event without buffering. Default: one `chat_audit {json}` line on
  logger `aspire_dash.chat`. PII: the Connect username and the question text only.
- Guards: empty or >4000-char question = 400 with an SSE error event; over 20 questions a minute per user
  (`rate_limit=`, in-memory, per process) = 429 with an SSE error event. The JS shows that error text.
- `backend="local"`: `register_chat_panel(app, handler=fn)` runs `fn(question, history, thread_id, user)` in
  process and streams the event dicts it yields, so private data (Ask Medical's SAMS) never leaves the app.
  A handler exception reaches the browser as `handler error: <ExceptionType>` only.
- `backend="engine"` keeps the old browser-to-engine mode for local dev (no identity, no audit).
- Tests: `tests/test_chat_relay.py` (22: unbuffered relay over a real HTTP fake engine, prefixes `/` and
  `/content/abc/`, identity, audit, guards, local handler). The R4 smoke now runs the demo under
  `/content/abc/` in relay mode with the fake engine on a second port: 33 checks incl. no browser request to
  the engine origin, audit per question + log line, mobile header on one row.

#### Part 1: hardened panel (was drafted as 0.100.0 before the app-quality kit took that number)

### Added
- `chat_panel(starters=[...])`: example questions (str or `{label, question, why}`) shown as chips on an
  empty chat. The engine's "your athletes" chips (`/api/agent/chips`) still win when it has any.
- `chat_panel(welcome=...)`: empty-chat text (default given; `None` hides it).
- Stop button and Esc cancel a streaming answer (AbortController); the partial answer stays, marked "Stopped".
- Error bubble with **Retry** (re-sends the last question); **Copy** on every finished answer
  (`navigator.clipboard`, `execCommand` fallback).
- The transcript is mirrored to sessionStorage under `aspire-chat:<prefix>:<thread_id>` and re-rendered on
  reload (with `thread_scope="session"`). "New chat" clears the DOM, the stored transcript and the thread.
- Markdown: links (http/https only, `target=_blank rel=noopener`), ordered lists, italics, inline code,
  fenced code blocks. Tables sit in a horizontal-scroll wrapper with a sticky header and zebra rows.
- `window.AspireChat.stream(..., handlers, {signal})` takes an AbortSignal and calls `onAbort`; a stream
  that ends with no done/error event now reports an error. `AspireChat.send(prefix, q)` / `.stop(prefix)`.
- `tests/js/md.test.js` (node, run from pytest when node is on PATH) and the R4 browser smoke
  `tests/smoke/chat_smoke.py` against a fake SSE engine (`tests/smoke/chat_demo.py`).

### Fixed
- Enter double-fire: send refuses while a stream is in flight (input read-only, Send disabled until
  done/error/abort). The input's Dash `value` is now cleared too, so a stale question cannot be re-sent.
- Chip clicks on Safari: one delegated click listener (`event.target.closest('[data-question]')`) replaces
  the `document.activeElement` read. The `chip_click` clientside callback is gone.
- Starter chips are no longer wiped by the `last` Store's mount-time `None` event.
- Streaming re-renders are batched with `requestAnimationFrame` (one per frame, not one per token).

### Changed
- Bubble colours come from `--chat-*` CSS variables over `--aspire-*` / `--slate-*`, with `html.dark`
  overrides from `--dm-*`; no hard-coded `#004185` / `#f3f5f8` inline styles.
- "New chat" is a clientside callback (`aspire_chat.new_chat`); the messages node is owned by
  aspire-chat.js and no Dash callback writes to it. `load_chips` is now `init` (old name kept as an alias).
- `trace_text` returns `""` for an event with no trace fields (was `"{}"`).

## [0.100.0] - unreleased

The app-quality kit, promoted from the AG2026 showcase app (browser-verified there). Opt-in: apps that
do not call `setup_app(app, quality=True)` look and behave exactly as before.

### Added
- `section_tabs(tab_id, items, active=None, sub=False)`: section tabs for a page. Items
  `(label, key, children[, icon_url])`, every pane rendered. The row sticks under the sticky header,
  a `sub=True` pill row stacks under the main row, soft shadow once stuck, roving-tabindex keyboard
  (arrows, Home, End, Enter, Space; aria-selected follows), Plotly `resize` on switch, phone rows wrap.
  Optional icon per tab via CSS mask.
- `fold(title, children, open=False, icon=None)`: a collapsible section (html.Details), closed by default.
- `page_head(title, lead=None, right=None)`: the page's heading block.
- `setup_app(app, quality=True, loading_label=None)`: puts `class="aspire-quality" lang="en"` on `<html>`
  and sets `update_title=None`. Under that class: `page_head` title + lead move into the sticky top bar
  (in-page h1 visually hidden, kept for screen readers), sidebar marks the current page
  (`.active` + `aria-current`), compact page frame, skip link, landmarks, menu button name +
  aria-expanded, inert closed phone drawer, focusable table scrollers, input labels, logo/flag alt,
  solid focus rings, sidebar label contrast, 44px tap targets, branded first paint.
- Assets copied by `setup_app()` (inert without the opt-in or the new component classes):
  `05_aspire_quality.css`, `aspire_section_tabs.js`, `aspire_quality.js`.
- Scaffold (`python -m aspire_dash new`) and `templates/app_template.py` opt in; the Home page shows
  `page_head` + `section_tabs` (with pill sub-tabs) + `fold`.

### Changed
- `header()` always renders the subtitle div with id `aspire-page-subtitle` (hidden when empty, so
  headers without a subtitle look the same).
- `tests/test_scaffold_e2e.py` browser leg now runs the scaffolded app against this checkout (it was
  picking up the pip-installed aspire_dash).

## [0.99.1] - 2026-09-29

### Changed
- Squash icon redrawn bolder (thicker frame and handle, bigger ball) so it sits beside the solid Font Awesome
  icons at text size and in PDFs; PNG now 128px.

## [0.99.0] - 2026-09-29

### Added
- Asian Games set: a **Squash icon** of our own (`assets/brand/sport-icons/squash.svg` + `.png`), a long-throat
  racket and ball. Font Awesome only has a table-tennis paddle, which is what Squash showed before.
- `ag_sport_icon(sport)`: THE icon for a sport by code (`"SQU"`) or label (`"Squash"`): our own SVG where a
  sport has one, else its Font Awesome icon. `ag_sport_fa(sport)` gives the Font Awesome class;
  `ag_sport_icon_png(sport)` the PNG path for reportlab PDFs (None for Font Awesome sports).
  `AG_SPORT_IMAGES` lists the sports with their own picture.

## [0.98.0] - 2026-09-28

### Changed
- `site_feedback`: the triage grid has a **Done tick box** per request instead of the 4-way status
  dropdown (tick = Done, untick = Open; an "In progress" request is left alone unless ticked). Filters
  are Open / Done / All, with a "Done on" column. The page opens on "All" when nothing is open, so it
  never shows an empty list that hides every tick box.

## [0.97.0] - 2026-09-28

Promoted from the Development Testing Dashboard (browser-verified there, Kenny signed off).

### Added
- `combo_chart(..., boxed_labels=True)`: the "physical" style. Every column's value inside its
  top, bold navy on a white box; every secondary-axis line point's value above it, bold black on
  a box in the line colour. Pair with `categorical_x=True` so grouped labels sit over their column.
- `combo_chart(..., rounded_bars=True)`: rounded column tops, bargap .30 / group gap .12.
- `combo_chart(..., headroom=0.15)`: both y-axes fixed to `[0, max * 1.15]` (autorange off).
- `fit_yaxis(fig, values, min_span=, frac=)`: per-chart fitted y-axis, a minimum window so a
  small change is not drawn as a cliff, whole-number ends. Unlike a bare `range=`, it turns
  autorange off (`trend_rich` sets it on, which silently ignored the range).
- `pad_date_xaxis(fig, dates)`: room either side of the first/last date so end markers are
  not cut in half (ISO-string range, kaleido-safe).
- `assets/hovercard_clamp.js` (shipped to every app by `setup_app()`): shifts any hover card
  clipped by the sidebar, the sticky header or a scroll box back into view, on every page and
  in modals; the pointer hides while shifted (`.hover.hc-nudged`).

### Changed
- `hovercard_graph` direction flip treats the fixed sidebar's right edge as the left wall
  (was the window edge, so cards opened under the sidebar).

All new chart options are opt-in; defaults are unchanged.

## [0.96.2] - 2026-09-28

### Fixed
- `testing.source_ids`: skipped any path containing `site-packages`, so with aspire_dash
  pip-installed (not editable) its OWN component ids (e.g. `hovercard-tip`) were not scanned and
  `baseline_problems` reported false missing targets (found by the medical-dashboard rollout).
  The skip list now applies only to directories BELOW the scanned root.

## [0.96.1] - 2026-09-28

### Fixed
- `04_site_feedback.css` no longer sets `--sfb-bottom` / `--sfb-right` on `:root` (it loads after app
  CSS, so it overrode an app's offset); defaults now live in `var(..., 24px)` fallbacks.

## [0.96.0] - 2026-09-28

### Added
- `aspire_dash.site_feedback`: site feedback for every app. `site_feedback_button()` (once in the
  shell) is a floating Feedback pill that opens a drawer with the CURRENT page pre-picked, optional
  category chips, a comment box and Save (a bottom sheet on phones). `site_feedback_page()` is the
  triage grid: status filter, and triage users (`ADMIN_USERS`) set Open / In progress / Done /
  Won't do per request; with `inbox=read_all_feedback` admins switch to "All apps".
  `register_site_feedback(store, ...)` wires it; storage is `aspire_data.feedback.FeedbackStore`
  (aspire_data >= 0.24.0). A status change saves only the one request that changed; several changes
  = a stale page, nothing saved. Styles in `assets/04_site_feedback.css`; move the pill with
  `--sfb-bottom` / `--sfb-right`.

## [0.95.0] - 2026-09-27

### Fly toast: flies in, holds ~2.5 s, flies out; no close button (Kenny 2026-09-27)

- `fly_toast(host_id="fly-toast", trigger_id="fly-toast-trigger")` (mount once in the shell),
  `register_fly_toast(app, ...)`, `dispatch_fly_toast(header, msg, icon)` → write into the trigger
  store (`allow_duplicate=True`). Pure CSS (`.fly-toast`, reduced-motion = fade). Each payload remounts
  the toast (React key = unique ts: clock + counter, so two toasts in one ~15 ms Windows clock tick still
  both animate), so "Preparing…" then "Done" play as two clean fly-ins. Promoted from medical-dashboard.
- The dbc `toast()` / `register_toast` stay (API compatible); prefer `fly_toast` in new apps.

### Tables never cut text: DataTable + AG Grid defaults (Kenny 2026-09-27)

- `datatable_autofit(columns, data, nowrap=(), skip=())`: style kwargs for `dash_table.DataTable`.
  Each column's minWidth = its longest unbreakable piece (longest word of header or any cell; whole text
  for `nowrap` columns such as dates), capped at 280 px (longer words break, never clip); text wraps;
  the table fits the screen when it can and scrolls sideways inside its own box when it cannot.
- `aspire_datatable(..., autofit=True, nowrap=())`: on by default; Aspire brand styles still win.
- AG Grid (`aspire_grid` / `DEFAULT_COL_DEF`, `DEFAULT_GRID_OPTIONS`): `wrapHeaderText` +
  `autoHeaderHeight` (headers never cut) and `autoSizeStrategy: fitCellContents` (columns start as wide
  as their content). Opt out per grid: `grid_options_overrides={"autoSizeStrategy": {"type": "fitGridWidth"}}`.
- Checked in medical-dashboard at 1440 and 390 px: every column incl. the last visible on desktop,
  headers on one line, no page-level horizontal scroll on a phone.

## [0.95.0] - 2026-09-28

### `aspire_dash.testing`: one baseline test for every app

Kenny 2026-09-28: "make sure we have a great test suite across apps". One call per app:

    from aspire_dash.testing import baseline_problems
    def test_baseline():
        import app
        assert baseline_problems(app.app, root=".") == []

- `callback_target_problems`: an Output whose id NOTHING in the app (or aspire_dash)
  creates: the whole callback errors and the page blanks (medical Bone/Growth 2026-07-08).
  Source-aware, so components built inside callbacks are not false alarms.
- `duplicate_output_problems`: two callbacks writing one Output without allow_duplicate
  (found the real endurance Competition duplicate, 7 outputs, on first run).
- `page_render_problems`: a registered page whose layout() raises.
- `stale_cache_problems`: lru_cache on a live reader (aspire_data find_live_lru).

## [0.94.0] - 2026-09-27

### data_table auto-fit: every column sizes to its content, text is never cut

Kenny 2026-09-27: "these tables need sized to always show all text, should be dynamic,
and same across all apps". Rows were separate flexboxes, so a column could not know its
widest cell and cells ellipsis-truncated ("4d ongoing", long dates, region names).

- `data_table` renders ONE CSS grid (rows are `subgrid`s), track per column set inline:
  normal `minmax(max-content, auto)` (never narrower than its widest cell, spare width
  shared evenly), `width` = preferred size NOT a cap `minmax(max-content, <width>)`,
  `wrap` = `minmax(160px, <width|320px>)` so long text wraps instead of stretching.
- Table is at least full width and grows to its content; the -scroll wrapper scrolls
  sideways on a phone (never shrink-to-fit). The guessed `minWidth` sum is gone.
- `grow` is still accepted (API compatible) but no longer weights spare space: `fr`
  tracks in a content-sized grid equalise to the largest demand (one long wrap cell made
  every column ~460 px).
- CSS: `.aspire-data-table.is-autofit` in 00_aspire_base.css. Browser-checked at 1440 and
  390 px: 0 truncated cells, rows aligned, no page-level horizontal scroll.

## [0.93.1] - 2026-09-27

### Fix: history pop-out benchmark labels never clipped

`history_figure` sizes its right margin to the longest mean/benchmark label (was a fixed
120 px, 130 px in the pop-out), so long names like "5.8 QAF U20 standard" show in full.
The pop-out keeps the larger of 130 px and the figure margin.

## [0.93.0] - 2026-09-25

### "Data as of HH:MM" header badge + stale-cache guard in the scaffold

Apps cached live readers with `functools.lru_cache`, which never expires, so Connect
workers showed their startup snapshot for days (endurance, 2026-09-25). The fix is
`aspire_data.cache.ttl_cache` (aspire_data >= 0.22.1); this release makes freshness
visible and stops the bug coming back in new apps.

- **`data_as_of_badge(id=...)`** for `header(right_content=...)` and
  **`register_data_as_of(app, fns=())`**: shows the OLDEST still-cached fetch behind
  the screen ("Data as of 14:05", Asia/Qatar time whatever the server clock), refreshes
  every 60 s, turns amber past `stale_after` (1 h). Blank, not broken, without aspire_data.
  `data_as_of_text(ts)` is the pure formatter. CSS: `.aspire-asof` in 00_aspire_base.css.
- **Scaffold** (`python -m aspire_dash new`): header carries the badge, requirements pin
  aspire_data 0.22.1, app.py documents `ttl_cache`, and `tests/test_no_stale_cache.py`
  fails the build if an `lru_cache` reads live data (`aspire_data.cache.find_live_lru`).
## [0.92.1] - 2026-09-24

### Fix: Asian Games styles no longer reach into AG Grid tables

Six class names in `03_asian_games.css` are also AG Grid's own: `ag-cell`, `ag-input`, `ag-name`,
`ag-row`, `ag-select` and `ag-toolbar`. Their rules were written for the Asian Games section but, with
nothing to stop them, they also matched the rows, cells, inputs and selects inside every dash-ag-grid
table in any app on 0.91 or 0.92. The worst was `.ag-row { display: flex; flex-wrap: wrap; gap: 16px }`
on every grid row. Tables only looked right because AG Grid positions its cells absolutely.

- Every rule that styles one of those six names now carries
  `:where(:not(.ag-root-wrapper *, .ag-popup *))`, so it stops at the edge of a grid and its filter
  popups. `:where()` adds no specificity, so nothing else in the cascade moves.
- The class names are unchanged, so pages and apps that use them keep working.
- `tests/test_asian_games.py` fails if a rule on any of the six names is added without the guard.

Found in the Talent ID coach app, which worked around it in its own CSS; that workaround can go once
it pins 0.92.1.

## [0.92.0] - 2026-09-24

### Asian Games section in Aspire colours

`aspire_dash.asian_games` now uses the Aspire palette by default. The layout, curved wave hero and
interactions are unchanged; the purple and gold of the Aichi-Nagoya sites become Aspire blue
(`#004185`), navy (`#001d3d`), secondary blue (`#1876ab`) and Aspire gold (`#fbb800`), on the slate
neutrals from `brand.yml`.

- **`ag_shell(..., theme="aspire")`** is the new default. `theme="games"` brings back the original
  purple and gold through an `.ag-theme--games` class, so nothing is lost.
- **`AG_COLORS`** now holds the Aspire values; the original palette moved to **`AG_COLORS_GAMES`**.
- Gold used as text (page titles, medal labels) takes a darker `#c98f00` so it stays readable on the
  light page, and text on gold backgrounds (medal days, gold chips) switches to navy.
- The hero gradient, swoosh, mega-menu glass, focus rings, shadows, gradient headings and feature
  banner all read from theme variables instead of hard-coded purple.
- Dark mode uses the Aspire slate surfaces, and Dash 4 dropdowns and inputs inside the section no
  longer keep a white face in dark mode.

## [0.91.0] - 2026-09-24

### Asian Games design language (`aspire_dash.asian_games`)

A second design language that sits beside the Aspire one, modelled on the Aichi-Nagoya 2026 sites
(aichi-nagoya2026.org and results.asiangames2026.org). It covers navigation, page layouts, results
tables and filtering, athlete profiles, the medal table and the schedule. The showcase has a new
"Asian Games website design" sidebar section with six pages built on it. No existing page changes.

- **`ag_wave_hero(children, *, variant="curve", rim=True, animate=True, dip=None,
  curve_height=None)`** - the curved hero from the results site. The SVG curve (with its mobile path
  under 768px) masks a black-to-indigo gradient carrying a purple and gold swoosh that drifts slowly
  (it stops under `prefers-reduced-motion`). A thin purple-to-gold rim trails under the curve.
  `variant="rounded"` gives the 24px-corner header from the Medals and Schedule pages.
- **`ag_shell(children, *, nav_items, active, hero, ...)`** - wraps a page in `.ag-app` with the
  glass nav capsule, a disciplines mega-menu with live search, a burger menu below 1080px and the
  footer. A page inside `page_layout` that renders an `.ag-app` hides the Aspire header and drops
  the content padding through CSS `:has`, so no callback is involved.
- **`ag_results_table(columns, rows, *, table_id, sort_state, focus_noc)`** - each row is its own
  card, with sortable headers, medal edges, GR/PB chips and a highlighted focus nation. It pairs
  with `ag_unit_strip()` for heats, `ag_pill_tabs()`, `ag_filter_panel()` and `ag_records_panel()`.
- **`ag_medal_table()`** has expandable rows with a per-discipline breakdown. Alongside it:
  `ag_medal_widget()`, `ag_date_strip()` (the chosen day lifts and medal days are gold),
  `ag_schedule_unit()`, `ag_discipline_card()`, `ag_athlete_card()` and `ag_athlete_profile()`.
- One clientside callback drives every pill tab, sub-tab, heat strip and date strip, and a second
  one drives sortable headers. Both register on import. Read the values with
  `Input(ag_choice_id(group), "data")` and `Input(ag_sort_id(table), "data")`. The module is not
  imported by `aspire_dash/__init__.py`, so apps that never use it register nothing.
- `03_asian_games.css` scopes every rule to `.ag-app`, loads Outfit and DM Sans from Google Fonts and
  handles dark mode. `asian_games.js` runs the mega-menu search and the burger toggle.
- Demo pages: `/ag`, `/ag/results`, `/ag/athletes`, `/ag/medals`, `/ag/schedule` and
  `/ag/components`, on seeded sample data in which every name and mark is invented.

## [0.90.0] - 2026-09-23

### Hover-out popouts: test-history modal + rich graph hover card

Promoted the two "hover-out" popout components from the endurance-dashboard app so
every app can reuse them. Both build on the existing `aspire` Plotly template +
palette tokens, and their callbacks AUTO-REGISTER on import via Dash's global
callback registry (no `register_*` call needed).

- **`aspire_dash.charts.history_figure(series, unit=None, title=None, *,
  lower_is_better=False, benchmarks=None, last_n=12, height=360, width=560)`** - a
  test-history column chart: aspire-600 bars, a gold ring on the best test, a value
  chip boxed at each bar top, a dashed mean rule, and ggrepel-style right-margin
  mean/benchmark labels that fan out with thin leader lines when they collide (the
  `_repel_1d` helper came across too). Colours read from the palette tokens
  (`ASPIRE`, `GOLD`, `SLATE`, `SUCCESS`, `DANGER`) instead of re-hardcoded hexes.
- **`aspire_dash.components.history_modal(figures)` + `history_trigger(index,
  inner)`** - wrap any metric card in `history_trigger`, mount one `history_modal`
  per page, and a click opens the shared modal that builds the metric's
  `history_figure` on demand. The store carries only the raw series/params, so
  switching athletes does not re-serialise every figure.
- **`aspire_dash.components.hovercard_graph(figure, index, metas=None, *,
  title=None, config=None, selector=None, height=None, arrow_color=None)` +
  `render_card`** - a graph whose points pop a branded speech-bubble card (photo,
  maturation badge, headline metric + change, rows, measured date). ONE MATCH
  callback renders the card for every such graph; ONE clientside callback flips the
  card away from the screen edges so it never clips. The speech-bubble arrow colour
  is now a param (`arrow_color=`, default the on-brand `HOVERCARD_ARROW` aspire-700
  navy) instead of the source's hardcoded soft red.
- **CSS** - the `.hist-modal*` / `.hist-clickable` and `.hover-card*` /
  `.hovercard-*` rules moved into `00_aspire_base.css` as semantic classes (arrow
  belt recoloured on-brand), so both components are fully styled with no app-local
  CSS.

Kenny 2026-09-23.

## [0.89.1] - 2026-09-22

### roster_table: the standard athlete-roster / directory table

`aspire_dash.tables.roster_table` (also `from aspire_dash.components import
roster_table`) — a branded, mobile-scrolling `html.Table` for athlete rosters and
directories. It is the one table shape `aspire_datatable` / `aspire_grid` cannot do,
because its cells hold real flag IMAGES (`nationality_flag_img`) and `dcc.Link`
navigation. Column specs support `link`, `flag`, `format`, custom `cell`, `align`
and `hover`; missing values render as an en dash. Promoted from the Development
Squads roster so new apps get one standard, styled roster table.

Also promoted the `.heat-athlete-link` + `.tbl-scroll` (sticky-header scroll box)
CSS into `00_aspire_base.css` so the component is fully styled with no app-local CSS.

- **`.font-data`** — ship the data-font class the base CSS already documents
  (Inter + tabular-nums) so apps stop hardcoding `fontFamily:'Inter'` on numeric
  surfaces.

Kenny 2026-09-22.

## [0.89.0] - 2026-09-22

### Opt-in dense mode + generic identity primitives

Promoted from the padel dashboard so new data-tool apps get a tight, branded
default instead of re-hand-rolling the same helpers in per-app CSS.

- **Dense mode (opt-in).** `page_layout(..., dense=True)` adds a `dense` class to
  `.page-content` and drops the inline 24px padding so the compact CSS default
  applies. The dense scope tightens `.card`/`.budget-card`/`.athlete-card`
  (10/12px), `.kpi-tile` (6/12px), `.aspire-data-row__cell` (4/10px @12.5px,
  tabular figures), header rows and `.section-title`/`h2`. **Opt-in only —
  apps that do not pass `dense` keep the roomy 2026-05-22 defaults, so no live
  app changes.**
- **New generic components** (app-agnostic, additive): `.aspire-identity` +
  `.aspire-avatar`(`--sm`) + `.aspire-identity__name/__meta/__sub` (photo + name
  identity header); `.aspire-pill`(`--current`/`--archived`/`--gold`);
  `.aspire-cockpit` (2-col viz-left/table-right grid, collapses <900px);
  `.pct-good`/`.pct-ok`/`.pct-bad` percentile-grading text. All use existing
  brand tokens with dark-mode variants.
- Version strings realigned (setup.py + `__version__` were drifting: 0.88 vs
  0.83) — both now 0.89.0.

### Header title follows the active page (opt-in)

`setup_app(app, page_title=True)` makes the sticky header's title auto-update to
the ACTIVE page's registered `name` on navigation. Pages then drop the in-canvas
`H2` title (it was duplicated in the header and wasted vertical space). `header()`
now always renders the title div with `id="aspire-page-title"` (empty when no
title), and the callback matches the pathname against each page's `relative_path`
so it works locally and behind a Connect subpath. Opt-in — default `False` keeps
existing apps unchanged. New-app default going forward. Kenny 2026-09-22.

Kenny 2026-09-22.
## [0.82.0] - 2026-09-14

### athlete_banner: true decimal age from DOB

When a `date_of_birth` is passed, the banner now computes the decimal age to today
(e.g. 18.4y) instead of showing `.1f` of a passed integer age (a misleading
"18.0y"). Falls back to the passed `age` when there is no DOB. The age-group pill
uses the same derived age. Kenny 2026-09-14.

## [0.81.0] - 2026-09-14

### athlete_banner: bigger, bolder, more spaced

Typography bump (Kenny 2026-09-14): larger avatar (52px), name to 22px/800 with a
touch of letter-spacing, event chip to 14px/800, meta row to 14px/600 with wider
gaps, and roomier card padding. No API change.

## [0.80.0] - 2026-09-14

### Nationality flags: accept ISO 3166 alpha-3 codes (SAMS), not just IOC

`nationality_flag` / `nationality_flag_img` now map both the IOC codes (KSA, IRI,
NGR, PLE, SUD...) AND the ISO 3166-1 alpha-3 codes SAMS actually emits (SAU, IRN,
NGA, PSE, SDN, DZA, ...). Aspire's athlete feed is ISO3 while world-athletics data
is IOC, so an app should not have to know which it holds. Fixes missing flags for
Iran / Sudan / Nigeria / Palestine on SAMS-fed rosters.

## [0.79.0] - 2026-09-14

### Fly-out picker shell + athlete_banner single-Target fix

- **`aspire_dash.athlete` fly-out picker shell** (`flyout_trigger`, `flyout_canvas`,
  `register_flyout`, `flyout_open_id`, `flyout_canvas_id`): a lean "trigger button +
  slide-in Offcanvas" the caller fills with its OWN controls (a group filter, a
  clickable roster list). Distinct from `athlete_picker()` (the full SAMS
  sport-cascade + search picker that owns its data): this is a bring-your-own-content
  pop-out for apps that already have roster/list callbacks and just want the fly-out
  mechanics (open on a trigger, close on a pick). Ids derive from a `prefix` so an app
  can mount several. Promoted from development_dashboard's "Choose athlete" pop-out.
- **`athlete_banner` fix**: passing both `is_target=True` and `pathway="Target"` (the
  same fact from two fields) rendered TWO "Target" chips. Now the gold Target chip
  (with its star icon) is the single source of truth; the pathway chip renders only
  when it says something the gold chip doesn't (e.g. "Future Target").

## [0.78.0] - 2026-09-14

- **`athlete_banner`** thin identity banner + `nationality_flag` (emoji) /
  `nationality_flag_img` (flagcdn PNG, renders on Windows where flag emoji do not) +
  `athletics_age_band` (U16/U18/U20/Senior). The banner shows the flag as an IMAGE.

## [0.77.0] - 2026-09-14

- **`athlete_banner`** first cut (thin identity banner) + `nationality_flag`.

## [0.76.0] - 2026-09-12

### Search, help and grid-filter patterns promoted from the Data Explorer app

Four additive pieces proven in the Aspire Data Explorer (Connect `c49dfe40`) this week, lifted
into the library so any data app gets them in one import. Nothing existing changes.

- **`aspire_dash.grid_filters`**: `from_grid_model(filterModel, valid_columns)` turns dash-ag-grid's
  filter model (text / number / date, AND/OR per column, blank/notBlank, v31 + legacy condition
  forms) into clauses; `compile_where_report(clauses, valid_columns) -> (where, warnings)` emits a
  safe AND-joined MySQL WHERE (column allowlist, escaped literals, bare identifiers so the Sports
  API's REST `where` guard accepts it, backticks only for odd names + `needs_tool_route`) and NAMES
  every dropped clause; `sentence(clauses)` reads a filter back in plain words; `sort_from_grid(columnState)`.
  Ops: = != > >= < <= contains / not contains / starts with / ends with / in / not in / between /
  is empty / not empty; range ops accept ISO dates.
- **`aspire_dash.viewstate`**: `encode(filter_model, picks, sort_col, sort_desc)` /
  `decode(token)` / `column_state(...)`: a compact, tolerant URL token (`?v=`) that reopens the
  same grid view for a colleague.
- **`components.help_drawer / help_button / welcome_modal / register_help`**: a right-side help
  panel (no backdrop) with "How do I…" accordion, grouped example links, pointers + contact; a
  header Help button; a first-visit welcome remembered per browser; callbacks in one call.
- **`components.search_box / search_hit / search_hit_id / hit_list`**: debounced search input +
  results container, and one clickable hit row with a pattern id so a single callback handles
  clicks from results, recents and examples alike.

Tests: `tests/test_grid_filters*.py`, `tests/test_help_search_viewstate.py`.

## [0.75.0] - 2026-08-30

### `chat_panel` + `register_chat_panel` + `assets/aspire-chat.js` (M7: the chatbot in any app)

`from aspire_dash.components import chat_panel, register_chat_panel` gives an app a working chat page on the
LangGraph sports engine in one import: streaming answers (`POST /api/agent/ask/stream`, SSE, driven client-side
by `aspire-chat.js` so the Dash server proxies nothing), suggestion chips from the engine's done event, thread
continuity (`dcc.Store` session or memory), a sport picker or a pinned sport, and a Trace toggle showing agent,
tools and usage. `aspire-chat.js` also exposes `window.AspireChat.stream(engineUrl, body, handlers)` for React/Next
pages (the Vercel chatbot). Pure helpers `chips_from_done`, `trace_text`. Tests: tests/test_chat_panel.py.

## [0.74.0] - 2026-07-18

### `aspire_dash evaluate` - live-app critic CLI (dev tool)

New `python -m aspire_dash evaluate <url>` subcommand: a thin wrapper that runs the
framework-agnostic live-app critic (`evaluate_web.py`, from the /software-design harness)
against a RUNNING Dash OR Next.js app. Drives system Chrome, scores a rubric (renders /
runtime / mobile-overflow / tap-targets / interaction), exit != 0 unless all pass so a Stop
hook can gate a build loop. Dev/CI only; no deployed-app behaviour changes. The critic core
lives in the harness (a Next.js app can't import a Dash lib); set `ASPIRE_EVALUATE_WEB` to
override its path.

## [0.73.0] - 2026-07-08

### Chart + tab + table patterns promoted from the Development Testing Dashboard

Seven battle-tested visual patterns, proven in-app this week, lifted UP into the
library so every report-port app inherits them. All additive; existing callers
render unchanged unless they opt in, except the two clearly-flagged default
improvements below (`aspire_tabs` variant, two-line date ticks).

- **Bar value labels on `report.combo_chart`.** New `bar_labels` param prints each
  column's value ABOVE the bar, independent of the line's `label_mode`. `None`
  (default) = legacy behaviour unchanged; `True` = every column labelled in a pop
  navy (`bar_label_color`, default `#004185`) with reserved top headroom so the
  outside labels are never clipped; `False` = no column labels. New constant
  `COMBO_BAR_LABEL = "#004185"`.
- **Categorical-date x-axis for clustered columns** (the big one). New public
  `report.categorical_date_axis(fig)` + `report.date_categories(stamps)`, and a
  `categorical_x=True` opt-in on `combo_chart`. On a datetime x-axis Plotly sizes
  every bar to the smallest date gap, so unevenly spaced tests render as skinny
  slivers; converting to evenly-spaced categories (with two-line month/year
  labels) fixes it and matches the original PBI clustered-column look. No-op on
  non-date axes, so it is safe to call unconditionally.
- **Two-line month/year date ticks** (`DATE_TICK_FORMAT = "%b<br>%Y"`) are now the
  default x-tick format for the time-series charts `report.trend_rich` and
  `report.multiline_chart`, via a new `date_ticks=True` param on each. Set
  `date_ticks=False` for the bare axis. **Minor visual change** to existing
  `trend_rich`/`multiline_chart` callers on this bump: date ticks now read
  "Mar / 2026" over two lines.
- **`report.apply_break(fig, values, *, pad=0.12)`**: focus a growth-curve y-axis
  on its data (not anchored at 0) and draw a small `//` axis-break glyph at the
  base. Degrades safely for 0 / 1 / all-equal points.
- **`report.add_injury_markers(fig, dates, labels=None)`**: reusable red-X
  event-marker primitive on a hidden overlay axis, so markers never disturb the
  primary (or secondary) y-range. Pass category labels as `x` on a categorical
  chart.
- **Segmented "pill" tab bar for `aspire_tabs`.** New `variant="pill"` (now the
  **default**): a light slate band container with a filled navy pill for the
  selected tab, so the bar reads as a distinct control instead of a thin
  underline. `variant="underline"` reproduces the exact pre-0.73 look. CSS
  `.aspire-tabs` in `00_aspire_base.css` folded to the pill; the underline is kept
  as the `.aspire-tabs--underline` modifier. **Fleet-visible change:** every app
  calling `aspire_tabs()` inherits the pill on this bump unless it passes
  `variant="underline"`.
- **First-class tooltips on `aspire_datatable`.** New explicit `tooltip_header=`,
  `tooltip_data=`, `tooltip_duration=` params forward straight to the underlying
  `dash_table.DataTable` (no more routing them awkwardly through
  `style_overrides`). Duration is only forwarded when a tooltip is set.

26 new tests across `tests/test_report_charts.py`, `tests/test_tabs_variant.py` and
`tests/test_datatable_tooltips.py` (deterministic, no network).

## [0.72.0] - 2026-06-30

### Re-skinnable without a fork — `ASPIRE_BRAND_PATH` + palette-linked components

aspire_dash can now be fully re-branded (e.g. a Ruwwad maroon/gold theme) by an
override `brand.yml`, with **no fork and no colour merge conflicts** on future
bumps. Two parts, both **backwards-compatible** (an Aspire-brand app is
byte-identical except one imperceptible topnav wash shade):

- **`ASPIRE_BRAND_PATH` env var** (`theme.py`): point at your own `brand.yml`
  (same schema, different values) and every `theme.*` constant + inline style
  follows it. Read at import time, so set it before the first `import
  aspire_dash`. Unset → the bundled Aspire brand, exactly as before.
- **Palette-linked components**: a sweep replacing hardcoded Aspire-blue
  literals with palette references so they follow the brand instead of staying
  blue under a re-skin —
  - `nav.py`: topnav bar bg/border, `sidebar()` logo-chip default gradient.
  - `00_aspire_base.css`: `.topnav-link.active`, `.btn-primary` gradient,
    `.zone-aspire` fill, hover/glow elevation tokens, avatar gradient.
  - `cards.py` / `feedback.py` / `print_export.py` / `viz.py` / `v12_helpers.py`:
    primary text, loading spinner, PDF header, gauge fills, metric-ring defaults.

  Every swap resolves to the identical hex for the Aspire brand. A `--blue-*`
  scale, `.badge-blue`, and the palette_lab demo sandbox stay intentionally blue.

Pairs with the `ruwwad_brand` companion package (Ruwwad `brand.yml` + a
late-sorting `99_ruwwad.css` for the CSS `:root` layer + logo/favicon).

## [0.71.0] - 2026-06-23

### Percentiles render as whole-number ordinals

`percentile_badge` (table) and the `percentile_age_chart` mark hover now show the
percentile as a whole-number ordinal: `63.8` -> `64th`, `21` -> `21st`,
`92` -> `92nd` (was `63.8th` / `92th`). New `sports.ordinal(n)` helper (rounds +
correct st/nd/rd/th suffix), reusable on its own.

## [0.70.0] - 2026-06-23

### percentile_age_chart — age-band PB percentile on the marks

Pairs with `aspire_data.benchmarks.best_pb_by_ageband(with_percentile=True)`:
feed one best-PB-per-age-band point (each carrying its Power-of-10 `percentile`)
as `marks=` and the chart now reads "where is this athlete for their age?" at a
glance.

- **Star sizes scale with percentile** — each age-band PB star grows with its
  percentile (best-for-age = biggest star, weaker ages = small), so the age at
  which the athlete was most exceptional pops out. Sizing by percentile, not raw
  mark, is the point: raw marks just grow with age.
- **Hover surfaces the percentile** (hover-only, no chart clutter):
  `PB: 6.50 at age 17 · 65th pct`. Works alongside `value_format="time"`.
- New **`pct_col`** param (default `percentile`); per-series `pct_col` too.
- Fully backward-compatible: marks without a percentile render exactly as before
  (uniform star, no suffix). 4 tests in `tests/test_percentile_chart.py`.

### `sports.benchmark_table` — the tabular age-band benchmarking view

The table companion to the chart, consuming the SAME
`best_pb_by_ageband(with_percentile=True)` rows: one row per Power-of-10 age band
with the band range, best mark, when it was set, the result count, and the band
percentile as a tier-tinted pill.

- **`benchmark_table(rows, *, value_format=None, value_label="Best PB",
  show_tests=True)`** — pure composition over `data_table` + `color_badge`, so it
  inherits the responsive scroll + brand styling with NO new CSS. `value_format`
  ("time" / callable / 2dp) formats the mark column.
- **`percentile_badge(pct)`** — tier-tinted percentile pill (gold>=90, green>=75,
  blue>=50, amber>=25, red below; neutral em-dash when missing), reusable on its
  own. Tones from `theme.SEMANTIC_PALETTE`. 5 tests in
  `tests/test_benchmark_table.py`.

## [0.69.0] - 2026-06-23

### percentile_age_chart — elite ceiling + cleaner layout
- **`elite_line` (default `100`)**: draws a dashed gold "100th percentile (elite)"
  line on top of the corridor when the bands carry a `p{elite_line}` column — the
  world-class target the athlete's gold marks are chasing. Safe to leave on for
  population-derived bands that stop at the 90th (skipped when absent). Pairs with
  `aspire_data.benchmarks.standard_bands`, which now emits `p100` from the
  historical Oracle norms (`aspire_data_event_percentiles`).
- **`x_range`**: focus the age axis (e.g. `(8, 26)`) so a youth athlete's marks
  and the steep part of the corridor fill the chart instead of the senior plateau.
- **Legend moved below the plot**: a top legend with up to 6 entries collided with
  the title; it is now a centred horizontal row under the x-axis label.
- Benchmarking demo page: High Jump bands carry `p100` to show the elite line, and
  a new section documents the production path (`benchmark_inputs` / `standard_bands`
  reading the Oracle historical norms).

## [0.68.0] - 2026-06-22

### Added

- **Benchmarking** demo section (`demo/pages/benchmarking.py`): the home of the
  performance-vs-age visual.

### Changed

- `plots.percentile_age_chart` upgraded into a sport-agnostic benchmarking chart
  (builds on the initial version):
  - Athlete marks connect into a progression trajectory line; supports ONE
    athlete or a list of series to compare a squad. Column mapping
    (`age_col` / `value_col` / `pb_col`) connects data of any shape.
  - `lower_is_better` reverses the axis for time events so faster sits at the
    top; `value_format="time"` (or a callable) renders the axis ticks and hover
    as an athletics clock (110.0 -> "1:50.00") on round tick values.
  - Any number of `reference_lines` (qualifying standards, world / continental /
    championship records) auto-colour with legible chips on alternating sides;
    `overlays` (plural) for several comparison curves. `bands` is now optional.
- New `plots.age_percentile_bands(population, ...)` builds the percentile
  corridor from raw population marks (PERFORMANCE percentiles: p90 = better than
  90% of peers, in either direction). New `plots.format_time` helper.

## [0.67.0] - 2026-06-21

### Added

- `sparkline_tile` gains composable, backward-compatible modifiers, promoted from the
  endurance-dashboard tile consolidation (one tile now replaces five per-page tile
  treatments):
  - `accent` (aspire | secondary | gold | success | danger | neutral): a thin left-edge
    accent for group identity.
  - `zone` (green | yellow | red): reuses the universal `.zone-*` tint and colours the
    value to match, for asymmetry / status tiles where colour carries meaning.
  - `delta_tone` (good | bad): colours the delta independent of its arrow direction, so a
    lower-is-better metric can show a down-arrow in green.
  - `unit` and `sub`: a small unit suffix after the value and a muted sub-line.
  - An empty/falsy `series` now renders a dimmed empty-state tile (no chart) instead of
    erroring, so a no-data metric can collapse gracefully.
  An old `sparkline_tile(label, value, series, ...)` call renders exactly as before.
  New CSS: `.sparkline-tile.accent-*`, `.sparkline-tile.zone-* .spk-value`, `.spk-unit`,
  `.spk-sub`, `.sparkline-tile.is-empty`.

## [0.66.1] — 2026-06-18

### Changed

- `combo_chart` / `multiline_chart` gain a **`label_mode`** arg (`"last"` default,
  `"all"`, `"none"`). Default now labels only the latest point of each series —
  declutters long longitudinal series (overlapping data labels); hover still shows
  every point. Pass `label_mode="all"` for the old every-point behaviour.

## [0.66.0] — 2026-06-18

### Added

- **`report.combo_chart` + `report.multiline_chart`** — PBI-style charts promoted
  from the Development Testing Dashboard "Longitudinal Physical Data" port.
  `combo_chart(bars, line, left_unit, right_unit)` = dual-axis combo (grouped
  columns on the primary y + a line on the secondary y, e.g. test values with a
  paired index/power/force line); `multiline_chart(series, unit)` = multi-series
  line. Defaults match the PBI (teal columns `#01B8AA`, gold line `#F2C80F`, navy
  labels), reuse `_TREND_LAYOUT` (Poppins), and label both axes. Reusable for any
  PBI combo-chart port.

## [0.65.0] — 2026-06-17

### Added

- **Shared maturation / growth colour rules** in `anthropometric` (matched to the
  Power BI Development Testing Dashboard): `mat_status_colour`, `pah_colour`,
  `growth_colour`, `weight_change_colour` + `MAT_COLOUR_{GREEN,AMBER,RED}` /
  `GROWTH_RED_CM` (7.5) / `WEIGHT_RED_KG` (9). Circa-PHV / 90–95.99 %PAH = red
  (peak height velocity); ≥96 green; 85–89.99 amber; Pre-PHV / sub-threshold →
  none. So every app shades maturation status, %PAH, 12-mo growth and 12-mo
  weight change identically.

## [0.64.0] — 2026-06-17

### Changed

- **`aspire_datatable` now centres values by default, with the first column
  (name / label) left-aligned** — the Aspire table convention. Headers match
  (centre, first-column left). Callers left-align a different column (e.g. when
  column 0 is a rank `#`) by appending a `style_cell_conditional` rule.
- **`style_overrides` conditional lists now APPEND to the defaults** instead of
  replacing them — so passing `style_data_conditional` no longer silently drops
  the zebra-row striping / totals-row styling (latent bug), and
  `style_cell_conditional` adds to the default alignment.
- **`aspire_datatable` `filter_` now defaults to `False`** — the native filter
  row (input boxes under the headers) is off unless a table opts in. Cleaner
  default; pass `filter_=True` to restore it.

### Fixed

- **DataTable column-header text vanished on hover** — `th:hover` lightened the
  header to `#eef2f7` while the header text is white (blue header), so labels
  disappeared. Hover now darkens to `#003566`, keeping the text readable.

## [0.63.1] — 2026-06-16

### Fixed

- **`trend_rich` hover text was invisible** — `hoverlabel` set `bgcolor="white"`
  with no font colour, so the tooltip text rendered white-on-white. Set
  `font_color="#0f172a"`.
- **`trend_rich` zone labels now sit OUTSIDE the plot** in the right margin
  (xref=paper, coloured per zone) instead of overlapping the data at the right
  edge; the right margin widens to ~88px when `zones` are present.

## [0.63.0] — 2026-06-16

### Fixed

- **`sports.data_table` is now responsive** — a wide table (many columns) used to
  *shrink-to-fit* on a narrow viewport, cramming 10 columns into "Ve/D/SE/W/G…"
  with every cell ellipsis-truncated (shipped broken in 0.60-0.62; caught on the
  live Fencing Reports app at laptop+sidebar / tablet / mobile widths). The
  builder now gives the table a `min-width` (sum of per-column minimums) and
  wraps it in a `.aspire-data-table-scroll` horizontal-scroll container, so
  narrow screens **scroll** instead of truncating. **Note: the return is now a
  scroll wrapper around the `.aspire-data-table` div** (one extra nesting level).
  Verified with desktop + tablet + mobile screenshots. +3 tests (14 total).

## [0.62.0] — 2026-06-16

### Fixed (fleet-wide hardening)
- **`setup_app()` now eagerly registers the optional component libs** that
  aspire_dash lazy-imports inside helpers (`dash_ag_grid` in tables/v12_helpers,
  `dash_svg` in viz). Dash 4.x raises `ImportedInsideCallbackError` when a
  component library is FIRST imported during a callback — so any app that builds
  a grid/svg *inside a callback* (first-touch) would crash on Dash 4.x. Importing
  them at setup time (startup, before any callback) fixes every consumer app at
  once; guarded so a missing optional dep doesn't break `setup_app`. Surfaced by
  the component-showcase demo on Dash 4.1.0.

## [0.61.2] — 2026-06-15

### Fixed
- Scaffolder (`aspire-dash new`): generated `deploy.sh` / `deploy.bat` / README used
  `--entrypoint app.app`, which Connect reads as a package path (`app/app.py`) and
  rejects for the flat `app.py` the scaffold creates. Now emits the correct
  `--entrypoint app:app`. (Cost two failed deploys before diagnosis on padel_scout.)
- **`aspire_dash new` scaffold `.gitignore` now uses an allowlist** instead of a
  brittle named denylist. `setup_app()` copies the whole shared asset tree
  (CSS, logo, `brand/**`, JS, `body-bodymap.svg`, …) into `assets/` on every
  boot; the old template only ignored 6 files, so `brand/**` and any
  library-added asset got committed and produced version churn that never
  reflected runtime (Connect regenerates from the pinned library). Template is
  now `assets/*` + `!assets/10_app.css` — only app-owned assets are tracked.

## [0.61.0] — 2026-06-15

### Added (promoted from the Fencing Reports migration)

- **`sports.data_table` gains `row_class=callable(i, row) -> str`** — apply extra
  class(es) per row (e.g. `"is-dim"` to fade a competition whose report isn't
  available yet). New CSS `.aspire-data-row.is-dim { opacity: 0.6 }`. Also
  formalises the `wrap` (multi-line cell) + float `grow` column options added
  for the fencer-search table.

## [0.60.0] — 2026-06-15

### Added (promoted from the Fencing Reports migration)

- **`sports.data_table(columns, rows, *, highlight=…)`** — assembles a hover/
  highlight data grid from the existing `.aspire-data-row` family, with
  per-column alignment + width and an optional focus-row predicate. Replaces the
  hand-rolled `html.Div` tables (with an inline `style={}` on every header/cell)
  and the brittle `div[style*="borderRadius: 8px"]` CSS selectors in the sport
  report apps. Composes the same classes as the existing `sports.data_row()`
  primitive. New CSS: `.aspire-data-table` card-like wrapper in `00_aspire_base.css`.

### Fixed

- **`kpi_tile` / `kpi_strip` no longer crash on non-numeric values.** The value
  was unconditionally formatted with `f"{value:,.0f}"`, so any string (a rank,
  country, week label, "sweet spot") or decimal passed as text raised
  `ValueError: Unknown format code 'f' for object of type 'str'` at render. Now
  numbers are thousands-grouped as before and pre-formatted strings render
  verbatim. Surfaced by the aspire-squash-pulse ranking/Firstbeat cards.

## [0.59.0] — 2026-06-15

### Added (promoted from the Table Tennis Player Career report)

- **`sports.rank_pill(rank)`** — world/leaderboard rank pill: gold for top-10,
  blue for top-50, grey beyond, em-dash for missing (None/NaN/NA). Distinct from
  `placement_badge` (event podium, where 1/2/3 are the medals) — this is for a
  *world ranking* number. CSS: `.rank-pill .rank-top10/.rank-top50/.rank-other/
  .rank-na` in `00_aspire_base.css`, styled to match the placement-badge family.

## [0.58.0] — 2026-06-15

### Added (promoted from DASH_Vyntus)

- **`sports_science.lactate_curve(..., markers=)`** — optional threshold-speed
  vertical guides: a list of `(speed, label, color)` (LT1/LT2/FBLC/Dmax computed
  elsewhere) drawn as dashed vlines with top labels. Saves apps hand-adding
  `add_vline` after the curve.
- **`components.print_export.identity_columns(athlete, test_date)`** +
  **`identity_filename_slug(athlete, suffix)`** — stamp SAMS identity
  (Player_ID/MRN/Athlete/Sport/DOB/Age/Test_Date) on every exported row and name
  the file after the athlete (companions to `send_export`). Every picker-stamped
  export re-rolled these.

## [0.57.0] — 2026-06-11

### Added

- **`aspire_dash.sports_science.lactate_curve`** — incremental step-test
  chart: speed (x) vs blood lactate (left y) and heart rate (right y,
  dashed), one curve per test date, click a legend date to toggle both
  its lactate + HR lines (shared legendgroup). Latest test boldest with a
  soft fill; **large white-bordered circular points**; **no zone bands**;
  emphasised LT2 (4 mmol) guide line. Returns `dcc.Graph` (or the
  `go.Figure` with `as_graph=False`). First consumer: endurance /physiology.

### Changed

- **`rotating_stat` glow-up (v0.57)** — gradient panel + gradient accent
  rail + radial watermark, bigger value (size-scaled), delta as a pill chip
  ("▲ +1.4 vs last"), inline unit, active-dot highlight. New `size=`
  arg ('sm'/'md'/'lg') caps width so it reads as a solid panel, not a thin
  column or full-bleed stripe. CSS-only; back-compatible API.

## [0.56.0] — 2026-06-11

### Added

- **`aspire_dash.v12_helpers.rotating_stat`** — auto-cycling KPI card:
  flips through 2-6 metric faces with a pure-CSS 3D rotateX (no
  callbacks/intervals), pauses on hover, honours prefers-reduced-motion.
  CSS: `.rotating-stat` block in `00_aspire_base.css` (keyframes
  `rs-cycle-2..6`, visible window = 1/N of the loop). First consumer:
  endurance-dashboard physiology page (lactate markers: vVO2max,
  LT2 @4mmol, LT1, Peak VO2, La max).

## [0.55.0] — 2026-06-11

### Added — `viz.ref_band_grid` (reference-band heatmap grid)

Compact entity × metric heatmap, optionally grouped — a whole-squad at-a-glance
scan. Promoted from `development_dashboard`. Domain-agnostic: the **caller**
computes each cell's band colour (ref ranges, percentiles, z-scores, RAG), the
library renders a sticky-first-column grid with group header rows + a swatch
legend. `.heat-*` classes added to `00_aspire_base.css` (sticky athlete column,
hover zoom, navy group rows). Only data-driven cell colours stay inline.

## [0.54.0] — 2026-06-11

### Added — `report.trend_rich` polish: zone shading + PB markers

- `zones=[{y0,y1,label,color}, …]` — shaded horizontal bands with edge labels
  (the "wow" layer for maturation/load charts). Ships `report.PHV_ZONES`
  (Pre/Approaching/Circa/Post-PHV at 85/90/95.1) for %-predicted-adult-height
  trends. Bands render `layer="below"` at 7% opacity.
- `pb_mask=<per-point bool>` — gold ★ markers on personal-best points.
- (When `zones` set, the area fill is dropped so the bands read cleanly.)

## [0.53.0] — 2026-06-11

### Added — `report` module: PBI-style report shell + rich-hover trend

Promoted from `development_dashboard` (the Power BI report port). For apps that
port/replicate a Power BI report layout:

```python
from aspire_dash.report import (report_page, report_band, athlete_rail,
                                report_card, report_grid, trend_rich)
```

- `report_page(title, content, rail=, subtitle=)` — navy title band (Aspire logo,
  gold underline) + optional left rail + content. CSS: `.report-band`,
  `.report-body`, `.report-rail`, `.report-content` in `00_aspire_base.css`.
- `athlete_rail(photo_el, *controls, labels=)` — PBI slicer column (photo +
  labelled pickers).
- `report_card(label, value, sub=, accent=)` — PBI value card (uppercase label,
  big tabular value, top accent stripe). `.report-card`.
- `report_grid(items, cols=2|3|4|6)` — responsive grid (`.report-grid-N`,
  collapses 2-col on tablet, 1-col on phones).
- `trend_rich(dates, values, unit, color=, context=, reverse=, band_lines=)` —
  spline trend, branded area fill, and a **rich hover** where `context=
  {label: series}` adds athlete-state lines to the tooltip (the PBI custom-
  tooltip pattern, e.g. maturation status + height at each test). `reverse=True`
  for lower-is-better metrics; `band_lines` for PHV-style reference thresholds.

All styling is semantic classes (no inline styles) per the v0.45–0.48 rule.

## [0.52.0] — 2026-06-11

### Added — `sports.match_card()` (head-to-head result card)

Ported from the **SAMS** web app's `.match-card` (recon 2026-06-11) and
re-branded to Aspire navy/gold + Poppins. Sport-agnostic scoreline card for
TT / squash / padel / fencing / tennis report apps — the one card pattern SAMS
had that the library lacked.

```python
from aspire_dash.sports import match_card
match_card(
    {"name": "Abdulla Al-Tamimi", "country": "QAT", "sets": [11,9,11,11], "total": 3},
    {"name": "Mohamed Samir",     "country": "EGY", "sets": [8,11,7,9],   "total": 1},
    title="Qatar Squash Open 2026",
    meta=[("fa-solid fa-location-dot", "Doha"), "Quarter-Final"],
    tags=["PSA World Tour", "2026-03-14"],
)
```

- **Outcome inferred** from totals (win = emerald left-accent + score, loss =
  red, else Aspire-navy); override with `outcome=`/`score=`.
- **Per-set winner shading** computed automatically (focus set > opponent set
  → bold). `focus` competitor is bolded with a brand accent.
- Avatar = photo if `photo=` given, else navy initials chip; inline flag emoji
  from IOC/ISO code (`_flag_emoji`). Dark-mode rules included.
- New semantic classes in `00_aspire_base.css` (`.match-card`, `__header`,
  `__score`, `__players`, `__player`, `__sets`, `__set.is-won`, `__total`,
  `__outcome`, `__tag`; `.is-win/.is-loss/.is-neutral`). No inline styles.
- Ships `assets/no-image-player.png` (SAMS athlete-photo fallback).
- Forge prototype `tools/forge/match_card.html`; 5 pytest cases
  (`tests/test_match_card.py`).

## [0.51.0] — 2026-06-11

### Changed — all library athlete-card photos lazy-load by default

The five photo-rendering avatars (`athlete_card`, `athlete_card_rings`,
`athlete_card_v2`, `athlete_card_compact` in v12_helpers + `athlete_avatar`
in athlete.py) now render via `lazy_img` — every app using library cards
gets viewport-deferred SAMS photo loading with ZERO app changes.
WHOOP-dashboard validated the pattern (v0.50.0) before this default flip.

- `lazy_photos.js` gains a `beforeprint` handler: printing force-loads any
  still-deferred photos so print/PDF output never shows placeholders.
- Initials fallbacks unchanged; only the photo path defers.

## [0.50.0] — 2026-06-10

### Added — lazy_img: lazy-loading athlete photos

`v12_helpers.lazy_img(src, alt=, className=, style=, placeholder=)` — an
`html.Img` that fetches only when scrolled near the viewport. Dash 4.1's
`html.Img` rejects the native `loading="lazy"` prop, so this renders the
photo URL as `data-src` (legal wildcard prop) and the new shipped
`assets/lazy_photos.js` (IntersectionObserver, 300px root margin, with a
MutationObserver for Dash client-side re-renders) swaps it into `src`.
1×1 transparent gif placeholder avoids the broken-image flash.

Use for athlete-photo grids: 36 SAMS blob fetches on page load become only
the visible handful. First consumer: whoop_coach_dashboard.

## [0.49.0] — 2026-06-10

### Added — responsive sidebar: off-canvas drawer below 1024px (phones + iPads)

Sidebar apps finally work on phones and iPad portrait. Breakpoint design:
**≥1024px** (desktop + iPad landscape) keeps the fixed sidebar and the
existing collapse toggle, unchanged. **<1024px** (phones + iPad portrait)
the sidebar becomes an off-canvas drawer: hamburger opens it OVER the
content with a dimmed backdrop; backdrop tap / nav-link tap / Escape /
rotating past the breakpoint all close it.

- Was: `display:none` under 768px — **no navigation at all on phones**;
  iPad portrait lost 220px of an 810px screen to the fixed bar.
- `sidebar_toggle.js` grew a `matchMedia('(max-width:1023px)')` branch;
  the backdrop element is JS-injected — zero consumer-app changes needed,
  `setup_app()` ships both files on next redeploy.
- New classes: `.sidebar-mobile-open`, `.sidebar-backdrop` (+ `.is-visible`).
- `.page-content pre { max-width:100%; overflow-x:auto }` — code blocks
  scroll in their own box instead of widening the page.
- Demo home + layouts pages made wrap-friendly at phone widths.
- R4 smoke (390 / 810 / 1280): drawer open/close via hamburger, backdrop,
  nav-tap and Escape verified; desktop collapse regression-checked; zero
  horizontal overflow on the smoke path.

## [0.48.1] — 2026-06-10

### Fixed — pandas/numpy declared as runtime deps

`stats.py` (new in 0.48.0) and `timeseries.py` import numpy/pandas at
module level, but neither was in `install_requires` — a fresh
`pip install aspire_dash` crashed on `from aspire_dash.stats import …`
(caught by the CI fresh-clone import smoke). pandas (which pulls numpy)
is now a declared dependency; the `test` extra carries it too so the
pytest jobs stop relying on the runner's hand-picked list.

## [0.48.0] — 2026-06-10

### Changed — v12_helpers residual glow-up (forge loop, slice 4 of 4 — DONE)

The module was already class-first; this ports the stragglers. APIs
unchanged. Completes the 4-module legacy inline-style sweep
(sports → viz → anthropometric → v12_helpers).

- **`.card-link`** — one generic link-wrapper class replaces 4 copies of
  `{"textDecoration": "none", "color": "inherit"}` across athlete_card /
  athlete_card_rings / athlete_card_v2 / athlete_card_compact.
- **`.amc-avatar`** (+`--md`, `--initials`) — the photo-or-initials avatar
  was duplicated verbatim in two cards (40px / 44px); now one family.
- **`metric_ring`** — `.metric-ring__*` structure; ring size + tone-driven
  value colour stay inline. `.amc-body` / `.amc-rings` for the card layout.
- `date_toolbar` calendar icon styled via `.dt-display i` rule.
- 4 new class-contract tests (tests/test_v12_glowup.py).

Genuinely data-driven inline styles are KEPT by design throughout the
module: delta/trend colours, progress-stack segment widths, tracker cell
colours, graph heights, asymmetry bar widths, glass-card padding.

### Fixed

- `.amc-rings` now wraps (`flex-wrap`) — ring rows no longer overflow
  athlete cards on narrow screens.
- Demo `/v12` page: fixed `repeat(N, 1fr)` grids → `repeat(auto-fit,
  minmax(220px, 1fr))`; standalone metric_ring row wraps; AG Grid example
  wrapped in an overflow-x container; repaired mojibake in section headers.
- KNOWN (pre-existing, demo-only): AG Grid's absolutely-positioned header
  containers still inflate `document.scrollWidth` by ~112px at a 390px
  viewport on `/v12`. Grid scrolls correctly inside its own box; needs its
  own investigation before any blanket `.ag-*` CSS (16 consumer apps).

## [0.47.0] — 2026-06-10

### Changed — anthropometric.py glow-up (forge loop, slice 3 of 4)

The 3 HTML-rendering components ported to semantic classes (v0.47 CSS
section); Plotly figures (somatochart, growth_chart, zscore_radar_figure)
and iframe SVGs (skinfold_silhouette, body_fat_gauge) untouched. APIs
unchanged.

- `athlete_snapshot_card` — `.snapshot-card__*` family; last row drops its
  divider; navy header band tokenised.
- `limb_symmetry_bar` — `.limb-sym` with tone modifiers `.sym-good/warn/
  danger` cascading both the % text colour AND the track border from one
  class; bar widths stay inline (data-driven).
- `zscore_heatmap` — `.zscore-table__*` family (sticky measure column,
  group banners, mean/SD stat cells, legend bar); the 7-bucket z-cell
  colour stays inline (computed per z-score by `z_score_color`).
- New `tests/test_anthropometric.py` (3 class-contract tests — module
  previously had zero test coverage).

## [0.46.0] — 2026-06-10

### Changed — viz.py glow-up (forge loop, slice 2 of 4)

7 components in `aspire_dash.viz` ported from inline `style={}` to semantic
classes (v0.46 CSS section). SVG geometry (ring size, stroke, computed
offsets, bar %) stays inline by design. Public APIs unchanged.

- `progress_ring`/`status_ring`/`ring_row` — `.viz-ring` family; centre value
  gains tabular-nums; label uses the eyebrow tokens.
- `horizontal_bar` — `.viz-hbar` family; pct text gains tabular-nums.
- `ranked_bars` — `.ranked-bars__*` rows now hover-tint + fills animate
  (0.25s width transition).
- `metric_spark` — `.metric-spark` card: slate-tinted shadow + hover lift,
  matching `.gradient-stat` / `.card` behaviour.
- `status_dot` — `.viz-dot` structure; pulse classes compose (`viz-dot
  pulse-red`), size/colour stay inline.
- `sparkline` — `.viz-sparkline` wrapper.
- Dark-mode rules for metric-spark, ring values, ranked-bars, hbar tracks.
- 5 new class-contract tests. `body_fat_gauge` untouched (iframe-isolated SVG).

### Fixed

- Mojibake repair: the v0.45 + v0.46 CSS section comments were appended with
  a wrong codepage (`â€”` artifacts); file tail rebuilt as clean UTF-8.
  Selectors were never affected.

## [0.45.0] — 2026-06-10

### Changed — sports.py glow-up (forge loop, slice 1 of 4)

All 12 visual components in `aspire_dash.sports` ported from inline `style={}`
dicts to semantic classes in `00_aspire_base.css` (v0.45 section). Public APIs
unchanged — consumer apps inherit the upgrade on SHA bump, zero code changes.

- `placement_badge` — medal treatment: gold/silver/bronze get 135deg gradients
  + inset 1px ring; **bronze corrected from red-tint (#fef2f2) to true bronze
  (orange-800 on #ffedd5→#fed7aa)**. Classes `.placement-badge` +
  `.place-{gold,silver,bronze,top8,top16,rest}` + `--sm`.
- `data_row` — `.aspire-data-row`: hover tint (slate-50), header rows now
  11px caps + letter-spacing, last cell drops its right border, dark-mode rules.
- `competition_card` — `.competition-card__*` family; placement number tones
  via `.place-1/2/3/n`; link wrapper class. Inherits `.card` hover lift.
- `gradient_stat_card` — `.gradient-stat` structure + hover lift; caller bg /
  value colour stay inline (data-driven by API contract).
- `country_flag` / `flag_with_name` — `.flag-chip` (+`--sm/md/lg`),
  `.flag-name` + `.is-highlight`; AIN fallback pill class.
- `rank_change` / `trend_arrow` — `.rank-change .rc-{up,down,flat}` /
  `.trend-arrow .ta-{up,down,flat}` + tabular-nums.
- `mini_stat` / `header_stat` — class-based, eyebrow letter-spacing tokens.
- `color_badge` / `source_badge` — `.pill-badge` (+`--source`) structure;
  federation colours stay inline (data-driven from SOURCE_BADGE_COLORS).
- `competition_badge` / `category_badge` wrappers — `.badge-row`.
- 7 new regression tests pin the class contract
  (tests/test_sports_viz_firstbeat.py). Demo /sports page now also shows
  source_badge, competition_card, data_row, mini/header stats, trend_arrow.
- Forge record: `tools/forge/index.html#sports-glowup` (BEFORE/AFTER medals).

Deprecated `stat_card` intentionally NOT ported (removed at 1.0).

## [0.44.1] — 2026-06-10

### Fixed — sidebar shell no longer overflows on narrow screens

`.main-area` is a flex item but couldn't shrink below content width, so wide
DataTables/charts forced horizontal page overflow on phone/tablet widths
(894px at a 390px viewport) despite the mobile sidebar-hide media query.
Added `min-width: 0` in both `layouts.py` (inline) and the `.main-area` CSS
rule. Zero desktop impact. Surfaced by aspire-supplements' overflow test.

(Entry re-written from commit 8eae018's message after a checkout collision
ate the original uncommitted text.)

## [0.44.0] — 2026-06-10

### Added — ranked bars + editable-table diff (promoted from aspire-supplements)

- `viz.ranked_bars(items, *, color=None, unit="", max_label=34, max_rows=None,
  sort=False, height=14, value_fmt=None)` — a branded horizontal "top-N by
  value" leaderboard (label · rounded track · actual value), pure HTML/CSS, no
  Plotly. Fills the gap between `horizontal_bar` (single bar, % only, clamped
  label) and `progress_stack` (one segmented bar). Takes `(label, value)`
  tuples or dicts with an optional per-row `color`; can sort + cap. Generic —
  top products, athletes by load, spend by sport, etc.
- `tables.diff_rows(original, current, *, id_key="id", fields=None)` — diff the
  rows an editable table started with against the rows it holds now; returns
  `{updated: [(id, {field: val})], deleted: [id], added: [row]}`. Handles
  in-place edits, deleted rows (`row_deletable=True`), and new rows; compares as
  strings so `5 == "5"`. Pure (no Dash/AG-Grid dep) — collapses the repeated
  "compare-and-save edits" boilerplate every editable-grid app writes.

First consumer: the aspire-supplements dashboard (Top products / Assignments-by-
sport / Stock-by-category bars) and its products/receipts/assignments save flows.

## [0.43.0] — 2026-06-08

### Added — nutrition macro chips + summary (promoted from aspire-nutrition)

In `aspire_dash.nutrition` (alongside `macro_tile` / `macro_strip`):

- `macro_chips(carbs, protein, fat, kcal=None, *, per="100 g", empty=...)` —
  coloured C / P / F pills + kcal as an `html.Div` flex row, for showing a
  food's macro shape inline (a match-picker option, a diary row, a supplement
  panel). Chip colours match the analysis macro palette (carbs amber / protein
  blue / fat red) so a macro means the same colour everywhere.
- `macro_summary(carbs, protein, fat, kcal=None)` — compact
  `'C28 P7 F1 · 365 kcal'` string; skips unknown macros.

Both are pure (take explicit numbers, not a row dict) so they're data-source
agnostic. First consumer: the aspire-nutrition 24h-recall match picker.

## [0.42.0] — 2026-06-04

### Added — wearable recall panels (pair with aspire_data 0.4.0)

Promoted from the `aspire-nutrition` consultation module. Pure renderers that
take a summary dict (so the UI lib stays data-source-agnostic):

- `aspire_dash.whoop.recovery_panel(whoop_summary)` — WHOOP recovery ring +
  today KPIs + 7-day sparkline trends + 14-day recovery-zone tracker + sleep
  stages. `recovery_zone_color()` helper.
- `aspire_dash.firstbeat.load_recall_panel(firstbeat_summary)` — last-7-day
  sessions / duration / energy / TRIMP load / aerobic-TE intensity / ACWR
  + 14-day load sparkline (complements the existing session-level
  `training_card` / `acwr_badge` / `zone_bars`).

Feed both from `aspire_data.whoop.whoop_summary` / `firstbeat.firstbeat_summary`.

## [0.41.0] — 2026-06-04

### Hardened — `export.pdf_export` table rendering (printing robustness)

- **Cells now wrap.** Table cells are rendered as `Paragraph`s, so long values
  (full measurement labels, long event names, multi-part somatotype strings)
  **wrap within the column instead of clipping/overlapping** — the main
  "reports printing" failure mode.
- **XML-safe.** Cell text is escaped, so a value containing `<`, `>` or `&` (an
  athlete name, a note) no longer raises a reportlab parse error mid-render.
- Header (white bold on blue + gold underline), zebra rows, first-column bold,
  `emphasize_last_col` (green), `totals_row` (navy) and `highlight` (cream) are
  all preserved — moved onto paragraph styles where needed.
- Known limitation: Arabic/RTL glyphs still render as boxes (Helvetica has no
  Arabic coverage) — registering a Noto Sans Arabic TTF is a future enhancement.

## [0.40.0] — 2026-06-04

### Upgraded — `export.pdf_export` (exceptional PDFs, all additive)

The branded reportlab PDF builder gained four new, backward-compatible section
types plus per-page polish — every app's PDFs level up just by bumping the lib.
Existing `{heading, table, paragraphs, totals_row, highlight}` sections are
unchanged.

- **KPI band** — `{"kpis": [{"label","value","unit","sub"}, ...]}` renders a row
  of metric cards (navy left-rule, big navy value, unit + sub) matching the
  on-screen KPI strip.
- **Callout / insight box** — `{"callout": {"label","items":[...]}}` (or a bare
  list) → tinted blue box with a blue left-border.
- **Side-by-side columns** — `{"columns": [section_a, section_b]}` lays two
  table/paragraph sections across the page width (great on landscape; also used
  for Snapshot+Bilateral).
- **`emphasize_last_col`** on a table section → bold green last column (e.g. a
  "Result" column).
- **Page-numbered footer on every page** — gold rule + generated stamp +
  `Page X of Y` via a two-pass `NumberedCanvas`.
- **Gold underline** under every table's blue header row.

First consumer: `DASH_Anthro` (Individual / Longitudinal / Squad / Ruwwad
reports). Requires `reportlab` in the app's `requirements.txt` (unchanged —
still an optional extra of `aspire_dash`).

## [0.39.0] — 2026-05-29

### Redesigned — `athlete_id_card` (C-style premium glass)

User feedback after v0.37 / v0.38: the multi-pill layout felt squashed
and the inline "TARGET" text duplicated the visual gold-ring cue.
Iterated through 3 design directions + sub-variants in
`tools/forge/athlete_card_v2.html`. Locked in direction C (premium
glass) with refinements.

**Markup changes:**
- Photo gets a **corner star badge** for target athletes (gold circle
  with white star). Replaces the inline "TARGET" text badge entirely.
- **One combined Sport · Event pill** (blue) instead of two separate
  SPORT / EVENT pills.
- Identity line is now **text, not pills** — `DOB 2010-01-21 · SAMS
  2940 · 16.1 yrs` in slate-600 with subtle label spans and an emerald
  age span. Tabular-nums for stable width.
- **MRN dropped** — SAMS player_id is the durable identifier across
  Aspire systems; MRN was redundant on this card.
- Name colour changed to **Aspire navy** (`#004185`) — was slate-900.
- Background is now a **radial gradient** tinted sky-blue (default) or
  amber (target), recedes to white. Matches the premium-glass
  aesthetic prototyped in the forge.

**CSS** in `aspire_dash/assets/00_aspire_base.css`:
- `.athlete-id-card`, `.is-target`, `.is-empty` — see above.
- New BEM children: `__photo-wrap`, `__target-star`,
  `__sport-pill`, `__identity`, `__identity-label`, `__identity-sep`,
  `__identity-age`.
- Removed: `__photo-stack`, `__age`, `__target-badge`,
  `__pills-row`, `__pill.pill-{sport,event,identity}`.

**Python API** in `aspire_dash.athlete.athlete_id_card(data)`:
- Same input contract — `data` dict with `player_id`, `full_name`,
  `photo_url`, `sport`, `target_event`, `date_of_birth`, `is_target`,
  `pathway`.
- `mrn` is now ignored (was rendered in v0.37/0.38).

**Tests:** 22 covering full payload, empty state, target/non-target
styling, pathway fallback, sport-pill behaviour (combined / sport-only
/ absent), photo fallback, decimal age, fractional-age robustness.

Apps consuming v0.37/0.38 should pull v0.39 to pick up the redesign —
breaking only if they relied on `.pill-event` / `.pill-identity`
class names or the inline TARGET badge in custom CSS.

## [0.38.0] — 2026-05-26

### Polish — `athlete_id_card` v2

User feedback after the v0.37 launch: card looked squashed when placed in
a constrained-width container, and the photo / body / age columns didn't
line up cleanly. Iteration via the forge sandbox.

Changes to `.athlete-id-card` CSS in `assets/00_aspire_base.css`:

- `align-items: stretch` → `flex-start`. Photo, body, and any future
  right-side actions now top-align to a predictable baseline rather
  than stretching unevenly.
- Padding 16/18 → **20/24**; min-height **96px** floor so short content
  (one sport pill only) doesn't collapse.
- Photo bumped 56 → **64px** with stronger shadow for visual weight.
- Photo-stack column locked to **72px** width so the age badge under
  the photo stays centred regardless of pill row width.
- Body uses `gap: 10px` for even rhythm (was `margin-bottom: 8px` then
  inconsistent row gaps). Removed `justify-content: center` — content
  flows naturally top-down.
- Name bumped 16 → **17px**; pill rows gap 4 → 6px; pill internal
  padding 3/10 → 4/11.
- Age badge softened (emerald-50 / 200 instead of 100 / 300) so the
  name remains the visual hero. Tabular-nums for stable width.
- Target athletes get a slightly stronger photo shadow (gold tint).
- New `@media (max-width: 520px)` rule — photo + age stack horizontally
  with body wrapping below, for narrow containers.

No Python API changes. Apps consuming v0.37 pick up the polish on next
SHA bump with zero code edits.

### Added — `register_athlete_banner(extra_actions=...)`

- `register_athlete_banner`: new `extra_actions=` slot (Component OR
  callable returning Component) for consumer action buttons (Change /
  Clear pattern in aspire-nutrition). Rendered beneath the card and
  beneath the missing-MRN warning, wrapped in a flex row so consumers
  don't repeat the styling. Defaults to `None` — backwards-compatible
  with v0.37 callers (DOM unchanged).
- Demo: `/athlete` page now shows a static-actions and a per-athlete
  callable example with a mock store + banner.

## [0.37.0] — 2026-05-25

### Added — `athlete_id_card` (promoted from DASH_Anthro)

**New in `aspire_dash.athlete`:**

- `athlete_id_card(data)` — picker-confirmation identity strip for the
  top of any capture / single-athlete page. Photo + name + optional
  TARGET badge + 2 rows of pills (sport/event categorical above,
  dob/mrn/sams identity below) + decimal age under the photo. Gold ring
  + amber accent on Target-pathway athletes (`is_target=True` or
  `pathway=="Target"`), sky-blue otherwise. Empty payload renders the
  amber "no athlete picked" prompt. Pure data → component, no callbacks.

**New in `aspire_dash/assets/00_aspire_base.css`:**

- `.athlete-id-card` + `.is-target` / `.is-empty` modifiers + `__photo`
  / `__photo-fallback` / `__age` / `__name` / `__target-badge` /
  `__pills-row` / `__pill.pill-{sport,event,identity}` BEM children.
  Brand: sky-200/400 ring + sky→white gradient default, amber-300/500
  ring + amber→white gradient for target athletes. Designed in the
  forge sandbox (`tools/forge/index.html#athlete-identity`).

Replaces ~150 lines of inline-styled chip code in DASH_Anthro 1.x.
Drop-in for any picker-driven app — nutrition / medical / squash
dashboard / VBT / squad readiness all benefit.

### Added — 5 patterns promoted from aspire-nutrition

Single-session haul of 5 components that emerged twice (or more) inside
aspire-nutrition's diary + consultation flows. All purely additive —
shared definitions land here, the original helpers in nutrition will be
replaced by these in a follow-up.

- **`linear_step_card_collapse(*, step, title, body, collapse_id=None,
  summary_id=None, initial_open=False, header_type="linear-step-header")`**
  in `aspire_dash.components.cards`.
  Numbered, collapsible step card with click-the-header toggle, summary
  span filled by consumer's state callback, and a chevron that rotates
  when open. Replaces the duplicate `_step_card` (diary.py) +
  `_section_card` (consultation.py) helpers in aspire-nutrition.
  Supports two integration modes:
    - **Mode A — string `collapse_id`**: consumer owns the toggle
      callback (diary-style, custom open/close policy).
    - **Mode B — pattern-matched (default)**: pair with
      `register_linear_step_toggle(app)` for one-call click-to-toggle.

- **`register_linear_step_toggle(app, *, header_type="linear-step-header")`**
  in `aspire_dash.components.cards`. The MATCH-pattern callback wiring
  helper for mode B. Call once per `header_type`. The consultation page
  pattern (`{"type": "consultation-section-header", "n": N}` →
  `{"type": "consultation-section-collapse", "n": N}`) is now one line:
  `register_linear_step_toggle(app, header_type="consultation-section-header")`.

- **`selected_athlete_banner(store_id="athlete-store",
  banner_id="selected-athlete-banner")`** + **`register_athlete_banner(app,
  *, store_id="athlete-store", banner_id=...,
  on_missing_mrn_warn=True)`** in `aspire_dash.athlete`.
  Persistent page-top athlete card that lives OUTSIDE any step collapse
  so the athlete stays visible after the picker step auto-collapses.
  Gates on `player_id`, NOT `mrn` (SAMS can return players whose MRN
  isn't linked yet), and surfaces a missing-MRN warning inline when
  `on_missing_mrn_warn=True`. Re-uses the existing `athlete_card`
  helper for visual consistency. Also re-exported from
  `aspire_dash.components` for symmetry with the other v0.37 helpers.

- **`meta_inline_bar(items, *, notes=None, title="Metadata",
  fluid=False)`** in `aspire_dash.components.cards`.
  Compact label:value horizontal bar wrapped in a small card. Replaces
  the `dbc.Row` + md-column grids that wrapped a Notes cell to a second
  row even when empty. Promoted from the diary period-metadata card.
  `fluid=True` drops the card wrapper.

- **`history_table(rows, *, columns, summary_chips=None,
  status_column=None, status_palette=None,
  empty_message="...")`** in `aspire_dash.components.cards`.
  Compact striped table with optional summary chips above and a
  status-badge column driven by row data. Genericises the
  `_render_injury_history` pattern so VALD test history, training-load
  weeks, attendance logs, supplement history etc. share one look.
  Per-column `format` callable supported (date formatters, etc.).

- **`ranked_dropdown(*, label, items, toggle_color="secondary",
  size="sm", empty_label="—")`** in `aspire_dash.components.cards`.
  Bootstrap DropdownMenu where each item carries a dict id (for
  pattern-matched callbacks) and renders a bold primary label + an
  optional tone-coloured sublabel. Replaces the inline `outline-light`
  chip pattern that suffered white-text-on-white-card in the diary
  alternates cell.

### CSS

- **NEW**: `.linear-step-card` / `.linear-step-header` / `.linear-step-badge`
  / `.linear-step-title` / `.linear-step-summary` / `.linear-step-chevron`
  added to `assets/00_aspire_base.css` under a `=== linear-step-card ===`
  section.

- **ALIASED, not renamed**: the older `.capture-step-*` classes (which
  aspire-nutrition currently ships in its own `10_capture_flow.css`)
  are kept as aliases in the same rule selectors. This is the safe
  rename — existing apps that still mount the local capture-flow CSS
  continue to render unchanged. Once those apps drop their local CSS
  and pin v0.37+, the aliases can be removed. **Action for downstream
  apps using `.capture-step-*` directly**: either start emitting
  `.linear-step-*` class names alongside, or rely on the upstream
  alias and remove your local copy of `10_capture_flow.css` once you've
  switched to `linear_step_card_collapse()`.

### Demo

Three new demo pages added under `aspire_dash/demo/pages/`:
- `linear_steps.py` — covers `linear_step_card_collapse` (mode A + B +
  custom header_type) and `register_linear_step_toggle`.
- `meta_history.py` — covers `meta_inline_bar` (card + fluid forms) and
  `history_table` (with + without summary chips, with + without status
  column, empty state).
- `ranked_picker.py` — covers `ranked_dropdown` (ranked alternates,
  empty state, neutral picker).

Nav entries wired in `demo/app.py`. The default and `demo-secondary`
header types for `linear_step_card_collapse` are registered there so
the demo page's headers are click-toggleable out of the box.

## [0.36.0] — 2026-05-25

### Added — body composition, skinfold silhouette, z-score engine

Promoted from the `DASH_Anthro` Connect app — all reusable across any
Aspire app touching body composition, anthropometry, or squad z-score
analysis.

**New in `aspire_dash.viz`:**
- `body_fat_gauge(value)` / `body_fat_gauge_svg(value)` — semicircle
  SVG gauge with green→amber→red gradient arc, ticks at 5/10/15/20/25/30,
  zone labels (Athletic/Fit/Average/Above/High), needle dot, tabular
  centre value. Static render, no draw-in animation. Sits alongside the
  existing `progress_ring` / `status_ring` family.

**New in `aspire_dash.anthropometric`:**
- `skinfold_silhouette(sites)` / `skinfold_silhouette_svg(sites)` —
  front-view male anatomical outline with 8 ISAK skinfold-site dots
  tinted blue→amber by relative magnitude, hover tooltips, low/high
  gradient legend. Distinct from `medical.body_silhouette` (which
  colours injury *regions*) — these complement each other.
- `zscore_heatmap(athletes, measures, matrix, raw_values, stats)` —
  squad-vs-population matrix as a Dash `html.Table` with 7-bucket
  colour scale, group-banded headers, mean / SD columns.
- `zscore_radar_figure(athlete_name, z_items)` — per-athlete polar
  radar, ±3 clamp with the loop closed for a clean profile shape.

**New module `aspire_dash.zscores`:**
- `compute_squad_z_scores(athletes, measurement_keys)` — pure-math
  engine. Returns matrix + per-key {mean, sd, n} stats + auto-generated
  insights (best/worst on signature measures, CV variability).
- `z_score_color(z, inverted=False)` — 7-bucket (bg, text) hex pair
  matching the heatmap colour scale.
- `is_inverted(key)` / `INVERTED_MEASURES` — handles "lower-is-better"
  measures (skinfolds, %BF, fat mass) so the colour scale flips
  appropriately.
- `Z_SCORE_MEASURES` — anthropometry-default measure list, grouped by
  section. Optional — apps can pass their own.
- `z_score(value, mu, sigma)` — atomic helper; returns `None` when
  `sigma < 0.01` (no variance).

### Migration notes

- DASH_Anthro 1f8dd53+ consumes all of the above directly; its local
  copies of these components / lib/z_scores.py have been removed.
- The somatochart already lived in `aspire_dash.anthropometric.somatochart`
  since 0.x — DASH_Anthro now uses that one too instead of its byte-port.
- `medical.body_silhouette` is unchanged; it colours injury *regions*
  via SVG element IDs and is independent of the new
  `anthropometric.skinfold_silhouette`.

## [0.35.0] — 2026-05-22

### Added — sports-science module + Freefrontend extras

**New `aspire_dash.sports_science` module — 5 domain-specific charts:**

- **`force_velocity_scatter(samples, title, height, show_pmax)`**
  VALD ForceDecks FV profile — scatter + best-fit linear regression +
  Pmax star marker. Samozino/Morin approach. Aspire-blue points, gold
  Pmax star, dashed FV line.

- **`acwr_chart(dates, daily_loads, acute_days=7, chronic_days=28)`**
  Full rolling Acute:Chronic ratio line with shaded zones — green
  sweet-spot (0.8-1.3), amber caution (1.3-1.5), red danger (1.5+).
  Reference dot at 1.0.

- **`hr_zone_distribution(sessions, mode='session'|'season')`**
  Z1-Z5 stacked bar — single bar per session OR aggregated 'Season'
  bar. Zone colours: slate / green / gold / amber / red.

- **`bullet_chart(value, target, ranges, label, sub, unit)`**
  Tactical bullet chart — Plotly Indicator with bar + qualitative-
  range bg + target marker line. Better than progress bars for "actual
  vs goal" + delta from reference.

- **`session_load_bubble(sessions)`**
  sRPE × duration training-load map. Bubble size = total session-RPE
  load; colour by RPE band (green ≤4, gold 5-7, red ≥8). Reference
  bands per zone.

**Freefrontend extras in `aspire_dash.v12_helpers`:**

- **`radial_multi_track(metrics, size)`** — Apex-style concentric ring
  chart, 3+ metrics stacked outer→inner with gradient strokes + legend
  with values aligned right.

- **`add_pb_markers(fig, markers)`** — Apex marker-on-line annotation
  helper. Adds gold star markers + dashed dropline + label text per
  milestone, no legend clutter.

- **`glass_card(children, padding)`** — frosted-glass surface
  (Tailwind glass-morphism). For "current session" hero panels on
  coloured page backgrounds. `backdrop-filter: blur(12px)` + soft
  shadow + 65% white bg.

## [0.34.0] — 2026-05-22

### Added — 3 more Tremor-borrowed patterns

**`tracker_strip(cells, label, height, show_legend)`**
Tremor "Tracker" pattern — 30-cell (or N-cell) consistency timeline.
Each cell is a small coloured rectangle with hover tooltip. Tones:
success / warning / danger / aspire / neutral / empty. Hover scales the
cell 1.15× and lifts shadow. Optional 4-swatch legend below. Perfect
for attendance / recovery / training-load timelines, sync-health
dashboards.

**`callout(title, children, severity, icon, dismissable)`**
Replaces `dbc.Alert` portfolio-wide. Tremor "Callout" pattern —
left-coloured-stripe block with icon + title + body. Severities:
`info` (aspire-blue) / `success` (green) / `warning` (amber) /
`danger` (red) / `aspire` (gold). Optional × dismiss button. Auto-
picks FontAwesome icon per severity. CSS class `.aspire-callout
.callout-{severity}`.

**`stat_card_mega(label, value, series, ring_pct, ring_label, delta,
delta_pct, delta_direction, accent, sub)`**
Hero-tile combining KPI value + trend chip + mini ring + sparkline in
one composition. Best layout for "top-of-page" dashboard summary rows
when you have multiple signals per metric (current value + trend
direction + target-attainment % + recent history). All five v0.33 +
v0.34 primitives compose cleanly.

CSS prefixes: `.tracker-strip .trk-*`, `.aspire-callout .callout-*`,
`.stat-card-mega .scm-*`. All hover lift + accent stripe modifiers
match the rest of the v12 library.

## [0.33.0] — 2026-05-22

### Added — 4 Tremor-inspired component patterns

Translation of the best-in-class React+Tailwind dashboard patterns to
Plotly+Aspire. All four sit in `aspire_dash.v12_helpers`.

**`kpi_with_sparkline(label, value, series, delta, delta_direction,
accent, sub, height)`**
Tremor "Tracker" pattern — big number + trend chip on the right + an
inline area chart filling the bottom half of the tile. Aspire-tinted
fill at 0.20 opacity over a 2 px accent line. Accent stripe + hover
lift like other Aspire cards.

**`progress_stack(items, total, label, height)`**
Tremor "Category Bar" pattern — horizontal stacked progress bar with
inline category labels and a legend strip below. Each segment gets a
proportional width + colour, with hover tooltips on each. Good for
budget allocations, athlete-readiness breakdowns, sport-medal splits.

**`stat_with_trend(label, value, delta, delta_pct, delta_direction,
accent, sub)`**
Tremor "Stats" pattern — KPI value + branded `▲ +8 (+24%)` trend chip
below. No chart, just typography on a coloured-stripe card. Use for
season-over-season comparison rows.

**`donut_with_focus(values, labels, colors, centre_label, centre_value,
height)`**
Plotly donut with thick white slice borders (3 px), Aspire palette,
slate-800 hover labels, centre-text summary annotation, and rounded
corners via marker_line. Hover dims non-active segments via opacity.

All four available as `from aspire_dash.v12_helpers import …`. CSS
prefixes: `.kpi-with-sparkline .kws-*`, `.progress-stack .ps-*`,
`.stat-with-trend .swt-*`. Hover lift + accent stripe modifiers
(`--accent-aspire / success / warning / danger / gold`) match other
v12 components.

## [0.32.0] — 2026-05-22

### Fine-grained polish pass (12 of 30 audit items shipped)

Pure CSS + 1-line Python edits. No new components, no breaking change.
All auto-apply on SHA bump.

**Numbers + centering**
- `metric_ring` value text now `width:100% + textAlign:center +
  lineHeight:1` — odd-width strings like `7h12` were drifting ~0.5-1 px
  off ring centre. Plus glyph was descending below centre on Chrome.
- `kpi_tile` value gained `font-variant-numeric: tabular-nums` (class
  hook wasn't firing because component uses inline style only).
- `kpi_tile` value 0-check: `if value is not None` instead of
  `if value` — zero counts now render "0", not "—".
- `kpi_stat` value bumped 26 → 30 px so baselines align with `kpi_tile`
  in the same grid.
- `acwr_badge`, `feedback.badge`: added `font-variant-numeric:
  tabular-nums` (no more width jitter on 1.10 → 1.85).
- `sparkline_tile`: float values get `f"{v:,.2f}"` instead of raw repr.
  Flat-delta glyph "·" → "–" (en-dash) for proper baseline.

**Typography rhythm**
- `.acv2-meta` 10.5 → 11 px (no more half-pixel fuzz)
- `.acc-name` 13.5 → 13 px
- `.acc-ring-label` 8.5 → 9 px (above WCAG-readable threshold)
- `.acc-stat-label` 9 → 10, `.acc-stat-value` 11.5 → 12 px
- `.spk-value` 22 → 24 px (matches kpi tile rhythm)
- `.badge` font-weight 500 → 600 (matches every other pill)

**Brand + token consolidation**
- `info_box`: `#3b82f6 / #1e40af / #bfdbfe` → `ASPIRE[600] / [700] / [200]`
- `placement_badge` else-branch: `#f9fafb / #6b7280` → `SLATE[100] / [500]`
- `.athlete-mini-card.tone-aspire`: explicit border + score colour rules
  (was falling back accidentally to base)

**Layout / motion**
- `.acv2-target-badge / .acc-target-badge`: now inherit card hover
  lift via own `transform` transition (was static, created 2 px detach)
- `.asymmetry-bar`: float → flex (kills 1 px subpixel gap)
- `.toggle-btn`: child radius 8 → 6 (nested-pill look)
- `.toggle-btn` font-family: drop Inter override (inherit body Poppins)
- `.sidebar`: dedup'd transition declaration
- `.header`: `slate-100` → `slate-200` border (now visible separator)
- `freshness_banner`: per-chip `marginRight` → parent `gap` (no
  trailing margin on last chip)

## [0.31.4] — 2026-05-22

### Added — `is_target` modifier + whoop-card-with-face demo

Both `athlete_card_v2` and `athlete_card_compact` now accept
`is_target: bool = False`. When True:

- **🎯 emoji badge** top-right of the card header with gold drop-shadow
- **Gold outline** around the whole card (2 px gold ring outside —
  visible on hover too)
- **Photo border STAYS the zone colour** (green/yellow/red) — user
  feedback: *"the ring around the pic should be the colour that the
  recovery is e.g. green"*. Recovery signal more important to see
  at-a-glance than the target flag.

Demo: whoop showcase page (`/whoop`) now demonstrates both cards with
photo + initials fallback + all 3 zones + is_target variants.

## [0.31.0] — 2026-05-22

### Added — `athlete_card_compact` (dense whoop-style variant)

Sibling to `athlete_card_v2` (the premium 56 px photo + 3 rings card).
The compact variant trades the hero photo for higher information
density:

- **40 px avatar** (was 56 px) — fits 4+ across in grids
- **48 px rings** (was 58 px)
- **Optional bottom stats row** — `[{label, value, status_dot}]`
  e.g. `HRV / RHR / Deep` with optional coloured status dot

Use case split:
- `athlete_card_v2` — hero rows, 2-3 across, photo-prominent
- `athlete_card_compact` — squad grids, 4+ across, more info per card

Both re-exported from `aspire_dash.athlete` for easy import:
```python
from aspire_dash.athlete import athlete_card_v2, athlete_card_compact
```

Same universal `zone-{green,yellow,red,aspire,gold,neutral}` modifier
support as v2 (avatar border tinted to match).

## [0.30.1] — 2026-05-22

### Fixed (CRITICAL — whoop rings lost per-metric colour)

User report: *"the whoop visuals look worse — they have lost their color
per ring and percentage"* + *"the gradient was nicer"*.

Two bugs in `athlete_card_v2` (v0.26) surfaced after whoop migration:

1. **Per-ring colour was dropped.** `athlete_card_v2` called
   `metric_ring(value, pct, label, size)` without passing the ring's
   `color`, so every ring rendered in the default Aspire blue tone.
   Recovery / Strain / Sleep all looked identical instead of green /
   amber / red per metric.

   Fix: `metric_ring(..., color="#hex")` parameter added. When provided,
   it overrides the tone preset. `athlete_card_v2` now reads `r["color"]`
   from each ring dict and plumbs it through.

2. **Ring stroke was flat — original had a gradient.** Restored:
   each ring now has an inline `<linearGradient>` going from
   `stroke` (light, 85% opacity at top-left) to `_darken(stroke, 0.70)`
   (rich, 100% opacity at bottom-right). Premium Whoop-style sheen
   per ring.

Both fixes auto-apply via SHA bump — no consumer code change.

## [0.30.0] — 2026-05-22

### Close the v0.29 honest gaps

Three targeted edits — each routes a parallel-palette dict through the
new v0.29 `SEMANTIC_PALETTE` / theme constants. Brand swap is now ONE
file edit, not 50.

**`vald.py` VALD_COLORS — Aspire-aligned.**
17 colour entries were a Tailwind + Bootstrap parallel universe from
the Next.js port. Now every entry maps to theme constants:
- `main_line` → `ASPIRE["600"]` (was already Aspire blue from v0.23)
- `mean` → `SLATE["500"]` (was `#666666` mid-grey)
- `sd_line / sd_line_outer` → `SUCCESS / WARNING` (was Bootstrap 4 hex)
- `ma_line / ma_band` → `ASPIRE["700"] / ASPIRE["500"]` (was Tailwind blue-700/500)
- `acute_line` → `WARNING` (was Tailwind amber-500 `#f59e0b`)
- `adaptive_line` → `SUCCESS` (was Tailwind emerald-500 `#10b981`)
- `alert_red / alert_amber` → `DANGER / WARNING`
- All `rgba(...)` band fills swapped to Aspire-RGB equivalents

ForceDecks chart visuals still pixel-match the legacy Next.js SHAPE
(SD bands, 4-pt MA, acute alerts, adaptive emerald) — only the
COLOURS now sit inside the Aspire palette.

**`v12_helpers._TONE_COLOURS` — sourced from SEMANTIC_PALETTE.**
The ring tone table now reads `(stroke, text)` from theme constants
instead of hardcoded hex. Every `metric_ring`, `athlete_card_rings`,
`athlete_card_v2` ring across the portfolio updates on next deploy if
SEMANTIC_PALETTE is ever changed — single source of truth.

**`sports.STAT_COLORS` — derived from SEMANTIC_PALETTE.**
The 7-key gradient stat-card palette (blue/green/red/amber/purple/teal/
gray) now builds its `{bg, border, text}` from semantic-palette entries
via a small `_grad_bg` helper. Same visual; cascade-aware.

### Migration

Zero consumer code change required. SHA bump → every chart, every ring,
every stat-card gets the consolidated brand.

## [0.29.0] — 2026-05-22

### Cross-cutting polish (3 cascades, no consumer code change required)

Frontend-architect audit found foundations are S-tier but half the
library doesn't consume its own tokens — ~210 of 677 hardcoded `#xxx`
hits live in `sports.py` + `v12_helpers.py` + `vald.py`. v0.29 starts
the cleanup with three cascades that lift every consumer app on the
next SHA bump.

### Cascade 1 — `theme.SEMANTIC_PALETTE` (consolidate ~50 hex duplicates)

New dicts in `theme.py`:
- `SEMANTIC_PALETTE` — `{tone: {bg, border, text}}` for badges/pills.
  Replaces the duplicate hex pairs in `feedback.py:42`, `sports.py:319`,
  `v12_helpers.py:32`, `firstbeat.py:32`.
- `ZONE_BG_TONES` — `(green, yellow, red, aspire, neutral, gold)`.
- `GRADIENT_BG_TONES` — opt-in CSS-string gradients for any card.
- `semantic_tone(tone)` helper.

### Cascade 2 — `.aspire-card` + modifier system

New CSS rules — every card emits via composition:
- `.aspire-card` — base (white, 8 px radius, slate-200 border, elev-1)
- `.aspire-card--gradient` — white → slate-50 vertical wash
- `.aspire-card--interactive` — hover lift -2 px + branded shadow
- `.aspire-card--accent-{aspire,secondary,gold,success,warning,danger}`
  — 4 px left stripe matching `kpi_tile_v2` accents

### Cascade 3 — Universal `.zone-{...}` modifiers

Lifted the v0.26 athlete-card-v2 zone gradient OUT of its scope into
universal classes. Any card/tile/section can wear `zone-green`,
`zone-yellow`, `zone-red`, `zone-aspire`, `zone-gold`, `zone-neutral`.

The Whoop-style gradient bg is now portfolio-wide. 10 components
benefit on next deploy:
`firstbeat._metric_cell`, `firstbeat.training_card`, `kpi_tile`,
`variance_card`, `utilisation_card`, `injury_card`, `placement_badge`,
`freshness_banner`, `acwr_badge`, `metric_ring`.

### CSS micro-polish (auto-apply)

- **Badges/pills hover scale** 1.05× with spring ease — every badge
  becomes interactive (was static)
- **Toggle group active state** — gradient bg + inset shadow (Linear
  / Stripe segmented control pattern)
- **KPI tile gradient bg** — subtle white → slate-50 + 4→6 px stripe
  widen on hover (tactile pressed feel)
- **Graph card slate-50 wash** — charts no longer float invisibly on
  white page bg
- **Toast slide-in motion** — 200ms ease-out (Linear/Stripe feel)

### Python helper upgrades (item 6, 7, 12, 13 from audit)

- **`athlete_card_v2` re-exported from `aspire_dash.athlete`** — now
  lives where callers expect (`from aspire_dash.athlete import
  athlete_card_v2`). Same implementation as v0.26.
- **`viz.py` ring track** `#e5e7eb` → `#e2e8f0` (slate-200 token).
  Affects 5 ring/gauge sites.
- **`vald.py` `#667eea` off-brand purple → `#004185` Aspire blue.**
  17 chart traces fixed in one swap.
- **`components/nav.py` topnav title** `#1e293b` → `SLATE["800"]`.

### Migration

Zero consumer code changes required. Bump aspire_dash SHA pin → every
app inherits Cascades 1-3 + the CSS micro-polish + the 4 token swaps
on next deploy.

The new `athlete_card_v2` helper is OPT-IN — apps that want the
Whoop-style card just `from aspire_dash.athlete import athlete_card_v2`.

## [0.28.0] — 2026-05-22

### Added — Chart polish (lifts every figure portfolio-wide)

**Premium hover labels.** Aspire template now ships with
**slate-800 bg + white text + slate-900 border** (was white/grey).
Linear/Stripe tooltip feel. Replaces stock Plotly white-on-white.
Auto-applied to every chart in every app on next deploy.

**Branded modebar.** When apps opt to show the modebar, the active
icon is now Aspire-blue (was default blue).

**4 new chart-polish helpers in `aspire_dash.charts`:**

- **`add_reference_line(fig, value, kind, label)`** — branded
  horizontal reference lines. `kind` ∈ `mean / target / threshold /
  baseline` picks the colour/dash preset so every chart's reference
  lines look identical. Mean = slate dotted, Target = aspire dashed,
  Threshold = red dashdot.

- **`aspire_area_fill(trace, color, alpha_top)`** — vertical gradient
  fill for line/area charts. Matches the `.athlete-card-v2` zone-
  gradient feel — top-tinted → fade to invisible at zero. Premium
  Linear/Whoop area-chart styling without per-app math.

- **`aspire_bar_gradient(color)`** — `marker=` dict for bar/waterfall
  traces. Aspire colour + slate-tinted edge + 0.92 opacity for
  premium bar styling.

- **`add_drop_shadow_trace(fig, trace_idx, offset)`** — adds a
  slate-tinted shadow line UNDER an existing trace for subtle depth.
  Linear-style chart elevation.

- **`aspire_hover_template(unit, precision)`** — HTML hovertemplate
  string for the slate-800 bg. Bold title + value + unit on its own
  line. Drop into any trace's `hovertemplate=`.

### Migration

Hover labels + modebar auto-apply via the Aspire Plotly template (no
consumer code change). Reference lines / gradient fills / drop shadows
are opt-in — add them where they lift a specific chart.

## [0.27.0] — 2026-05-22

### Added — `EXTERNAL_SCRIPTS` (Tailwind CDN, opt-in)

Inspired by the GCPQuantum/plotly-tailwind pattern. Tailwind CSS is
now available via CDN to any consumer app that opts in. Use case:
fast one-off layouts (grid / flex / spacing) without porting to
semantic CSS first.

```python
from aspire_dash import setup_app, STYLESHEETS, EXTERNAL_SCRIPTS

app = Dash(__name__,
           external_stylesheets=STYLESHEETS,
           external_scripts=EXTERNAL_SCRIPTS)   # NEW — opt-in Tailwind

# Tailwind utilities now work in any className:
html.Div(className="grid grid-cols-3 gap-4 p-6", children=[...])
html.Div(className="bg-white rounded-xl shadow-md p-6 hover:shadow-lg", ...)
```

**Pairs cleanly with semantic CSS** — use Aspire classes
(`kpi-tile`, `athlete-card-v2`, `status-pill`, etc.) for repeated
branded components, Tailwind utilities for page-level layout. Tailwind
specificity is lower than our semantic rules so the brand always wins
on owned components.

**Trade-off:** adds a ~50 KB CDN script to every page load. Skip
`EXTERNAL_SCRIPTS` if the app doesn't need utility classes — semantic
CSS alone covers ~95% of use cases.

## [0.26.0] — 2026-05-22

### Added — `athlete_card_v2` (Whoop-style premium card, Forge-built)

Designed via the Forge skill — prototyped in
`tools/forge/index.html` first (3 zone variants, with + without photo
states), then ported to semantic CSS + Python helper.

**`aspire_dash.v12_helpers.athlete_card_v2(name, rings, zone, photo_url, meta, href)`**

Replaces the bespoke whoop card. One library helper for any future
player dashboard. Features:

- **Larger 56 px photo** (vs 44 px) — proper face presence
- **Initials fallback** with brand-gradient avatar when no photo
- **Zone-coloured gradient bg** — top-left tint → white. User feedback:
  *"the gradient in the whoop cards is super nice — we should apply
  that to some of the other components too"* — gradient now in the lib
  for reuse via `.zone-green / yellow / red / aspire / neutral`.
- **3 inline metric rings** at 58 px tighter than v0.13's variant
- **Hover lift** + `--elev-hover-card` brand-tinted shadow

CSS classes: `.athlete-card-v2 .zone-<zone> .acv2-{header,avatar,
avatar-initials,name,meta,rings,ring-block,ring-label}`.

Whoop coach dashboard now delegates its `components/athlete_card.py`
full-card render to this helper.

## [0.25.1] — 2026-05-22

### Fixed — Whoop (and any other bespoke-sidebar app) hover effects

- v0.24's premium sidebar styles (`.sidebar-link` Aspire-blue hover bg
  + 22 px slide-in + gold active marker) were unscoped, so any app
  using `className="sidebar-link"` got Aspire-blue + gold effects
  bleeding into its own theme. Whoop coach dashboard (teal/green
  palette) showed inconsistent hover states because half its links
  were Aspire-tinted.
- Now scoped to `.sidebar-nav .sidebar-link` (the wrapper class used
  by `aspire_dash.components.sidebar()`). Apps that roll their own
  sidebar keep their custom palette uncluttered.

## [0.25.0] — 2026-05-22

### Chart-palette overhaul (Aspire-anchored, premium tonal harmony)

Audit found the categorical chart palette had 4 blues, 3 greens, and
4 clashing warms — saturated primary colours competing for attention.
v0.25 replaces it with a tonally harmonic 10-step palette where every
colour sits at roughly the same lightness + saturation, hue spacing
~36° apart. Aspire blue stays the brand anchor.

**New categorical palette (`brand.yml::colors.chart`):**

1. `#004185` Aspire blue (brand anchor)
2. `#be185d` Magenta rose
3. `#c2410c` Burnt orange
4. `#a16207` Mustard
5. `#65a30d` Lime green
6. `#047857` Emerald
7. `#0e7490` Teal
8. `#0369a1` Sky blue
9. `#6d28d9` Royal purple
10. `#b91c1c` Crimson red

**New sequential + diverging scales:**

- `SEQUENTIAL_BLUE`  — Aspire 50 → 900 (magnitude)
- `SEQUENTIAL_GOLD`  — gold 50 → 900 (achievement)
- `SEQUENTIAL_RED`   — red 50 → 900 (load / risk)
- `SEQUENTIAL_GREEN` — green 50 → 900 (recovery / readiness)
- `DIVERGING_RED_GREEN` — bad ← neutral → good (variance reports)
- `DIVERGING_GREEN_RED` — high-is-bad variant

**Plotly-ready exports in `aspire_dash.charts`:**

- `ASPIRE_BLUE_SCALE` — pass to `color_continuous_scale=`
- `ASPIRE_GOLD_SCALE`
- `ASPIRE_HEAT_SCALE` (replaces stock Plotly `Reds`)
- `ASPIRE_RECOVERY_SCALE` (replaces stock `Greens`)
- `ASPIRE_VARIANCE_SCALE` (diverging — for budget / variance pages)

**Migration:** replace `color_continuous_scale="Reds"` with
`color_continuous_scale=ASPIRE_HEAT_SCALE` in any consumer chart. The
categorical palette is consumed automatically via the Aspire Plotly
template (no code change needed — every chart picks up the new colours
on next deploy).

## [0.24.0] — 2026-05-22

### Brand polish — density + premium micro-interactions

**Off-scale spacing cleanup** (~12 inline radii / paddings that were on
3/5/6/9/10/12 collapsed to canonical 4/8/12/16/20/24):

- `athlete.py` chip radius 10 → 8, padding 9/18 → 8/16, label `#f8fafc`
  → `BG_PAGE`, badge radius 3 → 4
- `sports.py` sport-card radius 10 → 8, source badge 10px → 9999px
  (proper pill), shadow rgba 0,0,0 → slate-tinted
- `anthropometric.py` limb-symmetry bar radii 3 → 4, padding 10 → 12
- `nutrition.py` macro progress 3 → 4
- `budget.py` rollup chip radius 6 → 8
- `components/inputs.py` toggle radius 6 → 8, padding 4/10 → 4/12
- `components/feedback.py` badge non-pill radius 6 → 8
- `components/print_export.py` button radius 5 → 8, header padding 10
  → 12, bg `#f8fafc` → `#f7f9fc`
- `skeletons.py` size-sm radius 6 → 8 (canonical only)
- `export.py` button radii 6 → 8

**brand.yml — design-system rhythm tokens (NEW classes):**

- **`spacing`** — 4/8/12/16/20/24/32 px scale (xs/sm/md/lg/xl/xxl/xxxl)
- **`motion`** — ease curves (`ease_out` Stripe-style, `ease_in_out`,
  `ease_spring`) + duration tokens (fast/normal/slow)
- **`z_index`** — explicit dropdown/sticky/fixed/modal/popover/tooltip/toast
- **`borders`** — thin/medium/thick (1/2/4 px, no ambiguous 3)
- **`tracking`** — letter-spacing scale (tight/normal/wide/wider/widest)
- **`density`** — compact/comfortable/spacious multipliers
- **`gold-scale`** — full 10-step gold ramp (was just 2 shades)

Exposed as `theme.SPACING / MOTION / Z_INDEX / BORDERS / TRACKING /
DENSITY / GOLD_SCALE / EYEBROW_STYLE / TRANSITION_FAST /
TRANSITION_NORMAL`. Use these everywhere instead of magic strings.

**00_aspire_base.css — premium micro-interactions** (the Linear/Stripe
feel, applied portfolio-wide via CSS — no per-app code changes):

- **Cards** — brand-tinted hover shadow + 2 px directional lift, opt-out
  in `.financial-report` scope (read-only artefacts shouldn't bounce)
- **Buttons** — gradient bg, hover lift, gold-tinted focus ring
- **Inputs** — `--glow-aspire` focus ring (4 px aspire-600 at 10% alpha)
  replacing the default Bootstrap blue rectangle
- **Status pills** — gentle scale on hover (1.03x with spring ease)
- **Sidebar links** — slide-in from left + brand-tinted bg + 3 px
  aspire-400 marker on hover; gold marker on active
- **Topnav links** — branded underline grows from center on hover
- **Section titles** — fade-up entry animation
- **AG Grid rows** — aspire-50 hover tint
- **Header backdrop** — glass effect (blur 14 px + saturate 180%)
- **Body bg** — subtle slate gradient (depth instead of flat)
- **`.pulse-gold` class** — opt-in achievement pulse (2s)
- **`.badge-new` class** — golden shimmer pill for new features
- **a11y** — full `prefers-reduced-motion` honour

### Migration

No code changes required. Bump SHA pin → every app inherits the polish.
Forge-tier and legacy modules now look the same.

## [0.23.0] — 2026-05-22

### Brand-audit polish pass (B → A across the portfolio)

Audit found the CSS layer was A-quality (after v0.19) but Python
components were importing stale `brand.yml` tokens (RADIUS_LG=12 vs
canonical 8, pure-black shadows vs slate-tinted) and writing inline
styles that bypassed the canonical CSS classes. Result: half the
portfolio rendered "premium" (Forge components) and half "Bootstrap"
(legacy inline). This release closes that gap.

**`brand.yml` — three highest-leverage edits** (radii + shadows + page
bg). Every module that imports `RADIUS_LG` / `SHADOW_SM` instantly
upgrades on next SHA bump:

- `radius.sm/md/lg` all → 8 px (was 6/8/12). 8 px is canonical.
- `shadows.sm/md/lg` → slate-tinted (`rgba(15,23,42,...)`) replacing
  pure-black `rgba(0,0,0,...)`. Matches Linear/Stripe/Whoop depth.
- New `bg_page: #f7f9fc` token — exposes the warmer-than-slate-100
  page bg as `theme.BG_PAGE` (was hardcoded in 6 modules).

**Typography:**
- `charts.py` Plotly template font Poppins → Inter (brand rule:
  tabular/numeric → Inter). Every Plotly chart in the portfolio
  shifts to the data font without per-app edits.
- `theme.py` exports `FONT_HEADING`, `FONT_DATA`, `FONT_MONO` (was
  only `FONT_FAMILY` + `FONT_MONO`).

**Empty state dedup:**
- `components.feedback.empty_state()` now delegates to
  `v12_helpers.aspire_empty()`. One implementation, branded
  gradient + dashed aspire-200 border by default. Eliminates the
  visible split between Bootstrap-grey (old) and Aspire-branded (new)
  empty states across the portfolio.

**KPI rhythm:**
- `components/kpi.py` small variant radius 6 → 8, value sizes switch
  from `rem` to two-step px scale (26 / 30) matching CSS. Progress
  bar height 5 → 4 px (on-scale).

**Card depth:**
- `components/cards.py` `summary_card` drops its inline shadow and
  routes through `.budget-card` class (already correct in CSS). Hover
  lift now works because inline `boxShadow` no longer overrides it.

**VALD palette align:**
- `vald.py` bulk-replace `#6b7280` (Tailwind gray-500) → `#64748b`
  (slate-500) and `#e5e7eb` (Tailwind gray-200) → `#e2e8f0`
  (slate-200). VALD charts now read as Aspire, not legacy palette.

**AG Grid cleanup:**
- `tables.py` deprecates `ASPIRE_AG_THEME_OVERRIDES` (CSS authoritative
  via `.ag-theme-quartz.aspire-themed`). No more duplicated CSS string.

### Migration

No consumer changes required. Bump aspire_dash SHA pin → every app
inherits the polish automatically. Forge-built modules (financial,
v12_helpers, plots, charts) were already A-quality; legacy modules
(cards, kpi, budget, athlete, viz, etc.) now match by inheritance.

## [0.22.3] — 2026-05-22

### Fixed (CRITICAL — sidebar 404s on apps that pre-wrap hrefs)

- **`_safe_relative()` is now idempotent.** Apps that were written
  BEFORE v0.10.1 (when href-wrapping was pushed into the library)
  still pre-wrap their nav hrefs with `dash.get_relative_path(...)`
  before passing to `sidebar()` (defensive habit). v0.10.1+ then
  wraps AGAIN → `/content/<GUID>/content/<GUID>/medals` → 404.

  Demo + Whoop work because their nav_items use BARE paths. GCC,
  Medical, Endurance all pre-wrap → all 404'd on sidebar clicks.

  Fix: `_safe_relative()` now checks `path.startswith(prefix)`. If
  the path is already prefixed, return as-is. Otherwise wrap once.
  Topnav + sidebar both route through `_safe_relative()` now (topnav
  was still calling `dash.get_relative_path` directly).

  **Every app — pre-wrapping or not — works on next SHA bump.**

## [0.22.2] — 2026-05-22

### Fixed (CRITICAL — every app using normalised_path was 500-ing on every click)

- **`normalised_path()` now handles already-bare paths.** Dash
  automatically strips `requests_pathname_prefix` from `dcc.Location`
  pathnames before passing them to callbacks. So a Connect URL like
  `/content/<GUID>/whoop` arrives at the callback as just `/whoop`.
  `dash.strip_relative_path()` then raised `UnsupportedRelativePath`
  because the input no longer had the prefix it expected.

  Result: every router callback wrapped with `normalised_path` 500'd
  on every click. Whoop / Medical / GCC Games — all affected — none of
  their pages opened. The traceback only showed in the Connect job
  log, which is why it took a screen of "404 / blank page" reports
  to surface.

  Now catches `UnsupportedRelativePath` and treats already-bare
  pathnames as a no-op (which is exactly what we want).

  Every app inherits the fix on next SHA bump.

## [0.22.1] — 2026-05-22

### Fixed (CRITICAL — brand subdir assets not copied)

- **`setup_app()` now recurses into asset subdirectories.** Previous
  code did `for filename in os.listdir(_ASSETS_DIR): if os.path.isfile`
  — which silently skipped the `brand/` subdirectory introduced in
  v0.20. Result: consumer apps never received the federation logos /
  sport heroes / Aspire SVG, and every `/assets/brand/...` URL 404'd.
  Now uses `os.walk()` and copies the whole tree, preserving structure.

  User report: "in brand assets, I can't see any of the logos" while
  legacy `/assets/aspire-logo.png` (top-level file) rendered fine —
  the exact symptom of the subdir-skip bug.

## [0.22.0] — 2026-05-22

### Added — `aspire_dash.vald` (exact ForceDecks compositions)

Verbatim port of the DASH_VALD chart compositions. Apps can now drop
in the same 4-panel CMJ dashboard, group heatmap, and adaptive-band
chart without reaching into the VALD deploy.

- **`VALD_LAYOUT`** — exact paper/grid/font preset (Inter, dotted grid)
- **`VALD_COLORS`** — exact 17-key palette
- **`analytics_chart(data_points, stats, mode)`** — single large chart;
  mode ∈ `{sd_bands, 4pt_ma, acute}`
- **`cmj_panel_chart(data_points, stats, mode, adaptive_obs)`** —
  compact 192 px panel for the 2×2 grid; same 4 modes + adaptive
- **`group_heatmap(athletes_data)`** — athletes × dates Z-score matrix
- **`adaptive_chart(data_points, adaptive_obs)`** — emerald LAR/UAR
  band from R Plumber Bayesian API
- **`vald_cmj_grid(panels)`** — 2×2 grid wrapper for the CMJ dashboard

All compositions sit on top of the existing `aspire_dash.timeseries`
overlay builders (`build_sd_traces`, `build_4pt_ma_traces`,
`build_acute_traces`, `build_adaptive_traces`) — same primitives the
VALD app already uses, just one layer up.

### Demo

- `/vald` page in showcase now renders the actual 4-panel CMJ dashboard,
  analytics chart with 4 mode toggles, group heatmap, and the
  17-colour palette swatch grid.

## [0.21.0] — 2026-05-22

### Added — `aspire_dash.countries` module

One-stop reference for 204 countries. Apps stop hand-rolling country
dicts; everything resolves through one import.

**Functions:**
- `lookup(code)` — full record `{ioc, iso2, iso3, name, emoji, flag_url}`
- `name(code)`, `emoji(code)`, `iso2(code)`, `iso3(code)`
- `flag_url(code, size, fmt)` — flagcdn PNG (8 sizes) or SVG
- `flag_img(code, size, shape, border)` — `html.Img` with shape
  options (`rect` / `circle` / `square`)
- `normalise(code_or_name)` — canonicalise any input → IOC
- `search(name)` — fuzzy search by partial name
- `ALL` — dict of every country, keyed by IOC

**Data:**
- 204 IOC codes mapped to ISO-2, ISO-3, full name, flag emoji
- Re-exports from `sports.py`: `IOC_TO_ISO`, `ioc_to_iso`,
  `ioc_to_iso3`, `normalize_country`, `country_flag`, `flag_with_name`

### Changed — Showcase sidebar reorganised

Nav was grouped by version (✨ v0.17 / v0.18 / v0.19 / v0.20).
Re-grouped by purpose so users find things by what they DO, not when
they shipped:

- **Brand:** Brand assets, Countries & flags, Colour palette, Palette Lab
- **Building blocks:** KPIs, Cards, Inputs, Feedback, Skeletons, Tables,
  Print & export, Athlete cards + rings
- **Athlete & performance:** Athlete, Anthropometric, Medical,
  Firstbeat, Whoop, VALD, Nutrition, Adaptive trend
- **Sport reporting:** Sports patterns
- **Finance:** Budget, Financial reports
- **Charts:** Charts & data, Plot collection, Viz components

Logo & assets demo page kept under "Reference" as legacy.

## [0.20.0] — 2026-05-22

### Added — `aspire_dash.brand_logos` (Aspire + Qatar federation library)

Sniffed from www.aspire.qa partner section. Bundles 14 Qatar
federations + 2 ministries + 2 international partners + 1 award badge
+ the official Aspire SVG mark + 14 sport hero photos.

**Files** ship in `assets/brand/partners/` and `assets/brand/sports/`,
auto-copied by `setup_app()`.

**Helpers:**

- `partner_logo(slug)` — returns Connect-safe asset URL.
- `partner_logo_img(slug, height)` — `html.Img` with auto-prefixed src.
- `partners_strip(slugs, height)` — horizontal logo row (footer use).
- `sport_hero(sport, index)` — sport hero photo URL.
- `sport_hero_img(sport, index, height, width)` — `html.Img` page banner.

**Slugs available:**

- Aspire: `aspire`
- Ministries: `moe`, `mos`
- Multi-sport: `oly`, `sc`
- Federations: `athletics`, `tt`, `squash`, `fencing`, `gymnastics`,
  `swimming`, `shooting`, `golf`, `motor`
- International: `kas_eupen`, `leonesa`, `inspirational_leader`

**Sport heroes:** `athletics`, `fencing`, `squash`, `table_tennis`,
`facility` (3 shots each, 5 for facility — football excluded per
portfolio scope).

### Demo

- `/brand` page in the showcase — every logo + sport hero + usage code.

## [0.19.1] — 2026-05-22

### Fixed (CRITICAL — visible across every connected app)

- **Sidebar Aspire logo now shows on Connect.** `sidebar()` was using
  the raw absolute path `f"/assets/{LOGO_FILENAME}"` which 404'd on
  Connect's `/content/<GUID>/` subpath. Now auto-wraps via
  `dash.get_relative_path()` — locally returns `"/assets/..."`, on
  Connect prefixes correctly. Documented in
  `tool-posit-connect` SKILL.md. **Every connected app inherits this
  fix on next SHA bump — no consumer-side change needed.**
- **Medical `body_silhouette()` SVG renders correctly on Connect.**
  Was using `dcc.Markdown(svg, dangerously_allow_html=True)` which on
  some Connect runtime versions rendered the SVG markup as raw text
  inside a `<code>` block. Switched to a base64 data URL inside
  `html.Img` — works universally, no extra deps.
- **`metric_ring()` / `athlete_card_rings()` Whoop-style rings
  render correctly on Connect.** Same root cause as the body
  silhouette — `dcc.Markdown` SVG-as-text bug. Same data-URL fix.

## [0.19.0] — 2026-05-22

### Visual polish pass (audit-driven, applied portfolio-wide)

CSS-only changes — every connected app inherits on the next SHA bump.

- **Page centred on ultrawide** — `.page-content { max-width: 1360px;
  margin: 0 auto; padding: 32px; }`. No more content hugging the left
  edge on 1440px+ screens.
- **Hover lift bump 1→2 px** — `.card / .budget-card / .athlete-card /
  .kpi-tile` now translate -2 px with `--elev-2` shadow + soft
  aspire-200 border tint on hover. Lift registers as intentional.
- **KPI rhythm tightened** — `.budget-card .card-value` 22→26 px,
  `.kpi-tile .kpi-value` 32→30 px, `.fr-kpi-value` 28→30 px. Two-step
  scale (26 / 30) reads cleaner than four discordant sizes.
- **Tabular-nums universally** — every `.kpi-value / .card-value /
  .fr-kpi-value / .amc-metric-value / .spk-value / .injury-card /
  .asymmetry-bar` gets `font-feature-settings: "tnum" 1, "lnum" 1`.
- **Branded empty state** — `.aspire-empty` now uses a gradient bg +
  dashed aspire-200 border + aspire-400 icon (instead of neutral grey).
- **Table-row hover dialled down** — switched from aspire-50 to slate-50.
  Reserves aspire-blue for primary chrome only.
- **`.medical-body-card`** — new wrapper class for `body_silhouette()`
  output. Gradient slate-50→white bg, brand-blue drop shadow on the SVG,
  centred max-width 320 px. Replaces the awkward left-hugging layout.
- **Athlete ring card** — `.athlete-mini-card` gets a hairline divider
  under the header, gap bumped 12→16 px between rings. Matches Whoop's
  spacing.
- **`.section-title-v2`** — new class with brand-coloured 3px vertical
  lozenge marker. Bigger visual differentiation between sections.
- **Financial scope `.serif` variant** — opt-in `<div className=
  "financial-report serif">` switches to Source Serif Pro for a true
  annual-report feel. Annual reports get serifs; dashboards stay sans.

### Added — `aspire_dash.plots.adaptive_trend(...)`

Time-series line with rolling adaptive reference band (mean ± k·SD).
Used by VALD jump-height trend, Whoop RHR baseline, endurance load.
Pulls math from `aspire_dash.metrics.adaptive_range`. Aspire-blue fill
at 12% alpha, dotted baseline line, solid value trace with markers.

### Added — `aspire_dash.nutrition` module

- **`macro_tile(label, value, target, unit, accent)`** — single macro
  KPI with optional progress-vs-target bar. Bar shifts amber at >100%,
  red at >110%.
- **`macro_strip(macros, targets, layout)`** — horizontal strip of
  energy/protein/carbs/fat tiles. Pre-mapped defaults (Aspire-blue for
  energy, green for protein, amber for carbs, red for fat).

Promoted from aspire-nutrition so any app that tracks macros vs targets
(nutrition diary, weekly summary, hydration vs goal, training load vs
plan) can drop in the same look.

## [0.18.0] — 2026-05-22

### Added — `aspire_dash.anthropometric` (Ruwwad report patterns)

Promoted from the Next.js DASH_Anthro app so any Aspire Dash app
touching height / weight / skinfolds / somatotype can drop in the
same visuals.

- **`somatochart(points, title, height)`** — Heath-Carter triangle.
  Vertices from Nandikolmath 2024 (DOI 10.34256/ijk2417). Multiple
  points show a trajectory.
- **`growth_chart(df, age_col, value_col, lms_table, percentiles)`** —
  CDC / WHO LMS percentile-band growth chart with athlete trace.
  Uses `metrics.percentile_to_value` (v0.16) for the bands.
- **`athlete_snapshot_card(title, measurements)`** — Ruwwad attribute
  table: label / value / unit per row, aspire-navy header.
- **`limb_symmetry_bar(label, left, right)`** — L/R proportionality
  strip with auto-coloured border (green ≥97%, amber ≥92%, red <92%).

Anthro visuals can be Forge-polished in a future pass — this v0.18
ships the data shapes + math correctly so apps can adopt immediately.

### Added — `aspire_dash.sports` extensions (Fencing-reports patterns)

Sport-agnostic so the same helpers cover Squash (PSA/ESF/ASF), TT
(ITTF/WTT), Athletics (WA/Tila), Swimming (FINA/WAQ), Padel (FIP/WPT).

- **`source_badge(label, federation)`** — coloured federation tag pill.
  16 federations pre-mapped in `SOURCE_BADGE_COLORS` (extendable).
- **`competition_card(event, date, location, result, placement,
  federation, category, href)`** — career-feed card. Gold/silver/bronze
  colour for placement 1/2/3.
- **`world_map(df, country_col, value_col, highlight_country, scope)`** —
  ISO-3 choropleth with Aspire-blue gradient + gold-outlined highlight
  country.

### Demo

- `/v18` page renders every new helper with sample data.
- `/whoop` page gains the v0.13 3-ring athlete card (also visible at
  `/v12`) so it lives where users expect.

## [0.17.0] — 2026-05-22

### Added — `aspire_dash.plots` module (chart collection)

11 Plotly chart helpers with the Aspire template + palette baked in.
All take pandas dataframes (or label/value lists) and return a
`go.Figure` ready to drop into `dcc.Graph(figure=...)`.

**Distribution charts**
- `boxplot_by_group(df, value, group, orientation, height)`
- `violin_by_group(df, value, group, show_box, height)`
- `ridge_chart(df, value, group, height)` — joy-plot stacked KDEs

**Hierarchy / proportion**
- `sunburst(df, path, value, height)`
- `treemap(df, path, value, height)`

**Time-series**
- `calendar_heatmap(df, date_col, value_col, year, height)` — GitHub-style,
  Sun first (Qatar week)

**Financial / accumulation**
- `waterfall(labels, values, total_label, height)` — Aspire-blue for
  positives, red for negatives, slate-700 for the total bar

**Flow**
- `sankey(source, target, value, labels, height)` — nodes get the
  chart palette, links use the source-node colour at 33% alpha

**Comparison**
- `radar(categories, series, range_max, height)` — multi-series polar
- `slope_chart(df, x, y, group, height)` — value-at-two-x-points,
  green/red for up/down deltas
- `dumbbell(df, label, start, end, start_label, end_label, height)`

Module name: `plots` (separate from existing `viz` which holds SVG
rings/gauges).

### Demo

- `/plots` page in the showcase — every helper rendered with sample
  sport-dashboard data + copy-pasteable code snippets.

## [0.16.0] — 2026-05-22

### Added — `aspire_dash.metrics` module

Athlete-monitoring calculations — foundation for every longitudinal
chart in the portfolio. NumPy/pandas-friendly, no hidden state.

- **SDS** — `sds(value, mean, sd)` scalar and `sds_series(series,
  baseline_window)` rolling
- **Moving averages** — `moving_average(series, window)` simple +
  `exponential_moving_average(series, span)` EWMA
- **ACWR** — `acwr(series, acute=7, chronic=28, method='rolling'|'ewma')`
  + `acwr_zone(ratio)` returning `'low' | 'ok' | 'high' | 'danger'`
  with the published sweet-spot (0.8-1.3) + danger (≥1.5) thresholds
- **Adaptive reference ranges** — `adaptive_range(series, window, k)`
  returning a DataFrame of `mean / lower / upper` for the rolling
  mean ± k·SD band. Used by VALD jump-height chart and Whoop RHR
  baseline.
- **LMS percentile bands** — `lms_to_percentile` + `percentile_to_value`
  for CDC / WHO anthropometric growth-chart percentile curves.
- **Helpers** — `coefficient_of_variation`, `z_score`, `percentile_rank`.

Use for: anthropometric growth curves, VALD adaptive-range traces,
endurance ACWR badges, HRV / RHR baselines, any athlete-monitoring
chart that shades a "normal" band over a time series.

## [0.15.0] — 2026-05-22

### Added — `aspire_dash.financial` module (scoped report style)

Distinct visual register from the default athletic-modern look. Use
this scope for monthly briefs, variance reports, quarterly KPI
summaries, spend dashboards — anything where the reader expects
"clean financial" not "premium analytics".

**Scope class:** wrap your page in `className="financial-report"` to
opt in. Inside the scope:
- Heavier value type (28 px bold, tabular-nums)
- 6 px left accent stripe (vs the athletic 4 px)
- Slate-50 KPI backgrounds (vs pure white)
- No card hover lift (read-only artefacts, not interactive)
- More white space (16-20 px padding)
- Softer H1/H2 (24 px / 16 px, no marketing letter-spacing)

**Helpers:**

- **`financial_kpi(label, value, sub, accent)`** — heavier KPI tile.
  6 accent stripes (aspire / secondary / gold / success / warning / danger).
- **`variance_cell(value, currency)`** — coloured ▲▼ delta cell. Red for
  negative, green for positive. Currency-formatted via `fmt_currency`.
- **`totals_row(label, value, currency)`** — bold totals strip with
  slate-50 bg + 2 px top border.
- **`financial_tab_bar(tabs, value, tab_id)`** — clean underline tabs
  (vs the athletic chip toggle).
- **`financial_table(records, columns, totals_filter, negative_columns,
  right_align_columns, id)`** — wrapped `dash_table.DataTable` with the
  budget-app SUMMARY_TABLE_STYLE pattern: aspire-blue header,
  slate-50 TOTAL row when filter provided, red+bold negatives.

Promoted from aspire-budget-dashboard. Outside the
`.financial-report` scope the athletic style is unchanged — both
visual registers coexist in the same app if needed.

### Demo

- `/financial` page in showcase — full BEFORE/AFTER inside the scope.

## [0.14.0] — 2026-05-22

### Added — `aspire_dash.medical` module (extracted from medical-dashboard)

- **`body_silhouette(region_metric, max_value, title)`** — branded
  body-region heatmap card. Anatomical SVG (etal/bodymap, MIT licensed)
  with SAMS region names mapped onto 14 body parts. Pass a dict of
  `{SAMS region: metric value}` and the function fills each region
  with an Aspire-blue gradient based on the value-to-max ratio.

- **`injury_list(injuries)`** — multi-injury container. Each row is a
  v0.12 `injury_card`. Auto-renders branded `aspire_empty(...)` when
  the list is empty ("No active injuries — all squad fit to train").

- **`render_svg(region_metric, max_value)`** — lower-level helper if
  you want to embed the bare SVG without the card chrome.

- **`SAMS_TO_BODYMAP`** dict — exported so apps can audit which SAMS
  regions map to which bodymap IDs.

- **`/assets/body-bodymap.svg`** (33 KB) shipped with the package.
  `setup_app()` copies it into each consumer's `/assets/` automatically.

These were duplicated maintenance liabilities in medical-dashboard's
`components/body_silhouette.py`. Promoting upstream so attendance,
training-load, and the athlete profile pages across the portfolio can
all show the same body heatmap pattern.

## [0.13.0] — 2026-05-22

### Added — Whoop rings promoted from whoop_coach_dashboard

- **`metric_ring(value, pct, label, tone, size, unit)`** in v12_helpers.
  SVG donut with value-in-centre + percent arc. Six tones (good / warn
  / danger / aspire / secondary / gold). Replaces the hand-rolled
  `recovery_ring` / `value_ring` in whoop_coach_dashboard/components/
  rings.py (~140 LOC of duplicated SVG math).

- **`athlete_card_rings(name, rings, photo_url, meta, tone, href)`** —
  Whoop-style card with photo + name + up to 4 inline metric rings.
  `rings=[{value, pct, label, tone}]` — text values OR string values
  ("7h12") supported. Pairs with `metric_ring` internally. Direct
  port of whoop_coach_dashboard's components/athlete_card.py — the
  one Kenny called out as wanting saved upstream.

### Demo

- `/v12` page gains a new "11 · metric_ring + athlete_card_rings"
  section showing 4 standalone rings + 3 athlete cards (good / warn /
  danger tones) with the same Mohammed/Khaled/Ali sample data the
  whoop_coach_dashboard uses.

## [0.12.4] — 2026-05-22

### Fixed (CRITICAL — setup_app crashed on Connect)

- **Removed the broken `app.config.update({"requests_pathname_prefix"...})` block.**
  After Dash() runs, those keys are read-only on `app.config` — calling
  `update()` raises `AttributeError: Read-only: can only be set in the
  Dash constructor or during init_app()`. So 0.12.1's "Connect subpath
  fix" actually crashed every consumer at boot on Connect.

  The whole block was also redundant: Dash already reads
  `DASH_URL_BASE_PATHNAME` from the environment in its own constructor
  when `url_base_pathname` isn't passed explicitly. Connect sets this
  env var, so the prefix is picked up correctly by Dash itself. The
  sidebar/topnav helpers then resolve link hrefs through
  `dash.get_relative_path()` at render time and the prefixed paths
  flow through end-to-end.

  Caught by the DASH_VALD deploy — Connect job log showed the
  AttributeError on `setup_app(app)`.

## [0.12.3] — 2026-05-22

### Added

- **`aspire_dash.normalised_path(pathname)`** — canonical helper for any
  router callback that dispatches on `dcc.Location` pathname. Wraps
  `dash.strip_relative_path()` and normalises to a bare leading-slash
  path so dispatch dicts can use bare keys like `"/athletes"`.

  ```python
  from aspire_dash import normalised_path

  @callback(Output("page-content", "children"), Input("url", "pathname"))
  def route(pathname):
      return PAGES.get(normalised_path(pathname), default_page)
  ```

  **Why:** Connect serves apps under `/content/<GUID>/`. Without
  stripping the prefix, `pathname` is the full URL and bare-key
  dispatch dicts always miss → every click falls back to the default
  page. Caught in the DASH_VALD upgrade where bumping to 0.12.1 fixed
  the hrefs but the app's own router dict had bare keys like
  `"/athletes"` that didn't match the prefixed pathname.

  The pattern lives inside `aspire_dash.athlete._picker_visibility`
  already — promoted here so every router callback can call one helper.

## [0.12.2] — 2026-05-22

### Fixed (CRITICAL — setup_app crashed every consumer app)

- **`setup_app()` no longer raises `UnboundLocalError: os`.** The 0.12.1
  fix added a redundant `import os` inside the function body. Python's
  parser flags that as a local binding for the whole function, so the
  earlier `os.makedirs(app_assets)` call on line 108 threw
  `UnboundLocalError`. Removed the duplicate import — `os` is already
  imported at module top. Caught when VALD's pytest suite started
  failing with the import error after pulling 0.12.1.

## [0.12.1] — 2026-05-22

### Fixed (CRITICAL — sidebar nav broken on Connect)

- **Sidebar links now navigate correctly on Posit Connect.** Two-layer
  fix because the bug surfaced again in the VALD app + showcase:

  1. **`setup_app()` now reads `DASH_URL_BASE_PATHNAME` env var** (set by
     Connect for Python apps) and applies it to `app.config` —
     `requests_pathname_prefix` / `routes_pathname_prefix` /
     `url_base_pathname`. Without this, `dash.get_relative_path()` at
     module-load time always returned `"/foo"` instead of
     `"/content/<GUID>/foo"`, so clicks 404'd. **Every consumer app
     gets this fix for free on the next bump** — no app-side code change
     needed. Documented in [[feedback_connect_relative_path_links]].

  2. **Sidebar uses `html.A` instead of `dcc.Link`.** dcc.Link does
     client-side React-Router routing which has intermittent issues
     with Connect subpath + SSO + scrollable containers. html.A does a
     full-page nav (~200 ms extra) but is bulletproof across every
     Connect/proxy/SSO/cached-bundle scenario. Topnav stays on dcc.Link
     (it sits above the fold + the prefix fix now makes the href
     correct).

## [0.12.0] — 2026-05-22

10 new components ported from the `tools/forge/` Tailwind+DaisyUI
prototypes. **Zero API breaks** — all additions live in the new
`aspire_dash.v12_helpers` module + new CSS classes. Existing helpers
unchanged.

### Added (in `aspire_dash.v12_helpers`)

1. **`kpi_tile_v2(label, value, delta, delta_direction, sub, accent)`**
   — KPI tile with optional ▲▼ delta arrow + 6 accent-stripe colours
   (aspire / secondary / gold / success / warning / danger).
2. **`date_toolbar(prev_id, next_id, today_id, display_text)`**
   — unified `[◀ date ▶ TODAY]` control. Replaces the visually
   disjointed `dcc.DatePickerSingle + buttons + Today` pattern.
3. **`status_pill_v2(label, tone, icon, solid)`** — pill with leading
   icon + auto-icon-from-tone. 5 tones × subtle/solid = 10 variants.
4. **`athlete_card(name, photo_url, meta, score, tone, sub_metrics)`**
   — Whoop-style compact card: photo + name + meta + main score (tone-
   coloured) + up to 4 inline sub-metrics in tabular-nums.
5. **`aspire_grid_v2(grid_id, columnDefs, rowData, editable)`** —
   AG Grid wrapped with the new `.ag-theme-quartz.aspire-themed` CSS
   (uppercase aspire-blue header, slate borders, aspire-50 row hover).
6. **`aspire_loading(text, sub)`** — branded full-area loading state
   with the Aspire-blue ring spinner.
7. **`aspire_empty(text, hint, icon)`** — empty state with Aspire-blue
   tinted icon, friendly copy.
8. **`sparkline_tile(label, value, series, delta, color)`** — KPI value
   + inline mini-line-chart (Plotly), perfect for trend tiles.
9. **`injury_card(body_part, severity, status, detail, ...)`** —
   medical-domain card with severity-coloured left stripe.
10. **`asymmetry_bar(left_pct, right_pct)`** — VALD-style left/right
    split bar with deviation-coloured border (green <5%, amber 5-10%,
    red >10%).

### CSS additions in `00_aspire_base.css`

- `.kpi-delta-up/down/flat` colours
- `.date-toolbar` + `.dt-btn` + `.dt-display` + `.dt-today` (unified date control)
- `.status-pill.status-<tone>` (5 tones × `.is-solid` variant)
- `.athlete-mini-card` + `.tone-good/warn/danger/aspire` + `.amc-*` sub-elements
- `.ag-theme-aspire` (also applied via `.aspire-themed` modifier on quartz/alpine)
- `.aspire-loading-spinner` + `@keyframes aspire-spin`
- `.aspire-empty` + `.aspire-empty-icon`
- `.sparkline-tile` + `.spk-*`
- `.injury-card.severity-mild/moderate/severe/resolved`
- `.asymmetry-bar.dev-warn/danger`

### Demo

- New `/v12` page in the showcase — every new helper rendered with
  copy-pasteable code snippets. Pinned to top of sidebar nav.

## [0.11.0] — 2026-05-22

### Brand correction

- **Font: Inter → Poppins.** Sniff of https://www.aspire.qa confirms
  Poppins (weights 100-900 via Google Fonts) is the actual brand font.
  We were rendering off-brand for years. Inter stays loaded as the
  fallback for tabular-heavy contexts (better tabular-nums) via the new
  `data` font token in `brand.yml`.

### Changed (design-audit fixes — all visual, no API breaks)

- **Warmer page background `#f7f9fc`** (was `--slate-100 #f1f5f9`). Cards
  now read more elevated without needing heavier shadows.
- **3-tier elevation system** `--elev-1/2/3` with slate-tinted shadows
  instead of pure black. Existing `--shadow-sm/md/lg` kept as aliases.
- **Border radius collapsed to 8 px canonical.** `--radius-sm` and
  `--radius-lg` are now aliases for `--radius-md` (8 px). Was visually
  fragmented across 4 different sizes that no two components agreed on.
- **Card hover lift**: `.card`, `.budget-card`, `.athlete-card` all
  share the same 1 px translateY + elev-2 shadow on hover. Stripe/Linear/
  Whoop-style "premium analytics" feel.
- **Plotly defaults tightened** in `charts.py`: vertical gridlines
  removed, axis-line on Y dropped, horizontal legend at y=-0.18,
  margins tightened to `(40, 16, 8, 32)`, gridcolor dropped to slate-50
  (near-invisible). Existing charts pick this up automatically.

### Added

- `.kpi-tile` CSS class with `.accent-aspire / .accent-secondary /
  .accent-gold / .accent-success / .accent-warning / .accent-danger`
  modifiers. Sub-elements `.kpi-label`, `.kpi-value`, `.kpi-sub`
  give consistent type scale across the library.
- `.aspire-table` CSS class — uppercase header row with 2 px aspire-blue
  bottom border, slate-50 zebra striping, aspire-50 row hover. Drop-in
  for any plain `<table>` to make it feel branded.
- `.aspire-section-heading` CSS class — 5 px letter-spacing, weight
  500, uppercase Poppins. Matches the H2 style on aspire.qa marketing.
- `brand.yml`: new `data` font token for tabular contexts where Inter
  is preferable (medical tables, GCC medal counts, etc.).

## [0.10.1] — 2026-05-22

### Fixed

- **`sidebar()` nav links now route correctly under a Connect subpath.**
  Was using raw `href=item["href"]` which resolved to the Connect root
  (`posit.aspire.qa/skeletons`) instead of the app
  (`/content/<GUID>/skeletons`) — sidebar clicks silently 404'd in
  production deploys. Now uses `dash.get_relative_path(item["href"])`
  the same way `topnav()` did. Caught by the aspire_dash component
  showcase deploy.

## [0.10.0] — 2026-05-22

### Added

- **`skel_sync_overlay(caption, sub_caption, rows, overlay_id, height)`**
  in `skeletons.py`. Initial-load skeleton with spinning icon + caption
  + N shimmer placeholder rows. Hide via a callback on
  `Output(overlay_id, "style")` once your upstream sync completes.
  Caller pattern shipped in the fencing-planner Data Entry page
  (15-20 s SAMS cold sync). Pairs with a sibling Div that holds the
  real grid (`display: none` initial → revealed by the same callback).

- **`date_picker_single(picker_id, value, display_format, width)`** in
  `components/inputs.py`. Wrapper around `dcc.DatePickerSingle` with
  `"D MMM YYYY"` as the default format — avoids the **`ddd` rendering
  bug** in dash's underlying picker (renders `Tu19 19 May 2026`
  instead of `Tue 19 May 2026` because of broken token splitting).
  Docstring documents the safe vs unsafe format tokens.

- **`a4_report_shell(title, body, subtitle, back_href, ...)`** in
  `components/print_export.py`. Standard printable A4 layout:
  no-print toolbar (Back + Print button) above an A4-sized white page
  with the Aspire title bar and the caller's body. Lifted from
  weekly-report, fencer-report and monthly-brief pages in the fencing
  planner — same shape across all three.

- **`register_print_button(app, button_id)`** companion clientside
  callback to wire `window.print()` to a button.

- **`safe_markdown_label(name)`** utility: strips `[]()` from strings
  before they get embedded in markdown link labels. Defensive against
  upstream-data names that contain those characters.

- **`NUMERIC_COL_DEF`** preset in `tables.py`: `{type: numericColumn,
  cellDataType: number, cellEditor: agNumberCellEditor}`. Documented
  replacement for the custom `valueParser` shape that silently
  blocked edit mode in some dash-ag-grid 35.x builds.

- **`.skeleton-row` CSS rule** in `00_aspire_base.css` — backing for
  `skel_sync_overlay`.

### Changed

- **`aspire_grid` (`EDITABLE_GRID_OPTIONS`)** now includes
  `enterNavigatesVertically`, `enterNavigatesVerticallyAfterEdit`,
  `undoRedoCellEditing` — Excel-style Tab/Enter commit behaviour. Also
  explicitly notes in the docstring that **wrapping the grid in
  `dcc.Loading` is a footgun**: the spinner overlays on every
  cellClicked callback (even when the callback returns no_update),
  producing a 'screen reloads on click' visual flash. Use
  `skel_sync_overlay` as a sibling above the grid instead.

## [0.9.0] — 2026-05-20

### Changed

- **`components.py` split into a focused sub-package**: the 1,361-line
  single-file module is now `components/` with 6 submodules:
    nav            sidebar, topnav, header + active-link callbacks
    cards          card, summary_card, graph_card, info_box,
                   linear_step_card, file_upload_card, connect_user_chip
    kpi            kpi_tile, kpi_strip, kpi_tile_row, kpi_stat
    feedback       toast, badge, empty_state, loading_overlay,
                   status_pill, freshness_banner, confirm_modal
    inputs         toggle_group, filter_bar, dark_mode_toggle, aspire_tabs
    print_export   print_header, print_footer, export_buttons, send_export

  Backwards-compatible — every `from aspire_dash.components import X`
  keeps working via `components/__init__.py` re-exports. Direct
  submodule imports (`from aspire_dash.components.kpi import kpi_tile`)
  also supported for the more discriminating caller.

  Verified: aspire_dash 122/122 tests pass post-split, aspire-nutrition
  (downstream consumer) 237/237 tests pass against the new layout.

- Bumped `__version__` to 0.9.0 across `__init__.py` + `setup.py`.

## [0.8.0] — 2026-05-20

### Added

- **`tests/test_scaffold_e2e.py`** — end-to-end smoke for the scaffolder:
  runs `python -m aspire_dash new <name>`, AST-parses every generated
  `.py`, imports the app module, verifies modern components are used
  (`kpi_strip`, `skeletons`, `register_toast`, `truststore`), and (slow
  leg, gated on Playwright + Chrome) launches the scaffolded app in
  a subprocess and uses a real browser to verify the Home page renders
  with the KPI strip + callback-replaced content.
- Pytest `slow` marker registered in `pyproject.toml`.

### Changed

- **Deprecated `summary_card` + `stat_card`**: both now emit a
  `DeprecationWarning` pointing to `kpi_tile`. Aliases preserved
  through 0.x; will be removed at 1.0.
- Bumped `__version__` to 0.8.0 across `__init__.py` + `setup.py`.

### Fixed

- **Scaffolder template bugs caught by the e2e**: `MANIFEST`,
  `HOME_PY`, `REPORTS_PY`, `API_CLIENT_PY`, and `DEPLOY_SH` had
  doubled `{{}}` braces from a copy-paste of `.format()`-escape syntax
  even though those templates aren't `.format()`-ed. Result: invalid
  manifest.json, broken Home page callback (`Cannot read properties
  of undefined`). Replaced with proper single braces.

## [Unreleased]

### Added

- **`tests/`** — pytest suite covering import-smoke for every module,
  theme constants, all component-returning functions, observability
  counters, stats/timeseries helpers, time arithmetic, budget formatters,
  athlete picker, sports/viz/firstbeat renderers. **103 tests; ~1.2 s run.**
- **`.github/workflows/test.yml`** — CI matrix runs pytest on
  py3.10/3.11/3.12 + a separate `pip install .` smoke job on a fresh
  clone (catches `package_data` / wheel issues).
- **`__all__` lists** on the modules with stable public APIs:
  `observability`, `stats`, `timeseries`, `charts`, `layouts`.
  Larger modules (components, sports, athlete) intentionally deferred
  until the maintainer sets the contract.
- **README test-status badge.**

### Changed

- **`install_requires` now has upper bounds**: `dash>=2.14,<5`,
  `dash-bootstrap-components>=1.5,<3`, `plotly>=5.18,<7`,
  `pyyaml>=6.0,<7`, `dash-svg>=0.0.12,<1`. Prevents a silent break
  when downstream apps pip-install after a major release of any of
  these. Loosen when we've actually tested the new majors.
- **`extras_require={"test": [...]}`** — `pip install aspire_dash[test]`
  pulls pytest + numpy for downstream consumers who want to test
  against the live package.

## [0.6.0] — 2026-05-20

### Added

- **`aspire_dash.athlete`** — SAMS-style athlete picker, profile
  header, avatar, picker store wiring. Harvested from the nutrition
  + mapping apps so other dashboards don't reimplement the
  drill-down sport → roster → athlete pattern.
- **`aspire_dash.budget`** — currency / k / M / pct formatters,
  variance + utilisation cards, rollup chips. Harvested from the
  Aspire Budget FY26 report.
- **`aspire_dash.export`** — Excel + PDF download buttons,
  reportlab PDF builders, `send_pdf` helper. Harvested from the
  medical + budget reports.
- **`aspire_dash.tables`** — AG Grid presets (`aspire_grid`,
  `EDITABLE_GRID_OPTIONS`, dirty-tracking helper) so editable grids
  share one styling source.
- **`aspire_dash.time`** — period-mode dropdown filter,
  `period_mode_to_dates`, `sunday_of`/`monday_of`/`first_of_month`,
  `format_period_label`, `days_ago_chip_label`. Replaces the
  hand-rolled date-arithmetic in every app.
- **`aspire_dash.callbacks`** — reusable callback registrators:
  `register_period_filter`, `register_toast` + `dispatch_toast`,
  `register_pdf_download`, `register_url_active_nav`. Skip the 30-line
  boilerplate per app.
- **New components**: `status_pill`, `freshness_banner`, `kpi_stat`,
  `aspire_tabs`, `kpi_strip` (dict-driven one-liner).
- **Beefier scaffolder** (`python -m aspire_dash new <name>`):
  template now includes `kpi_strip`, skeleton-loaded card, working
  toast wiring, `api_client.py` with truststore + httpx,
  `.env.example`, `deploy.bat`/`deploy.sh`, and a real README.

### Notes
- All modules expose their public API via `from aspire_dash.X import …`
- `__main__.py` is now editable in one place — every Aspire app spun
  up from this version onwards inherits the same conventions.

## [0.5.0] — 2026-05-20

### Added

- **`aspire_dash.theme.band_color(band, as_hex=False)`** — shared map
  for the in/below/above classification used by KPI tiles + clinical
  reports. Also exports `BAND_BS` (bootstrap class) + `BAND_HEX`.
- **`aspire_dash.components.kpi_tile`** — generic KPI card with the
  Aspire signature: uppercase label, big value, unit subtitle,
  left-color accent stripe, optional vs-target progress bar.
- **`aspire_dash.components.kpi_tile_row`** — render a row from a
  spec list, optionally driven by `target_by_key`.
- **`aspire_dash.cache_prewarm.cache_prewarm(name, fns)`** —
  fire-and-forget daemon-thread warmer for TTL caches. Idempotent
  within a process. Used by the nutrition app on Dash boot so the
  SAMS picker is instant after a redeploy.

## [0.4.0] — 2026-05-19

### Added

- **`aspire_dash.skeletons`** — shimmer-loading placeholders.
  Primitives: `skel_line`, `skel_pill`, `skel_circle`, `skel_card`,
  `skel_tile`, `skel_row`. Composites: `skel_table_rows`,
  `skel_metric_tiles`, `skel_card_grid`, `skel_avatar_list`,
  `skel_kpi_strip`. CSS in `assets/02_aspire_skeletons.css`
  auto-copied by `setup_app`.

## [0.3.0] — 2026-05

### Added

- Initial public release with `sidebar`, `topnav`, `header`, `card`,
  `summary_card`, `toast`, `badge`, `empty_state`, `loading_overlay`,
  `dark_mode_toggle`, `filter_bar`, sports helpers (flags, badges,
  placement), `viz` (rings, sparklines), `firstbeat` (ACWR), and the
  CLI scaffolder.
