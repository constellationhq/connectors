# Changelog

The published contract's versions, each the release contract-v<version>. Nobody edits a version
here: on a push to main the publish computes it from the latest release (an addition is a minor
bump, a removal DEPRECATIONS.md lists a major one, any other change a patch) and the bundle's
CHANGELOG.md is this file with each later release's computed changes added above the newest
entry.

## 6.0.4

-        "description": "Save a workflow's name and graph as the slug's next version. A graph the validator finds\nissues with is refused whole, with every issue. A slug never used before needs no create; a\nworkflow created with create=true starts with none of the runs made under its slug before\n(a deleted workflow's, or test runs of an abandoned draft) and none of a deleted one's\ndecisions, and its version numbers carry on from a deleted one's, so a version number\nnever names two graphs. A save that changes nothing keeps the latest version.",
-        "description": "The issues saving this graph under the slug would meet, each naming its node or edge, a\nfeature beyond the account's plan among them; nothing is saved.",
-    "description": "Save a workflow under a slug as a new version: a name and a graph of nodes ({id, kind, ref, params, position}) and edges ({id, from: {node, port}, to: {node, port}}). Kinds: input (passes or links: step_s, satellite_ids, antenna_ids), lane (the model a step reads: snr, weather, demand, rfi, ssa), transform (sinr, capacity, success, expected_gb, sum_by, modcod_schedule, swap, ledger, lock_loss), condition (threshold: column, quantile, op, value; ports true and false), output (predictions, exactly one; feed; destination). Start from a template's graph (list_workflows with templates true). A graph with issues is refused with each one. A slug whose workflow was deleted is refused (404 unknown_workflow) unless create is true, which starts a new workflow under it with none of the deleted one's runs or decisions. Requires the workflows:write or config:write scope and a live key.",

## 6.0.3

- Descriptions only.

## 6.0.2

-          "description": "With radio_id: the radio's band, its stated band, else the band holding its frequency.",

## 6.0.1

-            "description": "A run's items in pages of this many, with next_page while more are left.",
-              "description": "A run's items in pages of this many, with next_page while more are left.",
-    "description": "A run by run_id, or a workflow's newest finished run by its slug (workflow; 409 no_finished_run until one finishes). Answers the run's status (queued, running, done, failed or cancelled) and, when done, its items: each names its entity (type pass, link or antenna, with its ids) and target_at, with its value in value.p50 (p10 and p90 equal it until a model returns a spread) and the explain ledger naming each model's value and source. A held action on an item carries its action_status. A run can hold thousands of items, so read them in pages: page_records items from page (next_page while more are left), and narrow with satellite_id, antenna_id, station_id or pass_id. Not counted as a prediction. Requires the predictions:read scope and a live key.",

## 6.0.0

