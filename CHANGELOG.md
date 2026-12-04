# Changelog

## v0.10.0 (2026-12-04)

Built on contract 6.0.0. Every total the bridges show is the run's own, contract-minimum (SLA) alerts
reach every mission control system, and a pass's trace is available opt-in.

### For operators

- The next 24 hours (COSMOS `NEXT_24H`, Yamcs `passes_next_24h` and
  `expected_gb_next_24h_p50`, the Forecast page's tiles) read Constellation's own day total
  (`totals.next_24h.overall`), not its satellites added up, so they match the platform to the
  last digit.
- COSMOS `CAPACITY`: `PASSES`, `SELLABLE_MIN` and `GB_P50` are the capacity run's totals as
  Constellation serves them (`totals.overall`, over the run's window, a day by default), not
  its antenna-days added up, which counted a satellite heard by two antennas twice. 0 when a
  run serves no totals. `GB_P10` reads 0, as Constellation totals no p10.
- The Forecast page (Open MCT, Yamcs, COSMOS) draws only what Constellation totals: the pass
  chart is each satellite's expected GB over the next 24 hours (`totals.next_24h.by_satellite`)
  in place of an hourly line that added passes up, the antenna breakdowns read
  `totals.by_antenna` over the whole run, and the audit's stations read `totals.by_station`. A
  run with no totals served says so.
- Lattice rounds every number as the platform does (half away from zero: a -1.25 dB margin
  reads -1.3, not -1.2) and says a pass trace in words (`clear sky`, not `clear_sky`); a
  limit or cause of `none` is left out rather than read as "limited by none".
- Yamcs with `TRACE=1`: when the next pass has no trace, `next_pass_usable_s`,
  `next_pass_duration_s` and `next_pass_worst_margin_db` turn NaN instead of keeping the last
  pass's numbers.
- Contract-minimum (SLA) alerts reach every mission control system. Constellation publishes each
  `minimum_at_risk` and `minimum_missed` alert as its own feed entry
  (`constellation.sla_alert/v1`); each bridge shows it once per alert key, keeps the keys it
  showed in its state so a restart or a reread feed shows none twice, uses the alert's numbers as
  sent, and reports no delivery for it (it is no run).
  - Yamcs: one event, `WARNING` at risk, `CRITICAL` missed, `INFO` once an at-risk alert clears,
    and new `/ConstellationForecast/minimum_*` parameters holding the latest alert
    (`minimum_amount` is the forecast at risk, what was delivered once missed). The jar's mission database adds them, so install the new jar with the bridge.
  - COSMOS: a new `MINIMUM` packet (its `LEVEL` turns yellow at risk, red missed) and a "Contract
    minimum" tab on the screen, and a line in Log Messages, a warning at risk or missed. Upgrade
    by unloading the old plugin and loading this one.
  - Lattice: an asset entity per minimum and period carrying a caution (at risk) or a warning
    (missed), until its period ends, it clears, or a day after a miss. An alert counts as shown
    only once Lattice took it.
  - Open MCT, reading the API: a "Contract minimum alerts" object listing the open alerts, and an
    Open MCT notification once per alert key in each browser.
- Pass traces, opt-in and off by default: the next pass's trace as Constellation sends it
  (usable seconds, conditions, what limits it, its worst margin, its cause and when). A pass from
  a run before traces reads as before. Named "trace", not "profile", so it is not mistaken for a
  MODCOD or modem profile.
  - COSMOS: plugin variable `trace` `on` injects a new `PASS_TRACE` packet and adds a "Pass
    trace" tab to the screen (`TRACED` is `NO` for a pass without one).
  - Yamcs: `TRACE=1` sets new `next_pass_usable_s`, `next_pass_conditions`, `next_pass_limit`,
    `next_pass_worst_*` and related parameters; install the new jar with the bridge.
  - Lattice: `TRACE=true` adds the trace to each pass's status row and entity description.
  - Deprecated: the earlier name of the switch, `pass_profile` (COSMOS) and `PASS_PROFILE`
    (Yamcs, Lattice), still turns it on for one release and goes in the one after. Where both
    are set, `TRACE` wins.

### For bridge authors

- Python `Item.minimum` and TypeScript `Result.minimum` (`gb`, `status` met, under or at_risk:
  how a priced pass stands against the per-pass contract minimum), and `radio_id` and `band` on
  the entity (the satellite downlink radio a pass or link uses), all optional.
- An SLA alert entry carries a resource with `constellation.kind` `sla_alert` and no run: the
  Python, TypeScript and Go `unpack` leave it out, so a custom bridge reads on past it and
  reports nothing. `constellation_space.results.sla_alerts()` reads them. `constellation
  conformance` adds one to the mock and checks it is never reported (23 checks).

### For developers

- CI takes the Yamcs jars from the `yamcs/example-simulation` image instead of Maven Central, which
  rate-limits GitHub's runners; `build.sh` downloads them as before when `YAMCS_IMAGE` is unset.

- `tests/test_no_sums.py` fails when a bridge adds up GB, passes or minutes that Constellation
  totals itself; read the run's totals (`results.run_totals`) instead.
- Python `Item.profile` is gone: contract 6.0.0 names the field `trace`, and
  `trace_summary()` no longer falls back to `profile`.
- `Item` types an optional `trace` (`PassTrace`): a priced pass's kept points (AOS,
  peak, LOS, MODCOD switches, outage and rain edges), usable seconds, conditions, limit, worst
  step and outage slices. `constellation_space.results.trace_summary()` reads its summary
  fields as sent, None where one is missing.

## v0.9.0 (2026-12-01)

Built on contract 3.0.0, which has no demo fleet. The bridges show totals the way Constellation
serves them and never add passes up themselves.

### For operators

- Lattice: an approved swap is reported `acted` only when Lattice shows it. One on an antenna
  the output's mapping leaves out, one the network config does not list, or one whose antenna
  shows no advisories is reported `refused` with the reason. The bridge reads the network config
  again before each batch of new runs, so an antenna added since its start is not refused.
- Yamcs, COSMOS and the Forecast view never add up passes: overlapping passes of one radio or
  antenna were each counted, so a day could read twice its real GB. Every total is the run's as
  Constellation serves it (`GET /predictions?run_id=`, `totals`), read once per run: Yamcs
  `passes_next_24h` and `expected_gb_next_24h_p50` and COSMOS `NEXT_24H` are the day from when
  the pass run was made (`totals.next_24h`), and the view's tiles read the run's totals (the
  swap tile is now the GB the counted swaps recover). A run Constellation serves no totals for,
  as before it served them, shows none: Yamcs sets neither parameter, COSMOS injects no
  `NEXT_24H`, and the tiles show —. `NEXT_24H EXPECTED_GB_P10` is 0, as no p10 is totalled.
- Each pass says where it comes from (`entity.source`: computed from orbits, or a continuous
  slot of one UTC day): COSMOS `NEXT_PASS` gains `SOURCE` (appended, so earlier items keep their
  place), Yamcs timeline items a `source` property, Lattice pass entities a "Source:" sentence,
  and the Forecast view's ledger a Source line.
- COSMOS: `CAPACITY` gains `PARTIAL_DAY`, `YES` when the run's window covers only part of the
  day, so its numbers are that part's (appended). Every FLOAT item is 64-bit and every injected
  float is rounded to 3 decimals, so scripts and Data Extractor read 10.123, not 10.12300014.
  The packets change size, so upgrade by unloading the old plugin (`cli unload`) and loading this
  one. A pass given up for outcomes is logged once, not every poll.
- Open MCT (`api` source): a run's time is when it was made, not when the page read it.
- Yamcs: a run published again (an approval added to it) is passed over without logging "a newer
  run of its workflow follows".
- Lattice: with no floor (0 GB), the antenna and its status rows no longer say a pass is "ok" or
  "clears the 0.0 GB floor".

### For developers

- The bridges, the Go bridge package and the TypeScript client word a refused outcome (409
  `action_not_sent`) as "one was declined, so never sent": Constellation has no demo fleet.
  The README and `constellation help` call the mock's scenario sample runs.
- Python and TypeScript models: a swap action's `counted`, `recovered_gb` and `counted_reason`.
  Sum `recovered_gb` for what swaps recover, never `gain_gb`; a swap with `counted: false` is
  advice only.

## v0.8.6 (2026-11-25)

Every bridge, scaffold and view shows one typical value, the expected GB (`expected_gb.p50`), and
never a p10 or p90.

### For operators

- Lattice: a ReservePass task is allowed when the pass's expected GB reaches the floor, as the
  Platform labels it. It was held to the p10, so a pass the Platform read as clearing the floor
  could be denied. Antenna and pass entities, task results and decisions in Lattice Objects carry
  the expected GB alone (`expectedGb: {p50}`, the ledger without p10/p90), and the task result's
  floor is `minGb` (was `minP10Gb`), a decision's `min_gb` (was `min_p10_gb`).
- Lattice: the env floor is `MIN_GB`. `MIN_P10_GB` still works as a deprecated name, read when
  `MIN_GB` is unset, with one line at start saying to rename it.
- Forecast view (Yamcs, COSMOS, Open MCT): the expected GB per hour is a line with no p10 to p90
  band. Tables, bars, the ledger and RFI show the expected value alone.
- COSMOS: the screen shows "GB expected" and drops the p10 and p90 rows. `EXPECTED_GB_P10`,
  `EXPECTED_GB_P90`, `KEEPS_GB_P10` and `GB_P10` stay in their packets only so layouts don't
  break. They are deprecated and can differ from the expected GB, so read the matching `_P50`.
- Yamcs: timeline items no longer carry `expected_gb_p10` or `expected_gb_p90`.
  `next_pass_expected_gb_p10` and `_p90` stay in the MDB only so displays don't break. They are
  deprecated, so read `next_pass_expected_gb_p50`.
- COSMOS: the bridge signs in again when COSMOS ends its session, as setting or changing the
  COSMOS password does. Before, every inject failed with "Token is invalid" until the plugin
  restarted, and the forecast went stale with no word in Constellation.
- COSMOS: `NEXT_PASS` gains `AT_RISK`, `YES` when the pass is at risk as on the Platform's Passes
  tab (expected to deliver nothing or under the workspace's contract minimum, a value its pricing
  left unfilled, or flagged by a workflow), yellow in Limits Monitor, and `CONTRACT_MIN_GB`.
  `NEXT_24H` gains `AT_RISK`, the passes at risk in the next 24 hours. Appended, so earlier items
  keep their place.
- COSMOS: the `satellites` variable (`sat-1=KESTREL1 ...`) gives each satellite a
  `NEXT_PASS_<NAME>` packet of its own, so a spacecraft's screen and scripts can wait on its own
  next pass rather than the fleet's.
- COSMOS: `HELD`, the soonest swap Constellation holds for a decision, as advice, with its run
  and item ids. With the `approvals` variable on, the `APPROVE_SWAP` and `DECLINE_SWAP` commands
  (hazardous, so COSMOS asks first) decide it through Constellation, and the screen has Approve
  and Decline buttons. The key then needs `act:approve`.
- COSMOS: the `outcomes` variable (`sat-1=SAT1_INT ...`) sends what each forecast pass of a
  mapped satellite delivered, the bytes COSMOS received on its interface between AOS and LOS, to
  Constellation as a contact record (`POST /telemetry`), so the audit and calibration need no pass
  log. A pass that brought nothing is not sent. The key then needs `telemetry:write`.
- COSMOS Enterprise: with the `timeline` variable on, the next 48 hours of forecast passes are
  reserve activities on a `CONSTELLATION` timeline, which Enterprise's Calendar shows. COSMOS Core
  runs no timelines (a timeline made there has COSMOS restart Enterprise's timeline worker every
  few seconds), so on Core the bridge says so in its log and makes none. The timeline is
  Enterprise-only and has not been tested on COSMOS Enterprise yet.
- COSMOS: `CONSTELLATION/lib/constellation_forecast.py` for Script Runner: `forecast_passes`,
  `next_forecast_pass`, `modcod_plan`, `held_swap`, `approve_held_swap` and `decline_held_swap`,
  read from what the bridge writes into COSMOS, with the script's own sign-in.
- COSMOS: the `FORECAST` screen leads with the swap waiting on your decision (its advice in
  full, minutes left, Approve and Decline), beside the next pass, the next 24 hours and when the
  latest run arrived. Each satellite's next pass is a table with headers, times are no longer cut
  off, and the rain-fade swaps, capacity and MODCOD plan sit in tabs below. `RUN` gains
  `RECEIVED`, when the run arrived, as COSMOS's own received time of `RUN` moves with every
  minute's refresh.

### For developers

- The Python, Go and TypeScript `Bridge` base classes, and so every `constellation bridge new`
  scaffold, report what `act()` did with each approval in the run's delivery report
  (`actions: [{action_id, decision_id, outcome, reason}]`), so the Platform shows "Sent to your MCS
  at ..." or "Not sent to your MCS: <reason>". They reported only an `acted` count before.
  - `act()` returns true when done, or false or a reason (a string, in Go an error) when your
    system will not do it. An exception (Go: an error) is now a refusal with its message, no
    longer a retried run. An approval past its decide-by time is reported refused.
  - Each decision is handed to `act()` and reported once, whatever it returned, across runs and
    restarts. A bridge without `act()` (Python and TypeScript: one returning None or undefined)
    reports nothing.
  - Declined and pending actions are never reported. When Constellation refuses the outcomes (409
    `action_not_sent` for a declined or demo decision, `unknown_decision`, or 422 from an older
    API), the bridge logs it once, sends the delivery without them and never retries them. The
    Python template now catches these from its own client too: it read only urllib's error code.
  - The Go client retries a 429, a 5xx or a failed connection three times with backoff, as the
    Python and TypeScript clients do.
- `constellation conformance` checks that a bridge reports one outcome for each approval it was
  sent (22 checks), and the mock takes `actions` in delivery reports, refusing an unknown decision
  (409) as the API does.
- The bridge scaffolds (`constellation bridge new`) and the custom bridge examples ask for
  `min_gb`, "Only passes expected to deliver at least (GB)", and filter on `value.p50`. They
  asked for `min_p10_gb` "(GB, p10)" and filtered on the p10.
- The Python, Go and TypeScript `Bridge` base classes still accept a manifest that sets
  `min_p10_gb`: they hand it to `apply()` and `act()` as `min_gb` too, and log one deprecation
  line.

## v0.8.5 (2026-11-24)

v0.8.4 was never published to PyPI, npm, RubyGems or Maven (only its ghcr images were pushed); its
changes ship here, with the wording fixes below.

### For operators

- Bridges and `constellation conformance` say an approved action is past its decide-by time, not
  its "cancel deadline". A ground network's own cancel-by time on an offer or a held booking keeps
  its name.
- Forecast view (Yamcs, COSMOS, Open MCT): the rain-fade swap chart shows what the advice adds to
  each at-risk pass (the GB expected in the rain, and that plus `gain_gb`), not the pass's p10
  against its p50, which are equal on a forward forecast.
- Rain-fade swaps read as advice everywhere: "Add a backup pass" (keep this one) or "Move to the
  backup", with the gain over doing nothing (`gain_gb`) and why, and a decide-by time. Never
  "cancel": Constellation books and cancels nothing. The loss is the note's "Rain costs N% of its
  dry X GB", else the GB expected in the rain, never a p10 that equals the p50.
- Yamcs: a timeline item for each open swap's backup pass, AOS to LOS with its expected GB; the
  pass's own item names the backup pass, its AOS and LOS and the decision.
- Yamcs: no duplicate events after a bridge restart. The last event per item is kept in
  `STATE_DIR` (`yamcs-bridge-sent.json`), so a republished run writes nothing Yamcs already holds.
- Yamcs: `compose.yaml` and `.env.example` show how to join the Yamcs container's Docker network.
- COSMOS: `SWAP` gains `ADVICE`, `BACKUP_LOS`, `BACKUP_GB` and `GAIN_GB` (appended, so earlier
  items keep their place). `KEEPS_GB_P10` is deprecated and off the screen; `DEADLINE` is
  "Decide by"; `EXPECTED_GB_P50` is the GB expected in the rain, not "GB if dry".
- Lattice: a ReservePass task on a swap's backup pass is decided from the swap's own action (its
  AOS, LOS and expected GB), with no pass-yield feed needed. Only approved advice to move
  (`action: move`) denies the original; advice to add keeps it taskable.
- Yamcs, COSMOS and Lattice report each approved action's outcome in the delivery report
  (`actions`: acted, or refused when it arrived past its decide-by time). An API from before
  outcomes still gets the delivery, sent again without them.
- Open MCT: the plugin installs Open MCT 4.3.1's `PlanLayout`, or `Plan` in versions that name it
  so; the passes object was "Unknown Type" in stock 4.3.1.

### For developers

- The `act` scaffolds (`constellation new python|go|ts`) and the SDK docs no longer say "book the
  backup pass, cancel the original". A swap is advice: `add` a backup pass and keep this one, or
  `move` to the backup; the scaffolds show where your own booking calls go for each.
- An approved action is "advice to act on", not "an instruction to carry out".
- Built against contract 2.8.1 (was 2.1.0), which adds the advisory swap fields and per-action outcomes.
- Python (`constellation_space.models`) and TypeScript (`types.ts`) declare the advisory swap
  fields on an action, all optional: `action` (`add` or `move`; read any other value as `add`),
  `reason` (`adds_capacity`, `overlap`, `paid_booking` or `original_empty`), the backup pass's
  `to_until`, `to_duration_s` and `to_gb`, and `gain_gb`, the GB the advice adds over doing
  nothing at the p50.
- `gain_gb_p10` is deprecated: use `gain_gb`. It stays declared on both models for now.

## v0.8.3 (2026-11-20)

- Forecast view (Yamcs, COSMOS, Open MCT): a MODCOD plan's row says how many times the MODCOD
  changes over the pass ("3 changes"), counted as the COSMOS `MODCOD CHANGES` item and the
  Lattice bridge count them: the steps after the one at AOS. It said "N MODCODs" and counted
  every step, so a plan that stepped up and back down read "10 MODCODs".
- Forecast view: the ledger shows a probability or share as a percent (`success 97%`), as the
  lock-loss risk already was, not rounded to one decimal (`1.0 probability`).
- Forecast view: chart labels show GB at one decimal everywhere (`164.0`, `96.0`) and counts as
  whole numbers (the MODCOD mix).
- Forecast view: the Passes tab opens on pass yield when a MODCOD plan is there too, whatever
  order the workflows are listed in.
- COSMOS: `MODCOD` shows the plan of the next pass to start, as `NEXT_PASS` does, not a pass
  already under way, and reads `NONE` with no plan ahead. `PLANNED_PASSES` counts the passes
  ahead with a plan.
- COSMOS: `SWAP MINUTES_TO_DEADLINE` says when it turns yellow (30 minutes or less) and red (15
  or less). COSMOS limits include the value at the limit, so 15.0 is red. The limits are
  unchanged.

## v0.8.2 (2026-11-20)

- COSMOS: a new OpenC3 Store cover image (`public/store_img.png`).
- Plainer wording across the connectors: the Forecast view header drops its chip and says
  "Predictions from Constellation workflows.", and the COSMOS screen title, packet and gem
  descriptions, Open MCT, Yamcs and Lattice texts drop the repeated "not measured telemetry" and
  "not a scheduled contact" lines.

## v0.8.1 (2026-11-19)

- The COSMOS plugin is ready for the OpenC3 Store: the gem carries the store title, keywords,
  cover image (`public/store_img.png`), access type and minimum COSMOS version (7.0.0), the
  Apache-2.0 LICENSE, and the COSMOS guide as its homepage.
- CI installs the COSMOS gem into stock COSMOS Core 7.5.1 and 7.0.0 with the COSMOS CLI and checks that
  the bridge fills the `CONSTELLATION` packets, the screen is listed and the Forecast tool is
  served.
- COSMOS: a `CONSTELLATION FORECAST` Telemetry Viewer screen shows every packet.
- COSMOS: the bridge logs to COSMOS's log messages (CmdTlmServer), says what to do with no key or
  no runs yet, says an API outage once and keeps the forecast it holds fresh meanwhile, and
  while a refused key or a plan or rate hold-off waits too, so the minutes left to a swap and the
  next pass keep moving.
- COSMOS: a `consumer` the API would refuse (it takes lowercase letters, digits and hyphens) and
  a plain-http API URL to another host are each said once at start, and the bridge waits rather
  than exit and be respawned by COSMOS over and over.
- COSMOS: `NEXT_PASS` is the next AOS, as the Forecast tool shows it, not a pass already under
  way. A packet is injected only once a run of its kind has arrived, so a kind not sent shows no
  value rather than `NONE` and 0. `NEXT_PASS`, `CAPACITY` and `MODCOD` read `NONE` when a run of
  their kind leaves nothing to show, rather than keep the last run's values. `SWAP PENDING`
  counts a held swap only until the API would expire it (its cancel deadline, else its pass's
  start). Floats show at the precision they are sent, and the summed GB items (`NEXT_24H` and
  `CAPACITY`) are 64-bit so a large sum keeps its third decimal. A string longer than its item
  (an id the API allows) is cut to fit, where COSMOS would drop the whole packet. `RUN` and its
  screen box say they are the latest run received, of any kind, and `MODCOD MIN_SINR_DB` that it
  is the lowest SINR at a MODCOD change.
- COSMOS: the Forecast tool says no forecasts yet, not "COSMOS answered 500", before the first
  run on COSMOS before 7.5, whose storage API answers 500 for a file not written yet.
- Python client and bridges: a call carrying the API key follows no redirect, so the key never
  goes to another host or over plain http.
- COSMOS: a bridge repointed at another API starts afresh rather than at the old API's cursor.
- COSMOS: the Forecast tool takes COSMOS's title bar and theme colours; the install dialog says
  where the API key goes.
- Forecast view (Yamcs, COSMOS, Open MCT): the GB chart's axis reaches the highest hour; a swap
  run whose swaps are all held for approval no longer reads as no risk; held approvals are counted
  once, not again in the section header; and the header says nothing shown is measured
  telemetry.
- Built against API contract 2.1.0, as v0.8.0.

## v0.8.0 (2026-11-18)

- Built against API contract 2.1.0 (was 1.6.0). Contract 2.0.0 is a major release: it removed
  three MCP tools, each replaced by one that already exists or is added in the same contract:
  `get_fleet` by `get_topology`, `get_telemetry_v2` by `get_telemetry`, and `send_telemetry_v2`
  by `send_telemetry`. An MCP client calling the old names must move to the new ones.
- The API gains `DELETE /topology/demo-fleet`, and `get_predictions` takes `target_at` and the
  model families `demand`, `rfi`, `snr`, `ssa` and `weather-attenuation`.
- The Python and TypeScript result types take the GSaaS booking fields: `Action.to_offer`,
  `Action.from_held` and `Entity.booking`, all optional.
- The bridges' protocol is unchanged, so 0.7.x bridges keep working.

## v0.7.1 (2026-11-12)

- Built against API contract 1.6.0 (was 1.5.1). The MCP tools gained `get_passes` and paged
  `get_run`; the bridges' protocol is unchanged, so 0.7.0 bridges keep working.
- npm publishes with trusted publishing (OIDC) and provenance, with no token.
- The Open MCT plugin's header no longer says to wait for an API release before using the API
  source.
- README and CHANGELOG name the contract each release was built against.

## v0.7.0 (2026-11-12)

The first public release. Every package, image and plugin is 0.7.0, built against API contract
1.5.1.

- Bridges for Yamcs (a plugin jar with the Forecast page and `/ConstellationForecast`
  parameters, and a bridge image), OpenC3 COSMOS (a plugin gem with a target, a Forecast tool and
  a bridge microservice), Anduril Lattice (a bridge image publishing antennas and passes and
  answering ReservePass tasks) and Open MCT (a one-file plugin reading the results feed or Yamcs).
- `constellation-space` on PyPI and `@constellationspace/client` on npm: API clients, the
  workflow results protocol, and a bridge base class that checks in, keeps its cursor, starts at
  the newest run, applies each run once and acts on each approval exactly once.
- The `constellation` CLI: `login`, `results tail`, `mock`, `conformance`, `bridge new` (Python,
  TypeScript and Go scaffolds), `bridge run` and `verify`; and its Go `results` package for Go
  bridges.
- A first start asks the API where to read from (`GET /predictions/feed?from=latest`) and stops
  with a plain error against an API that does not answer it: the bridges need contract 1.5.0 or
  later.
- Releases also publish the Yamcs jar to Maven Central (`space.constellation:constellation-yamcs`),
  the COSMOS gem to RubyGems and the bridge images to `ghcr.io/constellationhq`.
- Every release is signed keyless with Sigstore, with an SBOM per artifact, `SHA256SUMS`, and a
  GitHub build provenance attestation; `constellation verify` checks a download.