- added `enum workflow-result.schema.json/properties/trace/properties/conditions/anyOf/0 "clear_sky"`
- added `enum workflow-result.schema.json/properties/trace/properties/conditions/anyOf/0 "no_link"`
- added `enum workflow-result.schema.json/properties/trace/properties/conditions/anyOf/0 "outage"`
- added `enum workflow-result.schema.json/properties/trace/properties/conditions/anyOf/0 "rain"`
- added `enum workflow-result.schema.json/properties/trace/properties/limit/anyOf/0 "equipment"`
- added `enum workflow-result.schema.json/properties/trace/properties/limit/anyOf/0 "geometry"`
- added `enum workflow-result.schema.json/properties/trace/properties/limit/anyOf/0 "interference"`
- added `enum workflow-result.schema.json/properties/trace/properties/limit/anyOf/0 "none"`
- added `enum workflow-result.schema.json/properties/trace/properties/limit/anyOf/0 "weather"`
- added `enum workflow-result.schema.json/properties/trace/properties/points/items/properties/kind/anyOf/0 "aos"`
- added `enum workflow-result.schema.json/properties/trace/properties/points/items/properties/kind/anyOf/0 "los"`
- added `enum workflow-result.schema.json/properties/trace/properties/points/items/properties/kind/anyOf/0 "modcod_change"`
- added `enum workflow-result.schema.json/properties/trace/properties/points/items/properties/kind/anyOf/0 "outage_end"`
- added `enum workflow-result.schema.json/properties/trace/properties/points/items/properties/kind/anyOf/0 "outage_start"`
- added `enum workflow-result.schema.json/properties/trace/properties/points/items/properties/kind/anyOf/0 "peak"`
- added `enum workflow-result.schema.json/properties/trace/properties/points/items/properties/kind/anyOf/0 "rain_end"`
- added `enum workflow-result.schema.json/properties/trace/properties/points/items/properties/kind/anyOf/0 "rain_start"`
- added `enum workflow-result.schema.json/properties/trace/properties/points/items/properties/kind/anyOf/0 "step"`
- added `enum workflow-result.schema.json/properties/trace/properties/slices/items/properties/cause/anyOf/0 "elevation"`
- added `enum workflow-result.schema.json/properties/trace/properties/slices/items/properties/cause/anyOf/0 "interference"`
- added `enum workflow-result.schema.json/properties/trace/properties/slices/items/properties/cause/anyOf/0 "none"`
- added `enum workflow-result.schema.json/properties/trace/properties/slices/items/properties/cause/anyOf/0 "rain"`
- added `enum workflow-result.schema.json/properties/trace/properties/truncated/items/anyOf/0 "aos"`
- added `enum workflow-result.schema.json/properties/trace/properties/truncated/items/anyOf/0 "los"`
- added `enum workflow-result.schema.json/properties/trace/properties/worst/properties/cause/anyOf/0 "elevation"`
- added `enum workflow-result.schema.json/properties/trace/properties/worst/properties/cause/anyOf/0 "interference"`
- added `enum workflow-result.schema.json/properties/trace/properties/worst/properties/cause/anyOf/0 "none"`
- added `enum workflow-result.schema.json/properties/trace/properties/worst/properties/cause/anyOf/0 "rain"`
- added `field workflow-result.schema.json/properties/trace`
- added `field workflow-result.schema.json/properties/trace/properties/aos`
- added `field workflow-result.schema.json/properties/trace/properties/at`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/aos`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/clear_sky_margin_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/elevation_deg`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/margin_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/modcod`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/rain_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/rate_mbps`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/sinr_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/snr_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/t`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/los`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/clear_sky_margin_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/elevation_deg`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/margin_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/modcod`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/rain_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/rate_mbps`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/sinr_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/snr_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/t`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/peak`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/clear_sky_margin_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/elevation_deg`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/margin_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/modcod`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/rain_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/rate_mbps`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/sinr_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/snr_db`
- added `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/t`
- added `field workflow-result.schema.json/properties/trace/properties/conditions`
- added `field workflow-result.schema.json/properties/trace/properties/duration_s`
- added `field workflow-result.schema.json/properties/trace/properties/limit`
- added `field workflow-result.schema.json/properties/trace/properties/los`
- added `field workflow-result.schema.json/properties/trace/properties/peak_at`
- added `field workflow-result.schema.json/properties/trace/properties/points`
- added `field workflow-result.schema.json/properties/trace/properties/points/items/properties/clear_sky_margin_db`
- added `field workflow-result.schema.json/properties/trace/properties/points/items/properties/elevation_deg`
- added `field workflow-result.schema.json/properties/trace/properties/points/items/properties/kind`
- added `field workflow-result.schema.json/properties/trace/properties/points/items/properties/margin_db`
- added `field workflow-result.schema.json/properties/trace/properties/points/items/properties/modcod`
- added `field workflow-result.schema.json/properties/trace/properties/points/items/properties/rain_db`
- added `field workflow-result.schema.json/properties/trace/properties/points/items/properties/rate_mbps`
- added `field workflow-result.schema.json/properties/trace/properties/points/items/properties/sinr_db`
- added `field workflow-result.schema.json/properties/trace/properties/points/items/properties/snr_db`
- added `field workflow-result.schema.json/properties/trace/properties/points/items/properties/t`
- added `field workflow-result.schema.json/properties/trace/properties/required_snr_db`
- added `field workflow-result.schema.json/properties/trace/properties/slices`
- added `field workflow-result.schema.json/properties/trace/properties/slices/items/properties/cause`
- added `field workflow-result.schema.json/properties/trace/properties/slices/items/properties/from`
- added `field workflow-result.schema.json/properties/trace/properties/slices/items/properties/min_margin_db`
- added `field workflow-result.schema.json/properties/trace/properties/slices/items/properties/to`
- added `field workflow-result.schema.json/properties/trace/properties/truncated`
- added `field workflow-result.schema.json/properties/trace/properties/usable_s`
- added `field workflow-result.schema.json/properties/trace/properties/worst`
- added `field workflow-result.schema.json/properties/trace/properties/worst/properties/at`
- added `field workflow-result.schema.json/properties/trace/properties/worst/properties/cause`
- added `field workflow-result.schema.json/properties/trace/properties/worst/properties/margin_db`
- removed `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "clear_sky"`
- removed `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "no_link"`
- removed `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "outage"`
- removed `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "rain"`
- removed `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "equipment"`
- removed `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "geometry"`
- removed `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "interference"`
- removed `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "none"`
- removed `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "weather"`
- removed `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "aos"`
- removed `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "los"`
- removed `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "modcod_change"`
- removed `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "outage_end"`
- removed `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "outage_start"`
- removed `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "peak"`
- removed `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "rain_end"`
- removed `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "rain_start"`
- removed `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "step"`
- removed `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "elevation"`
- removed `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "interference"`
- removed `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "none"`
- removed `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "rain"`
- removed `enum workflow-result.schema.json/properties/profile/properties/truncated/items/anyOf/0 "aos"`
- removed `enum workflow-result.schema.json/properties/profile/properties/truncated/items/anyOf/0 "los"`
- removed `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "elevation"`
- removed `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "interference"`
- removed `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "none"`
- removed `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "rain"`
- removed `field workflow-result.schema.json/properties/profile`
- removed `field workflow-result.schema.json/properties/profile/properties/aos`
- removed `field workflow-result.schema.json/properties/profile/properties/at`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/aos`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/clear_sky_margin_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/elevation_deg`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/margin_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/modcod`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/rain_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/rate_mbps`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/sinr_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/snr_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/t`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/los`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/clear_sky_margin_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/elevation_deg`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/margin_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/modcod`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/rain_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/rate_mbps`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/sinr_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/snr_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/t`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/peak`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/clear_sky_margin_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/elevation_deg`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/margin_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/modcod`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/rain_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/rate_mbps`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/sinr_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/snr_db`
- removed `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/t`
- removed `field workflow-result.schema.json/properties/profile/properties/conditions`
- removed `field workflow-result.schema.json/properties/profile/properties/duration_s`
- removed `field workflow-result.schema.json/properties/profile/properties/limit`
- removed `field workflow-result.schema.json/properties/profile/properties/los`
- removed `field workflow-result.schema.json/properties/profile/properties/peak_at`
- removed `field workflow-result.schema.json/properties/profile/properties/points`
- removed `field workflow-result.schema.json/properties/profile/properties/points/items/properties/clear_sky_margin_db`
- removed `field workflow-result.schema.json/properties/profile/properties/points/items/properties/elevation_deg`
- removed `field workflow-result.schema.json/properties/profile/properties/points/items/properties/kind`
- removed `field workflow-result.schema.json/properties/profile/properties/points/items/properties/margin_db`
- removed `field workflow-result.schema.json/properties/profile/properties/points/items/properties/modcod`
- removed `field workflow-result.schema.json/properties/profile/properties/points/items/properties/rain_db`
- removed `field workflow-result.schema.json/properties/profile/properties/points/items/properties/rate_mbps`
- removed `field workflow-result.schema.json/properties/profile/properties/points/items/properties/sinr_db`
- removed `field workflow-result.schema.json/properties/profile/properties/points/items/properties/snr_db`
- removed `field workflow-result.schema.json/properties/profile/properties/points/items/properties/t`
- removed `field workflow-result.schema.json/properties/profile/properties/required_snr_db`
- removed `field workflow-result.schema.json/properties/profile/properties/slices`
- removed `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause`
- removed `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/from`
- removed `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/min_margin_db`
- removed `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/to`
- removed `field workflow-result.schema.json/properties/profile/properties/truncated`
- removed `field workflow-result.schema.json/properties/profile/properties/usable_s`
- removed `field workflow-result.schema.json/properties/profile/properties/worst`
- removed `field workflow-result.schema.json/properties/profile/properties/worst/properties/at`
- removed `field workflow-result.schema.json/properties/profile/properties/worst/properties/cause`
- removed `field workflow-result.schema.json/properties/profile/properties/worst/properties/margin_db`
-    "PassProfile": {
-          "$ref": "#/$defs/ProfileAt"
-      "title": "PassProfile",
-    "ProfileAt": {
-          "$ref": "#/$defs/ProfilePoint"
-          "$ref": "#/$defs/ProfilePoint",
-          "$ref": "#/$defs/ProfilePoint",
-      "title": "ProfileAt",
-      "type": "object"
-    },
-    "ProfilePoint": {
-      "title": "ProfilePoint",
-      "type": "object"
-    },
-    "Slice": {
-      "properties": {
-        "cause": {
-          "anyOf": [
-            {
-              "enum": [
-                "rain",
-                "elevation",
-                "interference",
-                "none"
-              ],
-              "type": "string"
-            },
-            {
-              "type": "string"
-            }
-          ],
-          "title": "Cause"
-        },
-        "from": {
-          "format": "date-time",
-          "title": "From",
-          "type": "string"
-        },
-        "min_margin_db": {
-          "title": "Min Margin Db",
-          "type": "number"
-        },
-        "to": {
-          "format": "date-time",
-          "title": "To",
-          "type": "string"
-        }
-      },
-      "required": [
-        "from",
-        "to",
-        "cause",
-        "min_margin_db"
-      ],
-      "title": "Slice",
-      "description": "The ledger: each node's value, unit and source behind the result, and on a pass, every entry's basis over its steps: peak (at the highest-elevation step), max, min, mean or total. The snr entry is the clear-sky SNR, as the profile's snr_db; where an SNR model priced the pass, its own value (with its weather in it) is beside it as wet_value.",
-    },
-    "profile": {
-      "$ref": "#/$defs/PassProfile",
-      "description": "A priced pass's profile: when and why it delivers, as kept points."

## 5.1.0

- added `field workflow-result.schema.json/properties/entity/properties/band`
- added `field workflow-result.schema.json/properties/entity/properties/radio_id`

## 5.0.0

- added `enum openapi.json/paths//predictions/get/parameters/17/schema "items"`
- added `enum openapi.json/paths//predictions/get/parameters/17/schema "records"`
- removed `enum openapi.json/paths//predictions/get/parameters/19/schema "items"`
- removed `enum openapi.json/paths//predictions/get/parameters/19/schema "records"`
-            "name": "link_ids",
-            "required": false,
-            "schema": {
-              "anyOf": [
-                {
-                  "items": {
-                    "type": "string"
-                  },
-                  "type": "array"
-                },
-                {
-                  "type": "null"
-                }
-              ],
-              "title": "Link Ids"
-            }
-          },
-          {
-            "description": "snr with link_ids: the forecast horizon, 1, 3 or 5 minutes; any other is 400 invalid_query_parameter. Omit to let the model choose.",
-            "in": "query",
-            "name": "horizon_minutes",
-            "required": false,
-            "schema": {
-              "anyOf": [
-                {
-                  "type": "integer"
-                },
-                {
-                  "type": "null"
-                }
-              ],
-              "description": "snr with link_ids: the forecast horizon, 1, 3 or 5 minutes; any other is 400 invalid_query_parameter. Omit to let the model choose.",
-              "title": "Horizon Minutes"
-            }
-          },
-          {
-            "in": "query",
-            "description": "All requested entities were throttled by miss-fill or per-request caps (rate_limited); retry after Retry-After seconds. Never counted as usage."
-            "description": "The durable prediction store returned an unexpected error."
-            "description": "The prediction store, serving worker, or account plan (plan_unavailable) is temporarily unavailable; retry after Retry-After seconds. Never counted as usage."

## 4.3.0

- added `endpoint GET /predictions/workflows/{slug}/limits`
-            "description": "A query parameter is invalid, or with workflow a read names from, to or at (a_read_starts_no_run, its detail saying to POST /predictions instead)."

## 4.2.0

- added `enum workflow-result.schema.json/properties/minimum/properties/status/anyOf/0 "at_risk"`
- added `enum workflow-result.schema.json/properties/minimum/properties/status/anyOf/0 "met"`
- added `enum workflow-result.schema.json/properties/minimum/properties/status/anyOf/0 "under"`
- added `field workflow-result.schema.json/properties/minimum`
- added `field workflow-result.schema.json/properties/minimum/properties/gb`
- added `field workflow-result.schema.json/properties/minimum/properties/status`
- added `field workflow-result.schema.json/properties/profile/properties/required_snr_db`
-        "description": "The actions the workflow's current run holds for approval, each pending, approved,\nrejected, expired, superseded (the action predates gain_gb, so its gain is gross; it cannot\nbe approved), or unavailable with an unavailable_reason (offer_unavailable: it books a slot on a ground\nnetwork link since deleted; no_feed_output: the run published to no mission control\nconnection, so an approval would reach no one). A run holds an action when a policy step in approve mode follows the\nstep that suggested it. Only the newest run that delivered is listed, never a test run. A\ndecision belongs to the action, not the run: when the next run suggests the same action on\nthe same pass, it is listed as it was decided.",
-            "description": "The action was decided already (action_decided; approving an approved action again is not an error), its deadline has passed (action_expired), a newer run or a newer version of the workflow answers it now (action_stale), the run was cancelled (run_cancelled), the run published to no mission control connection (no_feed_output), the action books a slot on a ground network link since deleted (offer_unavailable), or it predates gain_gb, so its gain is gross (action_superseded); both can still be rejected."
-            "description": "The action was decided already (action_decided; approving an approved action again is not an error), its deadline has passed (action_expired), a newer run or a newer version of the workflow answers it now (action_stale), the run was cancelled (run_cancelled), the run published to no mission control connection (no_feed_output), the action books a slot on a ground network link since deleted (offer_unavailable), or it predates gain_gb, so its gain is gross (action_superseded); both can still be rejected."
-        "description": "The workspace's contract minimums, each with os's suggested target for its scope, its open\nand next periods as the newest delivered run forecast them, and its closed periods as the pass\nlogs say. The ETag is the set's version, which a write names in If-Match.",
-          "description": "What caps the pass's GB most: equipment when every step is at the radio's best MODCOD.",
-          "description": "The highest-elevation priced step.",
-          "description": "The run window cuts the pass at these ends: its aos or los is the window's edge, not the satellite's rise or set.",
-          "$ref": "#/$defs/ProfilePoint"
-          "$ref": "#/$defs/ProfilePoint"
-      "description": "The ledger: each node's value, unit and source behind the result, and its basis over a pass's steps where it has one: peak (at the highest-elevation step), max, min, mean or total.",

## 4.1.0

- added `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "clear_sky"`
- added `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "no_link"`
- added `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "outage"`
- added `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "rain"`
- added `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "equipment"`
- added `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "geometry"`
- added `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "interference"`
- added `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "none"`
- added `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "weather"`
- added `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "aos"`
- added `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "los"`
- added `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "modcod_change"`
- added `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "outage_end"`
- added `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "outage_start"`
- added `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "peak"`
- added `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "rain_end"`
- added `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "rain_start"`
- added `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "step"`
- added `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "elevation"`
- added `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "interference"`
- added `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "none"`
- added `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "rain"`
- added `enum workflow-result.schema.json/properties/profile/properties/truncated/items/anyOf/0 "aos"`
- added `enum workflow-result.schema.json/properties/profile/properties/truncated/items/anyOf/0 "los"`
- added `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "elevation"`
- added `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "interference"`
- added `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "none"`
- added `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "rain"`
- added `field workflow-result.schema.json/properties/profile`
- added `field workflow-result.schema.json/properties/profile/properties/aos`
- added `field workflow-result.schema.json/properties/profile/properties/at`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/aos`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/clear_sky_margin_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/elevation_deg`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/margin_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/modcod`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/rain_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/rate_mbps`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/sinr_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/snr_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/t`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/los`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/clear_sky_margin_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/elevation_deg`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/margin_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/modcod`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/rain_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/rate_mbps`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/sinr_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/snr_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/t`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/peak`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/clear_sky_margin_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/elevation_deg`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/margin_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/modcod`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/rain_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/rate_mbps`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/sinr_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/snr_db`
- added `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/t`
- added `field workflow-result.schema.json/properties/profile/properties/conditions`
- added `field workflow-result.schema.json/properties/profile/properties/duration_s`
- added `field workflow-result.schema.json/properties/profile/properties/limit`
- added `field workflow-result.schema.json/properties/profile/properties/los`
- added `field workflow-result.schema.json/properties/profile/properties/peak_at`
- added `field workflow-result.schema.json/properties/profile/properties/points`
- added `field workflow-result.schema.json/properties/profile/properties/points/items/properties/clear_sky_margin_db`
- added `field workflow-result.schema.json/properties/profile/properties/points/items/properties/elevation_deg`
- added `field workflow-result.schema.json/properties/profile/properties/points/items/properties/kind`
- added `field workflow-result.schema.json/properties/profile/properties/points/items/properties/margin_db`
- added `field workflow-result.schema.json/properties/profile/properties/points/items/properties/modcod`
- added `field workflow-result.schema.json/properties/profile/properties/points/items/properties/rain_db`
- added `field workflow-result.schema.json/properties/profile/properties/points/items/properties/rate_mbps`
- added `field workflow-result.schema.json/properties/profile/properties/points/items/properties/sinr_db`
- added `field workflow-result.schema.json/properties/profile/properties/points/items/properties/snr_db`
- added `field workflow-result.schema.json/properties/profile/properties/points/items/properties/t`
- added `field workflow-result.schema.json/properties/profile/properties/slices`
- added `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause`
- added `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/from`
- added `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/min_margin_db`
- added `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/to`
- added `field workflow-result.schema.json/properties/profile/properties/truncated`
- added `field workflow-result.schema.json/properties/profile/properties/usable_s`
- added `field workflow-result.schema.json/properties/profile/properties/worst`
- added `field workflow-result.schema.json/properties/profile/properties/worst/properties/at`
- added `field workflow-result.schema.json/properties/profile/properties/worst/properties/cause`
- added `field workflow-result.schema.json/properties/profile/properties/worst/properties/margin_db`

## 4.0.0

- added `field mcp-tools.json/get_predictions/inputSchema/properties/altitude_m`
- added `field mcp-tools.json/get_predictions/inputSchema/properties/latitude_deg`
- added `field mcp-tools.json/get_predictions/inputSchema/properties/longitude_deg`
- removed `enum mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes 1`
- removed `enum mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes 3`
- removed `enum mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes 5`
- removed `field mcp-tools.json/get_predictions/inputSchema/properties/as_of_utc`
- removed `field mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes`
- removed `field mcp-tools.json/get_predictions/inputSchema/properties/link_ids`
-    "description": "Forecasts from Constellation's models. For snr (the default family), ask by instant: pass at (a future UTC instant) with a satellite_id, a ground_station_id or ground_antenna_id, or both sides. Each link up then comes back with snr_db_p50 in dB (optical links, 3000 GHz or more: rx_power_dbm_p50 in dBm, clear sky); a link not up is listed in entity_errors (no_visible_pass), so pick a time in a pass. link_ids is the other snr form, for links sending telemetry now: ground antenna ids (see get_topology), forecast a few minutes past their latest telemetry; one with no telemetry in the last minute answers no_telemetry. Up to 100 ids per call, at most 25 without a stored forecast computed in one call. Ids not answered are in entity_errors with a code and a message saying what to do: rate_limited (held by a cooldown or a cap), timeout (the model did not answer in time) or prediction_unavailable (a serving failure). When none succeed for those reasons the call answers HTTP 429, 504 or 503 with Retry-After. Retry only the failed ids, after a short pause, not in a loop. weather-attenuation takes at and a ground_station_id, a satellite_id or both: the slant-path attenuation in dB of each link in view on a common band. rfi takes at, a ground_station_id, one ground_antenna_id and a satellite_id: rfi_penalty_db and p_interference. ssa takes at (within 7 days of now) and a satellite_id, optionally a ground_station_id: its contacts in progress, with p_track, the chance the antenna holds it through the pass. demand takes target_at, a satellite_id and optionally a ground_station_id: p_free, the share of the pass's antenna time it can expect under contention. Only snr takes link_ids. Requires the predictions:read scope.",
-            "link_ids"
-          ]
-        },
-        {
-          "required": [
-        "as_of_utc": {
-          "description": "Return the prediction that existed at this past instant.",
-        "at": {
-          "description": "The UTC instant to forecast at: required for weather-attenuation, rfi and snr by instant, which need it later than now, and for ssa, which takes it within 7 days of now, past or future. Not taken by demand, which takes target_at.",
-          "format": "date-time",
-          "type": "string"
-        },
-          "description": "Ground antenna ids from the network config: for snr with at (not with ground_station_id), and exactly one for rfi.",
-          "description": "A ground station id from the network config: required for rfi, optional for weather-attenuation, ssa, demand and snr with at.",
-          "type": "string"
-        },
-        "horizon_minutes": {
-          "description": "snr with link_ids: the forecast horizon, 1, 3 or 5 minutes. Omit to let the model choose.",
-          "enum": [
-            1,
-            3,
-            5
-          ],
-          "type": "integer"
-        },
-        "link_ids": {
-          "description": "snr from live telemetry: ground antenna ids sending telemetry now. Not taken by the other families.",
-          "items": {
-            "type": "string"
-          },
-          "maxItems": 100,
-          "minItems": 1,
-          "type": "array"
-          "description": "snr (default) for link SNR, weather-attenuation for a link's attenuation at one instant, rfi for a link's interference at one instant, ssa for a satellite's contacts in progress at one instant, or demand for a satellite's pass and its share of antenna time.",
-          "description": "A satellite id from the network config: required for rfi, ssa and demand, optional for weather-attenuation and snr with at.",

## 3.4.0

- added `enum sla-alert.schema.json/properties/kind/anyOf/0 "minimum_at_risk"`
- added `enum sla-alert.schema.json/properties/kind/anyOf/0 "minimum_missed"`
- added `enum sla-alert.schema.json/properties/measure/anyOf/0 "contacts"`
- added `enum sla-alert.schema.json/properties/measure/anyOf/0 "gb_delivered"`
- added `enum sla-alert.schema.json/properties/measure/anyOf/0 "minutes"`
- added `enum sla-alert.schema.json/properties/period/properties/kind "day"`
- added `enum sla-alert.schema.json/properties/period/properties/kind "month"`
- added `enum sla-alert.schema.json/properties/period/properties/kind "week"`
- added `enum sla-alert.schema.json/properties/scope/properties/band/anyOf/0 "Ka"`
- added `enum sla-alert.schema.json/properties/scope/properties/band/anyOf/0 "S"`
- added `enum sla-alert.schema.json/properties/scope/properties/band/anyOf/0 "X"`
- added `enum sla-alert.schema.json/properties/severity/anyOf/0 "critical"`
- added `enum sla-alert.schema.json/properties/severity/anyOf/0 "info"`
- added `enum sla-alert.schema.json/properties/severity/anyOf/0 "warning"`
- added `field sla-alert.schema.json/properties/cleared`
- added `field sla-alert.schema.json/properties/complete`
- added `field sla-alert.schema.json/properties/coverage`
- added `field sla-alert.schema.json/properties/deadline`
- added `field sla-alert.schema.json/properties/delivered`
- added `field sla-alert.schema.json/properties/evidence_pass_ids`
- added `field sla-alert.schema.json/properties/forecast`
- added `field sla-alert.schema.json/properties/key`
- added `field sla-alert.schema.json/properties/kind`
- added `field sla-alert.schema.json/properties/measure`
- added `field sla-alert.schema.json/properties/minimum_id`
- added `field sla-alert.schema.json/properties/period`
- added `field sla-alert.schema.json/properties/period/properties/end`
- added `field sla-alert.schema.json/properties/period/properties/kind`
- added `field sla-alert.schema.json/properties/period/properties/start`
- added `field sla-alert.schema.json/properties/raised_at`
- added `field sla-alert.schema.json/properties/run_id`
- added `field sla-alert.schema.json/properties/schema`
- added `field sla-alert.schema.json/properties/scope`
- added `field sla-alert.schema.json/properties/scope/properties/band`
- added `field sla-alert.schema.json/properties/scope/properties/satellite_id`
- added `field sla-alert.schema.json/properties/scope/properties/satellite_name`
- added `field sla-alert.schema.json/properties/severity`
- added `field sla-alert.schema.json/properties/shortfall`
- added `field sla-alert.schema.json/properties/subject`
- added `field sla-alert.schema.json/properties/target`
- added `field sla-alert.schema.json/properties/text`
- added `field sla-alert.schema.json/properties/title`
- added `field sla-alert.schema.json/properties/unit`
- added `file sla-alert.schema.json`

## 3.3.0

- added `endpoint DELETE /predictions/contract-minimums/{minimum_id}`
- added `endpoint GET /predictions/contract-minimums`
- added `endpoint POST /predictions/contract-minimums`
- added `endpoint PUT /predictions/contract-minimums/{minimum_id}`
- added `enum openapi.json/components/schemas/MinimumBody/properties/band/anyOf/0 "Ka"`
- added `enum openapi.json/components/schemas/MinimumBody/properties/band/anyOf/0 "S"`
- added `enum openapi.json/components/schemas/MinimumBody/properties/band/anyOf/0 "X"`
- added `enum openapi.json/components/schemas/MinimumBody/properties/measure "contacts"`
- added `enum openapi.json/components/schemas/MinimumBody/properties/measure "gb_delivered"`
- added `enum openapi.json/components/schemas/MinimumBody/properties/measure "minutes"`
- added `enum openapi.json/components/schemas/MinimumBody/properties/period "day"`
- added `enum openapi.json/components/schemas/MinimumBody/properties/period "month"`
- added `enum openapi.json/components/schemas/MinimumBody/properties/period "week"`
- added `field openapi.json/components/schemas/MinimumBody/properties/band`
- added `field openapi.json/components/schemas/MinimumBody/properties/measure`
- added `field openapi.json/components/schemas/MinimumBody/properties/period`
- added `field openapi.json/components/schemas/MinimumBody/properties/satellite_id`
- added `field openapi.json/components/schemas/MinimumBody/properties/target`

## 3.2.0

- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/mount_type "phased_array"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/tracking_mode "autotrack"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/tracking_mode "electronic_track"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/tracking_mode "program_track"`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/boresight_elevation_deg`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/keyhole_elevation_deg`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/tracking_mode`
-                                "description": "The antenna's axes: az_el, x_y, or az_el_xel for azimuth, elevation and cross-elevation.",
-                                  "az_el_xel"

## 3.1.0

- added `enum mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes 1`
- added `enum mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes 3`
- added `enum mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes 5`
- added `enum workflow-result.schema.json/properties/action/properties/counted_reason/anyOf/0 "approved"`
- added `enum workflow-result.schema.json/properties/action/properties/counted_reason/anyOf/0 "no_plan_on_file"`
- added `field workflow-result.schema.json/properties/action/properties/counted`
- added `field workflow-result.schema.json/properties/action/properties/counted_reason`
- added `field workflow-result.schema.json/properties/action/properties/recovered_gb`
-        "description": "Catalog ground stations, one per id with their receive bands, by id; with near, those\nwith coordinates within within_km, nearest first.",
-            "description": "Missing, invalid, or retired query parameter."
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-        "description": "The actions the workflow's current run holds for approval, each pending, approved,\nrejected, expired, superseded (the action predates gain_gb, so its gain is gross; it cannot\nbe approved), or unavailable (it books a slot on a ground network link since deleted, so it\ncannot be approved). A run holds an action when a policy step in approve mode follows the\nstep that suggested it. Only the newest run that delivered is listed, never a test run. A\ndecision belongs to the action, not the run: when the next run suggests the same action on\nthe same pass, it is listed as it was decided.",
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-            "description": "The key lacks the scope, is a test key (live_key_required), or the plan does not include the feature (plan_required names the plan that does)."
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          },
-          "400": {
-            "description": "The body is not UTF-8 text."
-          "400": {
-            "description": "The body is not UTF-8 text."
-          },
-          "description": "Forecast horizon. Omit to let the model choose.",
-          "minimum": 1,

## 3.0.0

- added `field mcp-tools.json/create_scenario/inputSchema/properties/fades/additionalProperties/items/properties/rain_mm_h`
- added `field mcp-tools.json/create_scenario/inputSchema/properties/outages`
- added `field mcp-tools.json/create_scenario/inputSchema/properties/outages/additionalProperties/items/properties/from_utc`
- added `field mcp-tools.json/create_scenario/inputSchema/properties/outages/additionalProperties/items/properties/to_utc`
- added `field openapi.json/components/schemas/Scenario/properties/outages`
- added `field openapi.json/components/schemas/Span/properties/from_utc`
- added `field openapi.json/components/schemas/Span/properties/to_utc`
- added `field openapi.json/components/schemas/TimedFade/properties/rain_mm_h`
- removed `endpoint DELETE /topology/demo-fleet`
- removed `endpoint GET /telemetry/pass-logs/demo-sample`
- removed `endpoint POST /topology/demo-fleet`
- removed `field mcp-tools.json/create_scenario/inputSchema/properties/demo`
- removed `field mcp-tools.json/put_workflow/inputSchema/properties/demo`
- removed `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/demo`
- removed `field openapi.json/components/schemas/Scenario/properties/demo`
- removed `field openapi.json/components/schemas/WorkflowDefinition/properties/demo`
- removed `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/demo`
- removed `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/demo`
- removed `tool load_demo_fleet`
-          "demo": {
-            "default": false,
-            "title": "Demo",
-            "type": "boolean"
-          },
-        "description": "Rain over one antenna from from_utc to to_utc, as lanes.Fade prices it.",
-            "minimum": 0.0,
-            "title": "Zenith Db 12Ghz",
-            "type": "number"
-          "to_utc",
-          "zenith_db_12ghz"
-          "demo": {
-            "default": false,
-            "title": "Demo",
-            "type": "boolean"
-          },
-        "description": "Approve an action a run holds: it is published to the workflow's feed outputs as\napproved advice for the connected mission control, and it cannot be rejected afterwards. A\nswap advises adding a backup pass or moving to it; Constellation books and cancels nothing.\nAn action on the demo fleet is recorded but never sent: feed_cursor is null and\nheld_as_demo true. The approval stands for the same action on the workflow's later runs.\nAsking again is safe: it answers the same feed cursor, or publishes if the first try did\nnot. Refused on a plan without Act, even for an action held while the account had it.",
-        "description": "Reject an action a run holds: the run's feed outputs are published again with it\nrejected (feed_cursor), so a bridge shows it rejected at once; its action is never sent. It\ncannot be decided again, and the workflow's later runs hold the same action back as\nrejected. An action on the demo fleet, or of a run with no feed output, publishes nothing.",
-            "description": "An action's decision_id is not the decision that stands on it (unknown_decision), the action was never sent (action_not_sent: the decision is a rejection or a demo approval), or the cursor is not a feed entry of the run (unknown_cursor): nothing of the report is stored."
-    "/telemetry/pass-logs/demo-sample": {
-      "get": {
-        "description": "A pass log of the past week for SAMPLE_SATELLITES, one row inside each pass an\naudit-ledger run of that week finds (the same sightings, on a run's step), as sample_passes\ntells it. Only for an account whose network config holds those satellites as the demo's\n(demo_network.demo_entities).",
-        "operationId": "demo_sample_pass_log_telemetry_pass_logs_demo_sample_get",
-        "responses": {
-          "200": {
-            "content": {
-              "application/json": {
-                "schema": {}
-              },
-              "text/csv": {}
-            },
-            "description": "A pass log for the past week."
-          },
-          "404": {
-            "description": "Workflows are off here, or the tenant has no network config."
-          },
-          "409": {
-            "description": "The network config does not hold the demo fleet (not_demo_fleet)."
-          }
-        },
-        "summary": "Demo Sample Pass Log"
-      }
-    },
-            "description": "The body is not a valid network config document, or the document a PUT or PATCH would store has no ground_stations and no satellites (empty_document)."
-                              },
-                              "demo": {
-                                "description": "Set by the API: true on a satellite or antenna the demo fleet put here (POST /topology/demo-fleet), however edited since while it keeps its id; false on one of yours under a demo id. A demo one never counts toward the plan's satellites or the bill. A value sent here is replaced.",
-                                "type": "boolean"
-                        "demo": {
-                          "description": "Set by the API: true on a satellite or antenna the demo fleet put here (POST /topology/demo-fleet), however edited since while it keeps its id; false on one of yours under a demo id. A demo one never counts toward the plan's satellites or the bill. A value sent here is replaced.",
-                          "type": "boolean"
-                        },
-          "description": "The whole network config document. A document with no ground_stations and no satellites is refused (empty_document); the demo is removed with DELETE /topology/demo-fleet.",
-            "description": "The body is not a valid network config document, or the document a PUT or PATCH would store has no ground_stations and no satellites (empty_document)."
-      }
-    },
-    "/topology/demo-fleet": {
-      "delete": {
-        "description": "Take the demo fleet out of the caller's account: every satellite and antenna its network\nconfig holds as the demo's (demo_network.demo_entities), and a station once all its antennas\ngo, in one merge patch written as PATCH /topology/config writes one, so it is a new version\nlike any write, and the only write that may leave the fleet empty; then the workflows the demo load saved that are still the demo's (their queued and\nrunning runs cancelled and their decisions forgotten, as deleting one does), and its storm. The\naccount's own stations, antennas, satellites, workflows and scenarios stay. Safe to repeat.",
-        "operationId": "remove_demo_fleet_topology_demo_fleet_delete",
-        "responses": {
-          "204": {
-            "description": "The demo is out of the network config, or there was none. The demo telemetry already written stays in the telemetry store, which deletes nothing; no link of the config names it any more."
-          },
-          "403": {
-            "description": "The key lacks config:write."
-          }
-        },
-        "summary": "Remove Demo Fleet"
-      },
-      "post": {
-        "description": "Load the demo fleet into the caller's account: demo_network_config.json (5 ground\nstations, 7 antennas, 5 sun-synchronous Earth observation satellites and 1 geostationary\none, real mission names\nwith simulated telemetry) as its network config, then the telemetry of its passes in the\nlast two hours, then the demo workflows with a run of each. Safe to repeat: a config that\nholds the demo keeps the account's edits, the telemetry is rewritten to end now, a workflow\nalready saved under a demo slug is left as it is, and a demo workflow whose newest run ends\nwithin DEMO_RUN_FRESH_HOURS gets a new one.",
-        "operationId": "load_demo_fleet_topology_demo_fleet_post",
-        "parameters": [
-          {
-            "description": "Put today's demo definition back over every demo satellite and station the account edited, and start a fresh run of each demo workflow. The account's own assets and workflows stay.",
-            "in": "query",
-            "name": "reset",
-            "required": false,
-            "schema": {
-              "default": false,
-              "description": "Put today's demo definition back over every demo satellite and station the account edited, and start a fresh run of each demo workflow. The account's own assets and workflows stay.",
-              "title": "Reset",
-              "type": "boolean"
-            }
-          }
-        ],
-        "responses": {
-          "200": {
-            "content": {
-              "application/json": {
-                "schema": {}
-              }
-            },
-            "description": "The demo network config is in place. `network_config` says whether it was merged now or already held; `telemetry` counts the records posted, or is the refusal of POST /telemetry (its status and body: 403 insufficient_scope for a key without telemetry:write, 429 or 503 while telemetry cannot be written); `workflows` says, per demo workflow, whether it was saved now and how its first run's start was answered."
-          },
-          "403": {
-            "description": "The key lacks config:write."
-          },
-          "409": {
-            "description": "The account's network config uses a demo station, antenna or satellite id for an entity of its own, or flies a demo satellite's NORAD id on a satellite of its own (demo_ids_taken; `ids` names them, `message` says what to change). Nothing is written."
-          },
-          "422": {
-            "content": {
-              "application/json": {
-                "schema": {
-                  "$ref": "#/components/schemas/HTTPValidationError"
-                }
-              }
-            },
-            "description": "Validation Error"
-          }
-        },
-        "summary": "Load Demo Fleet"
-    "description": "Approve an action a run holds (run_id and item_id from list_actions): it is published to the workflow's mission control connections as approved advice, and cannot be rejected afterwards. A swap advises adding a backup pass or moving to it (action add or move); Constellation books and cancels nothing, the operator's systems decide what to do with it. An action on the demo fleet is recorded but sent nowhere: feed_cursor is null and held_as_demo true. The approval stands for the same action on the workflow's later runs. Needs the Operator + Act plan (403 plan_required below it), the act:approve scope and a live key.",
-        "TimedFade": {
-          "additionalProperties": false,
-          "description": "Rain over one antenna from from_utc to to_utc, as lanes.Fade prices it.",
-              "minimum": 0,
-              "title": "Zenith Db 12Ghz",
-              "type": "number"
-            "to_utc",
-            "zenith_db_12ghz"
-        "demo": {
-          "default": false,
-          "title": "Demo",
-          "type": "boolean"
-        },
-    "description": "Every pass of the network config's satellites over its antennas between from and to, from the live orbit catalog and each antenna's elevation mask, sampled every step_s seconds. Each pass carries the pass_id a run's item for it carries. satellite_id and antenna_id narrow it. Below the Operator plan it covers at most 2 satellites of the caller's own; the demo fleet's are free. Every time carries a UTC offset. Requires the topology:read scope.",
-    "description": "The actions a workflow's current run holds for approval (swap advice), each pending, approved, rejected, expired or unavailable (its offer's ground network link was deleted), with the deadline to decide by, its action_id and, once decided, its decision_id. An action on the demo fleet is held_as_demo: recorded, never sent. Once bridges report on the decision, outcomes lists each connection's outcome (acted or refused, with reason), and outcome says refused if any refused. A run holds an action when its workflow has a policy step in approve mode. Requires the predictions:read scope and a live key.",
-      "type": "object"
-    }
-  },
-  "load_demo_fleet": {
-    "description": "Load the demo fleet into the caller's account: 5 ground stations with 7 antennas and 6 satellites (5 sun-synchronous Earth observation satellites on X and Ka band and GOES 19 on L band; ids norad-<NORAD id>), marked demo so they never count toward the plan, and two hours of simulated link telemetry ending now. It also saves the demo workflows pass-yield and rain-fade-swap and the scenario \"Storm over Singapore tonight\" (scn_demo-storm-singapore). Safe to repeat: it adds only what is missing and rewrites the same points. A config that uses a demo id for its own entity, or a demo satellite's NORAD id, is refused (409 demo_ids_taken, with the ids and a message). The low-orbit links are up only during passes: ask get_predictions with at, at a time in a pass get_passes lists. Mission names are real; the telemetry is simulated. Needs config:write and telemetry:write; without telemetry:write the rest is written and the call says the telemetry was refused.",
-    "inputSchema": {
-      "additionalProperties": false,
-      "properties": {},
-        "demo": {
-          "default": false,
-          "title": "Demo",
-          "type": "boolean"
-        },
-            "demo": {
-              "default": false,
-              "title": "Demo",
-              "type": "boolean"
-            },

## 2.10.4

-            "description": "weather-attenuation only: the point's altitude, -500 to 10000 m; 0 when absent.",
-              "description": "weather-attenuation only: the point's altitude, -500 to 10000 m; 0 when absent.",

## 2.10.3

-                  "$ref": "#/components/schemas/HTTPValidationError"
-                }
-              }
-            },
-            "description": "Validation Error"
-        "description": "The actions the workflow's current run holds for approval, each pending, approved,\nrejected, expired, or unavailable (it books a slot on a ground network link since deleted,\nso it cannot be approved). A run holds an action when a policy step in approve mode follows the\nstep that suggested it. Only the newest run that delivered is listed, never a test run. A\ndecision belongs to the action, not the run: when the next run suggests the same action on\nthe same pass, it is listed as it was decided.",
-            "description": "The action was decided already (action_decided; approving an approved action again is not an error), its deadline has passed (action_expired), a newer run or a newer version of the workflow answers it now (action_stale), the run was cancelled (run_cancelled), the run published to no mission control connection (no_feed_output), or the action books a slot on a ground network link since deleted (offer_unavailable; it can still be rejected)."
-            "description": "The action was decided already (action_decided; approving an approved action again is not an error), its deadline has passed (action_expired), a newer run or a newer version of the workflow answers it now (action_stale), the run was cancelled (run_cancelled), the run published to no mission control connection (no_feed_output), or the action books a slot on a ground network link since deleted (offer_unavailable; it can still be rejected)."
-            "description": "A concurrent write took the version number twice."
-            "description": "A concurrent write took the version number twice."
-            "description": "The account's network config uses a demo station, antenna or satellite id for an entity of its own (demo_ids_taken; `ids` names them). Nothing is written."
-        "description": "Each satellite of the caller's latest network config with the element set a run would\npropagate now, as an OMM record: the satellite's own TLE (source \"config\"), else the orbit\ncatalog's set for its NORAD id (source \"catalog\"). A satellite a run would decline has a null\nomm and the run's code: norad_not_in_catalog, or orbit_propagation_failed for a catalog set\nfurther than the age limit from now. as_of is the catalog snapshot read, null when none was:\na catalog file, no snapshot, or every satellite carries its own TLE.",
-    "description": "Load the demo fleet into the caller's account: 5 ground stations with 7 antennas and 6 satellites (5 sun-synchronous Earth observation satellites on X and Ka band and GOES 19 on L band; ids norad-<NORAD id>), marked demo so they never count toward the plan, and two hours of simulated link telemetry ending now. It also saves the demo workflows pass-yield and rain-fade-swap and the scenario \"Storm over Singapore tonight\" (scn_demo-storm-singapore). Safe to repeat: it adds only what is missing and rewrites the same points. A config that uses a demo id for its own entity is refused (409 demo_ids_taken). The low-orbit links are up only during passes: ask get_predictions with at, at a time in a pass get_passes lists. Mission names are real; the telemetry is simulated. Needs config:write and telemetry:write; without telemetry:write the rest is written and the call says the telemetry was refused.",

## 2.10.2

-        "description": "What a plugin wrote into mission control for one of the tenant's runs, and what mission\ncontrol did with each approved action it delivered: acted or refused, with why. The latest\noutcome of a decision stands, and the actions lists read it back.",
-            "description": "An action's decision_id is not the decision that stands on it (unknown_decision), or the action was never sent (action_not_sent: the decision is a rejection or a demo approval): nothing of the report is stored."
-        "description": "Save a workflow's name and graph as the slug's next version. A graph the validator finds\nissues with is refused whole, with every issue. A slug never used before needs no create; a\nworkflow created under a deleted slug starts with none of the deleted one's runs or\ndecisions, and its version numbers carry on from the deleted one's.",
-            "description": "A bad body, or a weather_quantile other than p50 while the weather model has no spread (weather_quantile_unavailable)."
-    "description": "Forecasts from Constellation's models. For snr (the default family), ask by instant: pass at (a future UTC instant) with a satellite_id, a ground_station_id or ground_antenna_id, or both sides, and no link_ids. Each link up at that instant comes back with its snr_db_p50 in dB, named by ground_station_id, ground_antenna_id and satellite_id; optical links (3000 GHz or more) return rx_power_dbm_p50, received power in dBm under clear sky. A link that is not up at that instant is listed in entity_errors (no_visible_pass), so pick a time in a pass. link_ids is the other snr form, for links sending telemetry now: ground antenna ids from the caller's network config (see get_topology), forecast a few minutes past their latest telemetry. A link without telemetry from the last minute answers no_telemetry, so use at for a link that is not in a pass right now. Up to 100 ids per call, of which at most 25 without a stored forecast are computed in one call. Entities that cannot be answered are listed in entity_errors with a code: no_telemetry or insufficient_telemetry means the input telemetry is missing or stale, rate_limited means the id was held by cooldown or concurrency/per-call caps, timeout means the worker did not answer in time, and prediction_unavailable means a downstream serving failure. When zero items succeed because of rate limits, timeouts, or serving outages, the endpoint returns HTTP 429, 504, or 503 with Retry-After. Retry only the failed ids, after a short pause, not in a loop. weather-attenuation takes no link_ids: it prices the slant-path attenuation in dB of the links of the caller's network config at one future instant, at, for a ground_station_id, a satellite_id or both. With both, every antenna at the station is priced against the satellite; with one, only the links in view and on a common band. Each item names its ground_station_id, ground_antenna_id and satellite_id. rfi takes no link_ids: one link's interference at one instant, at, named by its ground_station_id, one ground_antenna_id and its satellite_id; its value carries rfi_penalty_db, the loss in dB, and p_interference. ssa takes no link_ids: the contacts of one satellite_id in progress at at (within 7 days of now), at one ground_station_id or, without one, at every station; each value carries the pass start and end, peak elevation, the orbit's age and error, and p_track, the probability the antenna holds the satellite through the pass. demand takes target_at in place of at, with one satellite_id and optionally one ground_station_id, and nothing else: the satellite's pass at target_at over each station on its band; its value carries p_free, the share of the pass's antenna time the satellite can expect under contention, and the competing links in view. Requires the predictions:read scope.",
-    "description": "A run by run_id, or a workflow's newest finished run by its slug (workflow; 409 no_finished_run until one finishes). Answers the run's status (queued, running, done, failed or cancelled) and, when done, its items: each names its entity (type pass, link or antenna, with its ids) and target_at, with value p10/p50/p90 and the explain ledger naming each lane's value and source. A held action on an item carries its action_status. A run can hold thousands of items, so read them in pages: page_records items from page (next_page while more are left), and narrow with satellite_id, antenna_id, station_id or pass_id. Not counted as a prediction. Requires the predictions:read scope and a live key.",
-    "description": "The caller's account: plan and this month's usage per unit (predictions, chat turns, telemetry points) and when the month resets. Usage is counted, never capped.",
-    "description": "The actions a workflow's current run holds for approval (swap advice, a reroute), each pending, approved, rejected, expired or unavailable (its offer's ground network link was deleted), with the deadline to decide by, its action_id and, once decided, its decision_id; once a bridge reports on the decision, delivered_at, outcome (acted or refused), outcome_at and reason. A run holds an action when its workflow has a policy step in approve mode. Requires the predictions:read scope and a live key.",
-    "description": "The caller's saved workflows (the Platform's Automations tab), the latest version of each, as a name and a node graph. With templates true, the read-only templates instead (pass-yield, antenna-capacity, modcod-plan, rain-fade-swap, audit-ledger, and rfi-watch, marked available false where no rfi model is served), and lanes: each lane with whether a run prices it here and, where not, why; copy a template by saving its graph with put_workflow under your own slug. Requires the config:read, config:write or workflows:write scope and a live key.",
-    "description": "Load a ready-made demo fleet into the caller's account, so the other tools have data: 5 ground stations with 7 antennas, 5 sun-synchronous Earth observation satellites on X and Ka band and 1 geostationary one (GOES 19) on L band (ids norad-<NORAD id>) in the network config, and the simulated link telemetry of every pass in the last two hours at a 5 second cadence (es_n0_db, elevation_deg, range_m, frequency_ghz and the rfi noise channel: system_noise_temp_k, noise_diode_on and a contact_id per pass), from the live orbit catalog. The call merges the demo stations, antennas and satellites, with their RF terms, into the caller's network config with PATCH /topology/config, or only the ones it lacks when it already holds the demo (as on a reload), so no tenant entity is overwritten. A network config of the caller's own takes the demo beside it, marked demo: it never counts toward the plan, and a demo antenna never pairs with a satellite of the caller's own or the other way round. One that uses a demo id for an entity of its own is refused (status 409, demo_ids_taken, with the ids) and nothing is written. Only the demo's own links get telemetry. A key without config:write fails the call, and the error says so. Mission names are real; the telemetry is simulated and implies no access to those missions. The SNR is synthetic: a planted offset per link (a known answer for calibration, not a measured loss), plus a slow wander and noise. It has gaps a real feed has: none before a pass's modem locks, none while Troll is in its daily 06:00 to 09:00 UTC maintenance, and a modem dropout on about one pass in five. Each link's es_n0_db also drops by the rain attenuation its ground station stored for the last 30 minutes, scaled to the link's elevation. Older records are not faded, nor is a link with no stored terms; rain_note counts those links, or says the stored terms could not be read. The data ends at the present and does not advance; calling again rewrites the same points, so it is safe to repeat. The low-orbit demo satellites' links are up only during their passes: ask snr with get_predictions and at, at a time in a pass (get_passes lists them). link_ids answers only while a pass is under way, right after this call. The call also saves the demo workflows pass-yield and rain-fade-swap, marked demo, under any of those slugs the account has not used, and starts a run of each over the next 48 hours, as it does again on a later call once the newest run ends within 24 hours. It saves the scenario \"Storm over Singapore tonight\" (scenario_id scn_demo-storm-singapore, demo: true) again on every call: a rain cell over the Singapore Ka antenna for the next 17:00 to 20:00 UTC window. The demo's forecasts carry real weather only; run a workflow with that scenario_id to see the storm. POST /topology/demo-fleet does exactly the same. The telemetry needs the telemetry:write scope: without it the network config, the workflows and the scenario are still written and the call is an error that says the telemetry was refused.",
-    "description": "Save a workflow under a slug as a new version: a name and a graph of nodes ({id, kind, ref, params, position}) and edges ({id, from: {node, port}, to: {node, port}}). Kinds: input (passes or links: step_s, satellite_ids, antenna_ids), lane (snr, weather; demand, rfi and ssa run only once a model serves them), transform (sinr, capacity, success, expected_gb, sum_by, modcod_schedule, swap, ledger, lock_loss), condition (threshold: column, quantile, op, value; ports true and false), output (predictions, exactly one; feed; destination). Start from a template's graph (list_workflows with templates true). A graph with issues is refused with each one. A slug whose workflow was deleted is refused (404 unknown_workflow) unless create is true, which starts a new workflow under it with none of the deleted one's runs or decisions. Requires the workflows:write or config:write scope and a live key.",
-    "description": "Reject an action a run holds (run_id and item_id from list_actions): nothing is published, it cannot be decided again, and later runs hold the same action back as rejected. Requires the act:approve scope and a live key.",
-    "description": "Start a run of a saved workflow over a UTC window (from and to) or at one time (at), optionally against a scenario_id. Returns a run_id for get_run; the run queues and runs in the background. Every time carries a UTC offset. deliver false is a test run: it prices and stores its items and sends nothing, and a run against a scenario is always one. A run that delivers needs the Operator plan or above; a plan without it is refused with 403 plan_required. A run computes at most 4,000,000 link steps (links times steps): more is refused with 422 too_many_link_steps and a suggested_step_s that fits. Requires the workflows:write scope and a live key.",

## 2.10.1

-            "description": "The prediction store or the account's plan (plan_unavailable) is temporarily unreadable; retry later. A 503 is never counted as usage."
-    "description": "Forecasts from Constellation's models. For snr (the default family), ask by instant: pass at (a future UTC instant) with a satellite_id, a ground_station_id or ground_antenna_id, or both sides, and no link_ids. Each link up at that instant comes back with its snr_db_p50 in dB, named by ground_station_id, ground_antenna_id and satellite_id; optical links (3000 GHz or more) return rx_power_dbm_p50, received power in dBm under clear sky. A link that is not up at that instant is listed in entity_errors (below_min_elevation), so pick a time in a pass. link_ids is the other snr form, for links sending telemetry now: ground antenna ids from the caller's network config (see get_topology), forecast a few minutes past their latest telemetry. A link without telemetry from the last minute answers no_telemetry, so use at for a link that is not in a pass right now. Up to 100 ids per call, of which at most 25 without a stored forecast are computed in one call. Entities that cannot be answered are listed in entity_errors with a code: no_telemetry or insufficient_telemetry means the input telemetry is missing or stale, and prediction_unavailable means the id was declined for now (the message says why, e.g. a per-call limit or a busy fill) and a later retry can answer it. Retry only the declined ids, after a short pause, not in a loop. weather-attenuation takes no link_ids: it prices the slant-path attenuation in dB of the links of the caller's network config at one future instant, at, for a ground_station_id, a satellite_id or both. With both, every antenna at the station is priced against the satellite; with one, only the links in view and on a common band. Each item names its ground_station_id, ground_antenna_id and satellite_id. rfi takes no link_ids: one link's interference at one instant, at, named by its ground_station_id, one ground_antenna_id and its satellite_id; its value carries rfi_penalty_db, the loss in dB, and p_interference. ssa takes no link_ids: the contacts of one satellite_id in progress at at (within 7 days of now), at one ground_station_id or, without one, at every station; each value carries the pass start and end, peak elevation, the orbit's age and error, and p_track, the probability the antenna holds the satellite through the pass. demand takes target_at in place of at, with one satellite_id and optionally one ground_station_id, and nothing else: the satellite's pass at target_at over each station on its band; its value carries p_free, the share of the pass's antenna time the satellite can expect under contention, and the competing links in view. Requires the predictions:read scope.",

## 2.10.0

- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/agent`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/agent/properties/hostname`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/agent/properties/install_id`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/agent/properties/version`

## 2.9.1

- Descriptions only.

## 2.9.0

- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "C"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "HF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "K"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "Ka"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "Ku"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "L"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "S"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "UHF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "V"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "VHF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "W"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "X"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band "optical"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/properties/direction "downlink"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/properties/direction "uplink"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/mount_type "az_el"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/mount_type "az_el_xel"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/mount_type "x_y"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/catalog/properties/filled/items "latitude_deg"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/catalog/properties/filled/items "longitude_deg"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/catalog/properties/filled/items "name"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/catalog/properties/filled/items "receive_ranges"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "C"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "HF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "K"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "Ka"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "Ku"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "L"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "S"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "UHF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "V"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "VHF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "W"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "X"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band "optical"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/catalog/properties/filled/items "downlink_ranges"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/catalog/properties/filled/items "fleet"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/catalog/properties/filled/items "name"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/catalog/properties/filled/items "norad_id"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/catalog/properties/filled/items "operator"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "C"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "HF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "K"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "Ka"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "Ku"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "L"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "S"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "UHF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "V"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "VHF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "W"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "X"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band "optical"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "C"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "HF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "K"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "Ka"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "Ku"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "L"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "S"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "UHF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "V"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "VHF"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "W"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "X"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band "optical"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/direction "downlink"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/direction "uplink"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod/properties/standard "dvb-s2"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod/properties/standard "dvb-s2x"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod/properties/standard "other"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/polarization "lhcp"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/polarization "linear_horizontal"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/polarization "linear_vertical"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/polarization "rhcp"`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/rolloff 0.05`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/rolloff 0.1`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/rolloff 0.15`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/rolloff 0.2`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/rolloff 0.25`
- added `enum openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/rolloff 0.35`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/catalog_version`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/altitude_m`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/acquisition_s`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/antenna_diameter_m`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/antenna_efficiency`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/band`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/demo`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/allOf/0/if/properties/direction`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/allOf/0/then/properties/eirp_dbw`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/allOf/1/if/properties/direction`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/allOf/1/then/properties/g_t_db_k`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/allOf/1/then/properties/g_t_elevation_deg`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/properties/direction`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/properties/eirp_dbw`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/properties/g_t_db_k`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/properties/g_t_elevation_deg`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/properties/half_power_beamwidth_deg`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/properties/max_ghz`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/frequency_ranges/additionalProperties/properties/min_ghz`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/min_elevation_deg`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/mount_type`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/slew_rate_deg_s`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/slew_rate_deg_s/properties/az`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/slew_rate_deg_s/properties/el`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/sun_coupling`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/catalog`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/catalog/properties/filled`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/catalog/properties/station_id`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/latitude_deg`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/longitude_deg`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/maintenance`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/maintenance/items/properties/daily_utc`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/maintenance/items/properties/minutes`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/maintenance/items/properties/reason`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/name`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/band`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/max_ghz`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/receive_ranges/items/properties/min_ghz`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/catalog`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/catalog/properties/filled`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/catalog/properties/norad_id`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/demo`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/band`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/max_ghz`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/downlink_ranges/items/properties/min_ghz`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/fleet`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/name`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/norad_id`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/operator`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/allOf/0/if/properties/direction`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/allOf/0/then/properties/g_t_db_k`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/allOf/1/if/properties/direction`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/allOf/1/then/properties/eirp_dbw`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/band`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/bandwidth_mhz`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/direction`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/eirp_dbw`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/frequency_ghz`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/g_t_db_k`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod/allOf/0/if/properties/adaptive`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod/allOf/1/if/properties/standard`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod/properties/adaptive`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod/properties/required_es_n0_db`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod/properties/standard`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcods`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcods/items/properties/efficiency_bps_hz`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcods/items/properties/min_es_n0_db`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcods/items/properties/name`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/polarization`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/rolloff`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/tle`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/tle/properties/line1`
- added `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/tle/properties/line2`
-            "description": "Missing, stale, or invalid signature."
-          },
-          "404": {
-            "description": "No webhook dataset with this id."
-            "description": "The dataset is paused."
-            "description": "An action's decision_id is not the decision that stands on it (unknown_decision): nothing of the report is stored."
-            "description": "The body is not a valid network config document."

## 2.8.2

-            "description": "Payload accepted for ingest."
-        "description": "Reject an action a run holds: nothing is published, it cannot be decided again, and the\nworkflow's later runs hold the same action back as rejected.",
-        "description": "Forgets a custom connector; it registers pending again the next time its bridge checks in.",
-        "description": "Records what a bridge found on its side. A custom bridge's manifest registers it with the\naccount, pending until someone who may edit workflows approves it; a changed manifest waits\nfor approval again, so a bridge's key can propose a connector but never enable one. A Lattice\nor COSMOS bridge checks in only on the plan its output needs.",

## 2.8.1

-            "description": "The account has a network config of its own, holding a station, antenna or satellite (network_config_exists)."
-        "description": "Every pass between from and to in the latest network config, computed from the fleet's\nelement sets and antenna masks and sampled on the step_s grid a run samples (grid_start). Each\npass carries the pass_id a run's item for it carries. Below the satellites feature it covers\nat most FREE_SATELLITES of the tenant's own, as a test run does; the demo fleet's are free.",
-    "description": "Load a ready-made demo fleet into the caller's account, so the other tools have data: 5 ground stations with 7 antennas, 5 sun-synchronous Earth observation satellites on X and Ka band and 1 geostationary one (GOES 19) on L band (ids norad-<NORAD id>) in the network config, and the simulated link telemetry of every pass in the last two hours at a 5 second cadence (es_n0_db, elevation_deg, range_m, frequency_ghz and the rfi noise channel: system_noise_temp_k, noise_diode_on and a contact_id per pass), from the live orbit catalog. The call merges the demo stations, antennas and satellites, with their RF terms, into the caller's network config with PATCH /topology/config, or only the ones it lacks when it already holds the demo (as on a reload), so no tenant entity is overwritten. A network config of the caller's own, holding any station, antenna or satellite and none of the demo, is refused (status 409, network_config_exists) and nothing is written: the demo is simulated and never mixes with a real fleet. Only the demo's own links get telemetry. A key without config:write fails the call, and the error says so. Mission names are real; the telemetry is simulated and implies no access to those missions. The SNR is synthetic: a planted offset per link (a known answer for calibration, not a measured loss), plus a slow wander and noise. It has gaps a real feed has: none before a pass's modem locks, none while Troll is in its daily 06:00 to 09:00 UTC maintenance, and a modem dropout on about one pass in five. Each link's es_n0_db also drops by the rain attenuation its ground station stored for the last 30 minutes, scaled to the link's elevation. Older records are not faded, nor is a link with no stored terms; rain_note counts those links, or says the stored terms could not be read. The data ends at the present and does not advance; calling again rewrites the same points, so it is safe to repeat. The low-orbit demo satellites' links are up only during their passes: ask snr with get_predictions and at, at a time in a pass (get_passes lists them). link_ids answers only while a pass is under way, right after this call. The call also saves the demo workflows pass-yield and rain-fade-swap, marked demo, under any of those slugs the account has not used, and starts a run of each over the next 48 hours, as it does again on a later call once the newest run ends within 24 hours. It saves the scenario \"Storm over Singapore tonight\" (scenario_id scn_demo-storm-singapore, demo: true) again on every call: a rain cell over the Singapore Ka antenna for the next 17:00 to 20:00 UTC window. The demo's forecasts carry real weather only; run a workflow with that scenario_id to see the storm. POST /topology/demo-fleet does exactly the same. The telemetry needs the telemetry:write scope: without it the network config, the workflows and the scenario are still written and the call is an error that says the telemetry was refused.",

## 2.8.0

- added `enum openapi.json/components/schemas/ActionOutcome/properties/outcome "acted"`
- added `enum openapi.json/components/schemas/ActionOutcome/properties/outcome "refused"`
- added `enum workflow-result.schema.json/properties/action/properties/action/anyOf/0 "add"`
- added `enum workflow-result.schema.json/properties/action/properties/action/anyOf/0 "move"`
- added `enum workflow-result.schema.json/properties/action/properties/reason/anyOf/0 "adds_capacity"`
- added `enum workflow-result.schema.json/properties/action/properties/reason/anyOf/0 "original_empty"`
- added `enum workflow-result.schema.json/properties/action/properties/reason/anyOf/0 "overlap"`
- added `enum workflow-result.schema.json/properties/action/properties/reason/anyOf/0 "paid_booking"`
- added `field openapi.json/components/schemas/ActionOutcome/properties/action_id`
- added `field openapi.json/components/schemas/ActionOutcome/properties/decision_id`
- added `field openapi.json/components/schemas/ActionOutcome/properties/outcome`
- added `field openapi.json/components/schemas/ActionOutcome/properties/reason`
- added `field openapi.json/components/schemas/Delivery/properties/actions`
- added `field workflow-result.schema.json/properties/action/properties/action`
- added `field workflow-result.schema.json/properties/action/properties/gain_gb`
- added `field workflow-result.schema.json/properties/action/properties/reason`
- added `field workflow-result.schema.json/properties/action/properties/to_duration_s`
- added `field workflow-result.schema.json/properties/action/properties/to_gb`
- added `field workflow-result.schema.json/properties/action/properties/to_until`
-        "description": "What a plugin wrote into mission control for one run, e.g. {\"timeline_items\": 540}.",
-        "description": "Approve an action a run holds: it is published to the workflow's feed outputs as an\ninstruction for the connected mission control to carry out, and it cannot be rejected\nafterwards. The approval stands for the same action on the workflow's later runs. Asking\nagain is safe: it answers the same feed cursor, or publishes if the first try did not.\nRefused on a plan without Act, even for an action held while the account had it.",
-        "description": "What a plugin wrote into mission control for one of the tenant's runs.",
-            "description": "A conflict: no finished run yet, a changed manifest, or a run that finished or is already delivering when asked to cancel."
-          "description": "The operator's booking of the original to cancel: link, network, booking_id, price, cancel_deadline_utc, state.",
-      "description": "What the item's action comes to, as a sentence for a person: the swap to make, or why there is none to act on (no backup pass, waiting for approval, rejected, shown for review).",
-    "description": "Approve an action a run holds (run_id and item_id from list_actions): it is published to the workflow's mission control connections as an instruction to carry out (a swap can cancel a booked pass) and cannot be rejected afterwards. The approval stands for the same action on the workflow's later runs. Needs the Operator + Act plan (403 plan_required below it), the act:approve scope and a live key.",
-    "description": "The actions a workflow's current run holds for approval (a swap to book, a reroute), each pending, approved, rejected, expired or unavailable (its offer's ground network link was deleted), with the deadline to decide by, its action_id and, once decided, its decision_id. A run holds an action when its workflow has a policy step in approve mode. Requires the predictions:read scope and a live key.",

## 2.7.1

-            "description": "Prediction serving is not enabled in this deployment, or the model family is not served to this tenant (model_family_not_available)."
-            "description": "With workflow: the workflow version has no finished run yet, or none of the scenario_id the read names (no_finished_run, with its workflow_version). A normal state, not a failure: a workflow just saved, a scenario not yet run, or a workflow only test-run as an unsaved draft (a draft run has no version, so it never answers a saved one) answers it until such a run finishes. Start one with POST /predictions."
-        "description": "The actions the workflow's current run holds for approval, each pending, approved,\nrejected or expired. A run holds an action when a policy step in approve mode follows the\nstep that suggested it. Only the newest run that delivered is listed, never a test run. A\ndecision belongs to the action, not the run: when the next run suggests the same action on\nthe same pass, it is listed as it was decided.",
-            "description": "The action was decided already (action_decided; approving an approved action again is not an error), its deadline has passed (action_expired), a newer run or a newer version of the workflow answers it now (action_stale), the run was cancelled (run_cancelled), or the run published to no mission control connection (no_feed_output)."
-            "description": "The action was decided already (action_decided; approving an approved action again is not an error), its deadline has passed (action_expired), a newer run or a newer version of the workflow answers it now (action_stale), the run was cancelled (run_cancelled), or the run published to no mission control connection (no_feed_output)."
-        "description": "Telemetry records, each checked against the latest network config.",
-            "description": "No network config was uploaded (unless missing_ok=true), or no such version."
-    "description": "The actions a workflow's current run holds for approval (a swap to book, a reroute), each pending, approved, rejected or expired, with the deadline to decide by, its action_id and, once decided, its decision_id. A run holds an action when its workflow has a policy step in approve mode. Requires the predictions:read scope and a live key.",

## 2.7.0

- added `field mcp-tools.json/put_workflow/inputSchema/properties/create`
-            "description": "A workflow run's id: answers the run (status, stage or items, deliveries); satellite_id, antenna_id, station_id and pass_id narrow its items.",
-              "description": "A workflow run's id: answers the run (status, stage or items, deliveries); satellite_id, antenna_id, station_id and pass_id narrow its items.",
-            "description": "A workflow's name: answers its newest finished run (409 when it has none; POST /predictions starts one), or with as_of_utc the newest finished by then. A read never starts a run; workflow_version pins a version, scenario_id a scenario, and satellite_id, antenna_id, station_id and pass_id narrow.",
-              "description": "A workflow's name: answers its newest finished run (409 when it has none; POST /predictions starts one), or with as_of_utc the newest finished by then. A read never starts a run; workflow_version pins a version, scenario_id a scenario, and satellite_id, antenna_id, station_id and pass_id narrow.",
-        "description": "The workflow's runs of every status and version, newest first (to the second): a failed or cancelled run,\nor one of a version since edited, shows here though GET /predictions?workflow= answers only\nthe newest finished run. next_before pages on while older runs may be left.",
-        "description": "Deletes a saved workflow, every version of it: a run naming it is 404 from then on. Its\npast runs stay readable by run id. A template is never saved, so it is never deleted.",
-            "description": "A conflict: no finished run yet, a changed manifest, or a run that finished or is already delivering when asked to cancel."
-        "description": "Save a workflow's name and graph as the slug's next version. A graph the validator finds\nissues with is refused whole, with every issue.",
-            "description": "An unknown workflow, run, cursor or connector, or workflows are off."
-            "description": "No network config was uploaded, or no such version."
-        "description": "Take the demo fleet out of the caller's account: every satellite and antenna its network\nconfig holds as the demo's (demo_network.demo_entities), and a station once all its antennas\ngo, in one PATCH /topology/config with the caller's key, so it is a new version like any\nwrite; then the workflows the demo load saved that are still the demo's, and its storm. The\naccount's own stations, antennas, satellites, workflows and scenarios stay. Safe to repeat.",
-        "description": "Every pass between from and to in the latest network config, computed from the fleet's\nelement sets and antenna masks and sampled every step_s from `from`, as a run samples it. Each\npass carries the pass_id a run's item for it carries. Below the satellites feature it covers\nat most FREE_SATELLITES of the tenant's own, as a test run does; the demo fleet's are free.",
-    "description": "Save a workflow under a slug as a new version: a name and a graph of nodes ({id, kind, ref, params, position}) and edges ({id, from: {node, port}, to: {node, port}}). Kinds: input (passes or links: step_s, satellite_ids, antenna_ids), lane (snr, weather; demand, rfi and ssa run only once a model serves them), transform (sinr, capacity, success, expected_gb, sum_by, modcod_schedule, swap, ledger, lock_loss), condition (threshold: column, quantile, op, value; ports true and false), output (predictions, exactly one; feed; destination). Start from a template's graph (list_workflows with templates true). A graph with issues is refused with each one. Requires the workflows:write or config:write scope and a live key.",

## 2.6.0

- added `field mcp-tools.json/create_scenario/inputSchema/properties/demo`
- added `field mcp-tools.json/create_scenario/inputSchema/properties/fades`
- added `field mcp-tools.json/create_scenario/inputSchema/properties/fades/additionalProperties/items/properties/from_utc`
- added `field mcp-tools.json/create_scenario/inputSchema/properties/fades/additionalProperties/items/properties/ramp_s`
- added `field mcp-tools.json/create_scenario/inputSchema/properties/fades/additionalProperties/items/properties/to_utc`
- added `field mcp-tools.json/create_scenario/inputSchema/properties/fades/additionalProperties/items/properties/zenith_db_12ghz`
- added `field openapi.json/components/schemas/Scenario/properties/demo`
- added `field openapi.json/components/schemas/Scenario/properties/fades`
- added `field openapi.json/components/schemas/TimedFade/properties/from_utc`
- added `field openapi.json/components/schemas/TimedFade/properties/ramp_s`
- added `field openapi.json/components/schemas/TimedFade/properties/to_utc`
- added `field openapi.json/components/schemas/TimedFade/properties/zenith_db_12ghz`
-        "description": "Take the demo fleet out of the caller's account: every satellite and antenna its network\nconfig holds as the demo's (demo_network.demo_entities), and a station once all its antennas\ngo, in one PATCH /topology/config with the caller's key, so it is a new version like any\nwrite; then the workflows the demo load saved that are still the demo's. The account's own\nstations, antennas, satellites and workflows stay. Safe to repeat.",
-    "description": "Load a ready-made demo fleet into the caller's account, so the other tools have data: 5 ground stations with 7 antennas, 5 sun-synchronous Earth observation satellites on X and Ka band and 1 geostationary one (GOES 19) on L band (ids norad-<NORAD id>) in the network config, and the simulated link telemetry of every pass in the last two hours at a 5 second cadence (es_n0_db, elevation_deg, range_m, frequency_ghz and the rfi noise channel: system_noise_temp_k, noise_diode_on and a contact_id per pass), from the live orbit catalog. The call merges the demo stations, antennas and satellites, with their RF terms, into the caller's network config with PATCH /topology/config, or only the ones it lacks when it already holds the demo (as on a reload), so no tenant entity is overwritten. A network config of the caller's own, holding any station, antenna or satellite and none of the demo, is refused (status 409, network_config_exists) and nothing is written: the demo is simulated and never mixes with a real fleet. Only the demo's own links get telemetry. A key without config:write fails the call, and the error says so. Mission names are real; the telemetry is simulated and implies no access to those missions. The SNR is synthetic: a planted offset per link (a known answer for calibration, not a measured loss), plus a slow wander, noise and a planted evening rain cell over the Singapore antenna. It has gaps a real feed has: none before a pass's modem locks, none while Troll is in its daily 06:00 to 09:00 UTC maintenance, and a modem dropout on about one pass in five. Each link's es_n0_db also drops by the rain attenuation its ground station stored for the last 30 minutes, scaled to the link's elevation, where that is more than the planted rain. Older records are not faded, nor is a link with no stored terms; rain_note counts those links, or says the stored terms could not be read. The data ends at the present and does not advance; calling again rewrites the same points, so it is safe to repeat. The low-orbit demo satellites' links are up only during their passes: ask snr with get_predictions and at, at a time in a pass (get_passes lists them). link_ids answers only while a pass is under way, right after this call. Requires the telemetry:write scope.",

## 2.5.0

- added `endpoint DELETE /predictions/feed/readers/{consumer}`

## 2.4.0

- added `endpoint DELETE /predictions/workflows/{slug}`
- added `endpoint DELETE /topology/scenarios/{scenario_id}`
- added `enum mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/kind "condition"`
- added `enum mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/kind "input"`
- added `enum mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/kind "lane"`
- added `enum mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/kind "output"`
- added `enum mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/kind "transform"`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/demo`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/edges`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/edges/items/properties/from`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/edges/items/properties/from/properties/node`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/edges/items/properties/from/properties/port`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/edges/items/properties/id`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/edges/items/properties/to`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/edges/items/properties/to/properties/node`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/edges/items/properties/to/properties/port`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/id`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/kind`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/params`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/position`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/position/properties/x`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/position/properties/y`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/graph/properties/nodes/items/properties/ref`
- added `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/name`
- added `field openapi.json/components/schemas/RunRequest/properties/definition`

## 2.3.0

- added `endpoint GET /topology/orbits`

## 2.2.0

- added `field workflow-result.schema.json/properties/action/properties/from_held`
- added `field workflow-result.schema.json/properties/action/properties/to_offer`
- added `field workflow-result.schema.json/properties/entity/properties/booking`

## 2.1.0

- added `endpoint DELETE /topology/demo-fleet`
-    "description": "Load a ready-made demo fleet into the caller's account, so the other tools have data: 5 ground stations with 7 antennas, 5 sun-synchronous Earth observation satellites on X and Ka band and 1 geostationary one (GOES 19) on L band (ids norad-<NORAD id>) in the network config, and the simulated link telemetry of every pass in the last two hours at a 5 second cadence (es_n0_db, elevation_deg, range_m, frequency_ghz and the rfi noise channel: system_noise_temp_k, noise_diode_on and a contact_id per pass), from the live orbit catalog. The call merges the demo stations, antennas and satellites, with their RF terms, into the caller's network config with PATCH /topology/config, unless the config already holds a demo id (as on a reload), so no tenant entity is overwritten. The telemetry names the demo ids, so on a fresh account a key without config:write fails the call, and the error says so. Mission names are real; the telemetry is simulated and implies no access to those missions. The SNR is synthetic: a planted offset per link (a known answer for calibration, not a measured loss), plus a slow wander, noise and a planted evening rain cell over the Singapore antenna. It has gaps a real feed has: none before a pass's modem locks, none while Troll is in its daily 06:00 to 09:00 UTC maintenance, and a modem dropout on about one pass in five. Each link's es_n0_db also drops by the rain attenuation its ground station stored for the last 30 minutes, scaled to the link's elevation, where that is more than the planted rain. Older records are not faded, nor is a link with no stored terms; rain_note counts those links, or says the stored terms could not be read. The data ends at the present and does not advance; calling again rewrites the same points, so it is safe to repeat. The low-orbit demo satellites' links are up only during their passes: ask snr with get_predictions and at, at a time in a pass (get_passes lists them). link_ids answers only while a pass is under way, right after this call. Requires the telemetry:write scope.",

## 2.0.0

- added `enum mcp-tools.json/get_predictions/inputSchema/properties/model_family "demand"`
- added `enum mcp-tools.json/get_predictions/inputSchema/properties/model_family "rfi"`
- added `enum mcp-tools.json/get_predictions/inputSchema/properties/model_family "snr"`
- added `enum mcp-tools.json/get_predictions/inputSchema/properties/model_family "ssa"`
- added `enum mcp-tools.json/get_predictions/inputSchema/properties/model_family "weather-attenuation"`
- added `enum mcp-tools.json/get_telemetry/inputSchema/properties/agg "last"`
- added `enum mcp-tools.json/get_telemetry/inputSchema/properties/agg "max"`
- added `enum mcp-tools.json/get_telemetry/inputSchema/properties/agg "mean"`
- added `enum mcp-tools.json/get_telemetry/inputSchema/properties/agg "min"`
- added `enum mcp-tools.json/get_telemetry/inputSchema/properties/interval "15m"`
- added `enum mcp-tools.json/get_telemetry/inputSchema/properties/interval "15s"`
- added `enum mcp-tools.json/get_telemetry/inputSchema/properties/interval "1h"`
- added `enum mcp-tools.json/get_telemetry/inputSchema/properties/interval "1m"`
- added `enum mcp-tools.json/get_telemetry/inputSchema/properties/interval "30s"`
- added `enum mcp-tools.json/get_telemetry/inputSchema/properties/interval "5m"`
- added `enum mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/dataset/anyOf/0 "audit"`
- added `enum mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/dataset/anyOf/0 "live"`
- added `enum mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/dataset/anyOf/0 "sim"`
- added `field mcp-tools.json/get_predictions/inputSchema/properties/target_at`
- added `field mcp-tools.json/get_telemetry/inputSchema/properties/agg`
- added `field mcp-tools.json/get_telemetry/inputSchema/properties/end`
- added `field mcp-tools.json/get_telemetry/inputSchema/properties/field`
- added `field mcp-tools.json/get_telemetry/inputSchema/properties/ground_antenna_id`
- added `field mcp-tools.json/get_telemetry/inputSchema/properties/ground_station_id`
- added `field mcp-tools.json/get_telemetry/inputSchema/properties/interval`
- added `field mcp-tools.json/get_telemetry/inputSchema/properties/satellite_id`
- added `field mcp-tools.json/get_telemetry/inputSchema/properties/start`
- added `field mcp-tools.json/send_telemetry/inputSchema/properties/records`
- added `field mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/contact_id`
- added `field mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/dataset`
- added `field mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/fields`
- added `field mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/ground_antenna_id`
- added `field mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/ground_station_id`
- added `field mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/radio_id`
- added `field mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/satellite_id`
- added `field mcp-tools.json/send_telemetry/inputSchema/properties/records/items/properties/time`
- added `tool get_telemetry`
- added `tool send_telemetry`
- removed `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/agg "last"`
- removed `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/agg "max"`
- removed `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/agg "mean"`
- removed `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/agg "min"`
- removed `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "15m"`
- removed `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "15s"`
- removed `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "1h"`
- removed `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "1m"`
- removed `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "30s"`
- removed `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "5m"`
- removed `enum mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/dataset/anyOf/0 "audit"`
- removed `enum mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/dataset/anyOf/0 "live"`
- removed `enum mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/dataset/anyOf/0 "sim"`
- removed `field mcp-tools.json/get_fleet/inputSchema/properties/as_of_utc`
- removed `field mcp-tools.json/get_fleet/inputSchema/properties/freshness_seconds`
- removed `field mcp-tools.json/get_fleet/inputSchema/properties/ground_antenna_id`
- removed `field mcp-tools.json/get_fleet/inputSchema/properties/ground_station_id`
- removed `field mcp-tools.json/get_fleet/inputSchema/properties/satellite_id`
- removed `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/agg`
- removed `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/end`
- removed `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/field`
- removed `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/ground_antenna_id`
- removed `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/ground_station_id`
- removed `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval`
- removed `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/satellite_id`
- removed `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/start`
- removed `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records`
- removed `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/contact_id`
- removed `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/dataset`
- removed `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/fields`
- removed `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/ground_antenna_id`
- removed `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/ground_station_id`
- removed `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/radio_id`
- removed `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/satellite_id`
- removed `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/time`
- removed `tool get_fleet`
- removed `tool get_telemetry_v2`
- removed `tool send_telemetry_v2`
-  "get_fleet": {
-    "description": "The fleet as declared and as observed, from GET /topology: config is the latest network config ({version, document}; null when there is none or the key lacks config:read), and state is the newest value of each field per ground antenna and satellite reported within freshness_seconds (default 300, at most 3600). An empty state means nothing has reported in the window. Requires the topology:read scope.",
-    "inputSchema": {
-      "additionalProperties": false,
-      "properties": {
-        "as_of_utc": {
-          "format": "date-time",
-          "type": "string"
-        },
-        "freshness_seconds": {
-          "maximum": 3600,
-          "minimum": 1,
-          "type": "number"
-        },
-        "ground_antenna_id": {
-          "description": "Only these ground_antenna_ids.",
-          "items": {
-            "type": "string"
-          },
-          "type": "array"
-        },
-        "ground_station_id": {
-          "description": "Only these ground_station_ids.",
-          "items": {
-            "type": "string"
-          },
-          "type": "array"
-        },
-        "satellite_id": {
-          "description": "Only these satellite_ids.",
-          "items": {
-            "type": "string"
-          },
-          "type": "array"
-        }
-      },
-      "type": "object"
-    }
-  },
-    "description": "Forecasts from Constellation's models. For snr (the default family), ask by instant: pass at (a future UTC instant) with a satellite_id, a ground_station_id or ground_antenna_id, or both sides, and no link_ids. Each link up at that instant comes back with its snr_db_p50 in dB, named by ground_station_id, ground_antenna_id and satellite_id; optical links (3000 GHz or more) return rx_power_dbm_p50, received power in dBm under clear sky. A link that is not up at that instant is listed in entity_errors (below_min_elevation), so pick a time in a pass. link_ids is the other snr form, for links sending telemetry now: ground antenna ids from the caller's network config (see get_topology), forecast a few minutes past their latest telemetry. A link without telemetry from the last minute answers no_telemetry, so use at for a link that is not in a pass right now. Up to 100 ids per call, of which at most 25 without a stored forecast are computed in one call. Entities that cannot be answered are listed in entity_errors with a code: no_telemetry or insufficient_telemetry means the input telemetry is missing or stale, and prediction_unavailable means the id was declined for now (the message says why, e.g. a per-call limit or a busy fill) and a later retry can answer it. Retry only the declined ids, after a short pause, not in a loop. weather-attenuation takes no link_ids: it prices the slant-path attenuation in dB of the links of the caller's network config at one future instant, at, for a ground_station_id, a satellite_id or both. With both, every antenna at the station is priced against the satellite; with one, only the links in view and on a common band. Each item names its ground_station_id, ground_antenna_id and satellite_id. Requires the predictions:read scope.",
-          "description": "weather-attenuation (required there), or snr: the future UTC instant to forecast the links at.",
-          "description": "snr with at: ground antenna ids from the network config; not with ground_station_id.",
-          "description": "weather-attenuation, or snr with at: a ground station id from the network config.",
-          "description": "snr from live telemetry: ground antenna ids sending telemetry now. Not taken by weather-attenuation.",
-          "description": "snr (default) for link SNR, or weather-attenuation for a link's attenuation at one instant.",
-          "description": "weather-attenuation, or snr with at: a satellite id from the network config.",
-  "get_telemetry_v2": {
-    "description": "Link telemetry written with send_telemetry_v2 between start and end, one record per time and id set, oldest first. Set interval and agg to aggregate numeric fields into windows; a raw read spans at most an hour. Requires the topology:read scope.",
-    "description": "The newest value of each field per ground antenna and satellite reported within freshness_seconds (default 300, at most 3600). An empty list means nothing has reported in the window. Requires the topology:read scope.",
-  "send_telemetry_v2": {

## 1.6.4

-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-        "description": "Load the demo fleet into the caller's account: demo_network_config.json (5 ground\nstations, 6 antennas and 5 sun-synchronous Earth observation satellites) as its network\nconfig, then the telemetry of its passes in the last two hours, then the demo workflows\nwith a first run of each. Safe to repeat: a config that holds the demo is kept, the\ntelemetry rewritten, and a workflow already saved under a demo slug left as it is.",
-            "description": "Malformed request body (not valid JSON)."
-            "description": "Malformed request body (not valid JSON)."
-    "description": "Load a ready-made demo fleet into the caller's account, so the other tools have data: 5 ground stations with 6 antennas and 5 sun-synchronous Earth observation satellites on X and Ka band (ids norad-<NORAD id>) in the network config, and the link telemetry of every pass in the last two hours at a 5 second cadence (es_n0_db, elevation_deg, range_m, frequency_ghz and the rfi noise channel: system_noise_temp_k, noise_diode_on and a contact_id per pass), from the live orbit catalog. The call merges the demo stations, antennas and satellites, with their RF terms, into the caller's network config with PATCH /topology/config, unless the config already holds a demo id (as on a reload), so no tenant entity is overwritten. The telemetry names the demo ids, so on a fresh account a key without config:write fails the call, and the error says so. The SNR is synthetic: a planted offset per link (a known answer for calibration, not a measured loss), plus a slow wander and noise. Each link's es_n0_db also drops by the rain attenuation its ground station stored for the last 30 minutes, scaled to the link's elevation. Older records are not faded, nor is a link with no stored terms; rain_note counts those links, or says the stored terms could not be read. The data ends at the present and does not advance; calling again rewrites the same points, so it is safe to repeat. The demo satellites are in low orbit, so a link is up only during its passes: ask snr with get_predictions and at, at a time in a pass (get_passes lists them). link_ids answers only while a pass is under way, right after this call. Requires the telemetry:write scope.",

## 1.6.3

-    "description": "Forecasts for named entities from Constellation's models; the ids go in link_ids whatever the family. The default family, snr, returns signal-to-noise forecasts in dB as a point value (snr_db_p50) per link and horizon; optical links (3000 GHz or more) return rx_power_dbm_p50, received power in dBm under clear sky; a link id is a ground antenna id from the caller's network config (see get_topology). To ask snr by instant, pass at (a future UTC instant) with a satellite_id, a ground_station_id or ground_antenna_id, or both sides, and no link_ids: each link up at that instant comes back with its snr_db_p50, named by ground_station_id, ground_antenna_id and satellite_id. Up to 100 ids per call, of which at most 25 without a stored forecast are computed in one call. Entities that cannot be answered are listed in entity_errors with a code: no_telemetry or insufficient_telemetry means the input telemetry is missing or stale, and prediction_unavailable means the id was declined for now (the message says why, e.g. a per-call limit or a busy fill) and a later retry can answer it. Retry only the declined ids, after a short pause, not in a loop. weather-attenuation takes no link_ids: it prices the slant-path attenuation in dB of the links of the caller's network config at one future instant, at, for a ground_station_id, a satellite_id or both. With both, every antenna at the station is priced against the satellite; with one, only the links in view and on a common band. Each item names its ground_station_id, ground_antenna_id and satellite_id. Requires the predictions:read scope.",
-          "description": "Ids to forecast: ground antenna ids for snr. Not taken by weather-attenuation.",
-    "description": "Load a ready-made demo fleet into the caller's account, so the other tools have data: 5 ground stations with 6 antennas and 5 sun-synchronous Earth observation satellites on X and Ka band (ids norad-<NORAD id>) in the network config, and the link telemetry of every pass in the last two hours at a 5 second cadence (es_n0_db, elevation_deg, range_m, frequency_ghz and the rfi noise channel: system_noise_temp_k, noise_diode_on and a contact_id per pass), from the live orbit catalog. The call merges the demo stations, antennas and satellites, with their RF terms, into the caller's network config with PATCH /topology/config, unless the config already holds a demo id (as on a reload), so no tenant entity is overwritten. The telemetry names the demo ids, so on a fresh account a key without config:write fails the call, and the error says so. The SNR is synthetic: a planted offset per link (a known answer for calibration, not a measured loss), plus a slow wander and noise. Each link's es_n0_db also drops by the rain attenuation its ground station stored for the last 30 minutes, scaled to the link's elevation. Older records are not faded, nor is a link with no stored terms; rain_note counts those links, or says the stored terms could not be read. The data ends at the present and does not advance; calling again rewrites the same points, so it is safe to repeat. SNR forecasts need telemetry from the last minute, so call load_demo_fleet again right before get_predictions. Requires the telemetry:write scope.",

## 1.6.2

-            "description": "Credential scopes do not permit predictions:read, or the plan does not include the model family (plan_required: demand needs learned_corrections)."

## 1.6.1

-    "description": "Load a ready-made demo fleet into the caller's account, so the other tools have data: 5 ground stations with 6 antennas and 5 sun-synchronous Earth observation satellites on X and Ka band (ids norad-<NORAD id>) in the network config, and the link telemetry of every pass in the last two hours at a 30 second cadence (es_n0_db, elevation_deg, range_m and frequency_ghz), from the live orbit catalog. The call merges the demo stations, antennas and satellites, with their RF terms, into the caller's network config with PATCH /topology/config, unless the config already holds a demo id (as on a reload), so no tenant entity is overwritten. The telemetry names the demo ids, so on a fresh account a key without config:write fails the call, and the error says so. The SNR is synthetic: a planted offset per link (a known answer for calibration, not a measured loss), plus a slow wander and noise. Each link's es_n0_db also drops by the rain attenuation its ground station stored for the last 30 minutes, scaled to the link's elevation. Older records are not faded, nor is a link with no stored terms; rain_note counts those links, or says the stored terms could not be read. The data ends at the present and does not advance; calling again rewrites the same points, so it is safe to repeat. SNR forecasts need telemetry from the last minute, so call load_demo_fleet again right before get_predictions. Requires the telemetry:write scope.",

## 1.6.0

- added `field mcp-tools.json/get_passes/inputSchema/properties/antenna_id`
- added `field mcp-tools.json/get_passes/inputSchema/properties/from`
- added `field mcp-tools.json/get_passes/inputSchema/properties/satellite_id`
- added `field mcp-tools.json/get_passes/inputSchema/properties/step_s`
- added `field mcp-tools.json/get_passes/inputSchema/properties/to`
- added `field mcp-tools.json/get_run/inputSchema/properties/antenna_id`
- added `field mcp-tools.json/get_run/inputSchema/properties/page`
- added `field mcp-tools.json/get_run/inputSchema/properties/page_records`
- added `field mcp-tools.json/get_run/inputSchema/properties/pass_id`
- added `field mcp-tools.json/get_run/inputSchema/properties/satellite_id`
- added `field mcp-tools.json/get_run/inputSchema/properties/station_id`
- added `field mcp-tools.json/get_run/inputSchema/properties/workflow`
- added `tool get_passes`
-    "description": "Approve an action a run holds (run_id and item_id from list_actions): it is published to the workflow's mission control connections as an instruction to carry out (a swap can cancel a booked pass) and cannot be rejected afterwards. Requires the act:approve scope.",
-    "description": "A run's status and, when done, every pass: pass_id, AOS, LOS, expected GB at p10/p50/p90, and the explain ledger naming each lane's value and source.",
-    "inputSchema": {
-      "additionalProperties": false,
-      "properties": {
-        }
-      },
-      "required": [
-        "run_id"
-      ],
-    "description": "The actions a workflow's current run holds for approval (a swap to book, a reroute), each pending, approved, rejected or expired, with the deadline to decide by, its action_id and, once decided, its decision_id. A run holds an action when its workflow has a policy step in approve mode.",
-    "description": "The caller's saved workflows, the latest version of each, as a name and a node graph. With templates true, the read-only templates instead (pass-yield, antenna-capacity, modcod-plan, rain-fade-swap, audit-ledger, and rfi-watch, marked available false where no rfi model is served), and lanes: each lane with whether a run prices it here and, where not, why; copy a template by saving its graph with put_workflow under your own slug.",
-    "description": "Save a workflow under a slug as a new version: a name and a graph of nodes ({id, kind, ref, params, position}) and edges ({id, from: {node, port}, to: {node, port}}). Kinds: input (passes or links: step_s, satellite_ids, antenna_ids), lane (snr, weather; demand, rfi and ssa run only once a model serves them), transform (sinr, capacity, success, expected_gb, sum_by, modcod_schedule, swap, ledger, lock_loss), condition (threshold: column, quantile, op, value; ports true and false), output (predictions, exactly one; feed; destination). Start from a template's graph (list_workflows with templates true). A graph with issues is refused with each one. Requires the workflows:write or config:write scope.",
-    "description": "Reject an action a run holds (run_id and item_id from list_actions): nothing is published and it cannot be decided again. Requires the act:approve scope.",
-    "description": "Start a run of a saved workflow over a UTC window (from and to) or at one time (at), optionally against a scenario_id. Returns a run_id for get_run. Every time carries a UTC offset. Requires the workflows:write scope.",
-    "description": "Write link telemetry keyed by the caller's network config: up to 1,000 records per call. Each record names a ground_station_id, one of its ground_antenna_ids and a satellite_id, as the network config has them. Antenna fields: azimuth_deg, elevation_deg, tracking_error_az_deg, tracking_error_el_deg, track_mode, range_m, range_rate_m_s. Carrier fields: carrier_locked, subcarrier_locked, symbol_locked, frame_locked, c_n0_dbhz, es_n0_db, rx_power_dbm, frequency_ghz, carrier_offset_hz, frames_delivered, frames_good, uplink_status, modcod, tx_power_dbm, ber, per, system_noise_temp_k, noise_power_dbm, noise_diode_on. A batch with one invalid record is rejected whole, naming its index, field and reason. Requires the telemetry:write scope.",

## 1.5.3

-            "description": "The account has a network config of its own (network_config_exists)."

## 1.5.2

-            "description": "Credential scopes do not permit predictions:read."
-            "description": "The prediction store is temporarily unreadable; retry later."
-            "description": "The key lacks the scope, is a test key (live_key_required), or the plan does not include the feature (plan_required names the plan that does)."

## 1.5.1

-            "description": "A conflict: no finished run yet, a changed manifest, or a run that finished or is already delivering when asked to cancel."

## 1.5.0

- added `field mcp-tools.json/put_workflow/inputSchema/properties/demo`
- added `field openapi.json/components/schemas/WorkflowDefinition/properties/demo`
-        "description": "A pass log of the past week for SAMPLE_SATELLITES, one row inside each pass an\naudit-ledger run of that week finds (the same sightings, on a run's step): delivered, short,\nfailed, missed, and some passes left unlogged. Only for an account whose network config holds\nthose satellites as the demo's (demo_network.demo_entities).",
-        "description": "Load the demo fleet into the caller's account: 7 ground stations, 22 antennas, 6\ngeostationary satellites and NOAA-20 in low orbit as its network config, then two hours of\nthe geostationary links' telemetry ending now. Safe to repeat: a config that holds the demo is kept and the telemetry rewritten.",
-            "description": "The demo network config is in place. `network_config` says whether it was merged now or already held; `telemetry` counts the records posted, or is the refusal of POST /telemetry (its status and body: 403 insufficient_scope for a key without telemetry:write, 429 or 503 while telemetry cannot be written)."
-            "description": "The key lacks config:write, or the plan does not allow 6 satellites."
-    "description": "Load a ready-made demo fleet into the caller's account, so the other tools have data: 7 ground stations with 22 antennas, 6 geostationary satellites and NOAA-20 in low orbit (ids norad-<NORAD id>) in the network config, and two hours of link telemetry per geostationary antenna at a 30 second cadence (es_n0_db, elevation_deg, range_m and frequency_ghz). The call merges the demo stations, antennas and satellites, with their RF terms, into the caller's network config with PATCH /topology/config, unless the config already holds a demo id (as on a reload), so no tenant entity is overwritten. The telemetry names the demo ids, so on a fresh account a key without config:write fails the call, and the error says so. The SNR is synthetic: a planted offset per link (a known answer for calibration, not a measured loss), plus a slow wander and noise. Each link's es_n0_db also drops by the rain attenuation its ground station stored for the last 30 minutes, scaled to the link's elevation. Older records are not faded, nor is a link with no stored terms; rain_note counts those links, or says the stored terms could not be read. The data ends at the present and does not advance; calling again rewrites the same points, so it is safe to repeat. SNR forecasts need telemetry from the last minute, so call load_demo_fleet again right before get_predictions. Requires the telemetry:write scope.",

## 1.4.0

- added `field workflow-result.schema.json/properties/note`

## 1.3.0

- added `endpoint GET /predictions/actions/decisions`
- added `endpoint GET /predictions/contract-minimum`
- added `endpoint GET /predictions/runs`
- added `endpoint PUT /predictions/contract-minimum`
- added `field openapi.json/components/schemas/ContractMinimum/properties/min_gb`

## 1.2.2

-        "description": "Finished runs' items as OTLP log requests, oldest first, after a cursor. A plugin inside a\ncustomer's mission control polls this from their side and keeps the last cursor it applied;\nnaming itself (consumer) lets the platform show when it last pulled, and gets it only the\nresources of feed outputs to its connection: a run's entry repeats its items per output.\n\nA bridge that pages (`page_records`) gets an entry with more records than that in pages:\nthe first here, with `next_page`, and the rest from `cursor=<the entry>&page=<n>`, which it\njoins before applying the run. A bridge that does not page always gets whole entries.\n\n`oldest` is the oldest entry the feed still holds (null when it holds none): entries expire\nFEED_TTL after they were published, so a bridge whose cursor sorts before `oldest` may have\nmissed entries that expired while it was offline.",

## 1.2.1

-        "description": "A pass log of the past week for SAMPLE_SATELLITES, one row inside each pass an\naudit-ledger run of that week finds (the same sightings, on a run's step): delivered, short,\nfailed, missed, and some passes left unlogged. Only for an account whose network config holds\nthose satellites as the demo defines them.",
-        "description": "Every pass between from and to in the latest network config, computed from the fleet's\nelement sets and antenna masks and sampled every step_s from `from`, as a run samples it. Each\npass carries the pass_id a run's item for it carries. Below the satellites feature it covers\nat most FREE_SATELLITES, as a test run does.",

## 1.2.0

- added `endpoint DELETE /predictions/views/{view_id}`
- added `endpoint GET /predictions/views`
- added `endpoint POST /predictions/views`
- added `endpoint PUT /predictions/views/{view_id}`
- added `field openapi.json/components/schemas/ViewBody/properties/default`
- added `field openapi.json/components/schemas/ViewBody/properties/name`
- added `field openapi.json/components/schemas/ViewBody/properties/run_id`
- added `field openapi.json/components/schemas/ViewBody/properties/to`

## 1.1.0

- added `field workflow-result.schema.json/properties/quantity`
- added `field workflow-result.schema.json/properties/unit`
-        "description": "The fleet as declared (the latest network config, as /topology/config holds it) and as\nobserved (the newest value of each field per antenna and satellite in the window), with the\nentities of the context layers `layers` names in `state`: each station's rain and fade\n(contacts/context). `declined` names a layer that has none and why, e.g. ssa while no model\nserves it. `config`\nis null when there is no network config, or when the key may not read it (no config:read,\nconfig:write or workflows:write): topology:read alone still reads the observed state and the\nlayers.",

## 1.0.0

- First published contract: openapi.json (the routes a customer calls with their own key),
  workflow-result.schema.json (constellation.item/v2), telemetry.proto
  (constellation.ingest.v2) and mcp-tools.json.
