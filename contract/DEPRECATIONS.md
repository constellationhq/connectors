# Deprecations

What the published contract will drop, and the version that drops it. `make contract-check`
fails a change that removes anything a client can rely on unless it is listed here, and the
publish then makes that release a major one. List the removal version as the next major (the
latest contract-v* release's major plus one). Add the row when the item is deprecated, so
clients see it coming; remove the item when that version is due.

An item is named as the check names it:

- `endpoint GET /predictions/feed`
- `tool get_predictions` (an MCP tool)
- `family snr` (a model family in contracts/models/model_catalog.json)
- `field openapi.json/components/schemas/Name/properties/field`
- `enum workflow-result.schema.json/properties/severity "info"`
- `proto telemetry.proto/Message/field = 3`
- `file telemetry.proto`

| Item | Removed in | Use instead |
| --- | --- | --- |
| `family snr-v2` | 2.0.0 | `snr`, which serves the same Link SNR v2 release; the API still answers `model_family=snr-v2` as `snr` |
| `tool get_fleet` | 2.0.0 | the same in MCP tool `get_topology`, which now returns the config and state `get_fleet` did |
| `field mcp-tools.json/get_fleet/inputSchema/properties/as_of_utc` | 2.0.0 | the same in MCP tool `get_topology`, which now returns the config and state `get_fleet` did |
| `field mcp-tools.json/get_fleet/inputSchema/properties/freshness_seconds` | 2.0.0 | the same in MCP tool `get_topology`, which now returns the config and state `get_fleet` did |
| `field mcp-tools.json/get_fleet/inputSchema/properties/ground_antenna_id` | 2.0.0 | the same in MCP tool `get_topology`, which now returns the config and state `get_fleet` did |
| `field mcp-tools.json/get_fleet/inputSchema/properties/ground_station_id` | 2.0.0 | the same in MCP tool `get_topology`, which now returns the config and state `get_fleet` did |
| `field mcp-tools.json/get_fleet/inputSchema/properties/satellite_id` | 2.0.0 | the same in MCP tool `get_topology`, which now returns the config and state `get_fleet` did |
| `tool get_telemetry_v2` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/agg "last"` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/agg "max"` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/agg "mean"` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/agg "min"` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "15m"` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "15s"` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "1h"` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "1m"` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "30s"` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `enum mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval "5m"` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/agg` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/end` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/field` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/ground_antenna_id` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/ground_station_id` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/interval` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/satellite_id` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `field mcp-tools.json/get_telemetry_v2/inputSchema/properties/start` | 2.0.0 | the same in MCP tool `get_telemetry` |
| `tool send_telemetry_v2` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `enum mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/dataset/anyOf/0 "audit"` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `enum mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/dataset/anyOf/0 "live"` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `enum mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/dataset/anyOf/0 "sim"` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/contact_id` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/dataset` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/fields` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/ground_antenna_id` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/ground_station_id` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/radio_id` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/satellite_id` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `field mcp-tools.json/send_telemetry_v2/inputSchema/properties/records/items/properties/time` | 2.0.0 | the same in MCP tool `send_telemetry` |
| `field workflow-result.schema.json/properties/action/properties/gain_gb_p10` | 3.0.0 | `gain_gb`, the swap's gain over doing nothing at the p50; until then `gain_gb_p10` is that gain at the p10 |
| `field mcp-tools.json/get_predictions/inputSchema/properties/link_ids` | 4.0.0 | `at` with `satellite_id`, `ground_station_id`, or `ground_antenna_id` on MCP tool `get_predictions` |
| `field mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes` | 4.0.0 | `at` with `satellite_id`, `ground_station_id`, or `ground_antenna_id` on MCP tool `get_predictions` |
| `enum mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes 1` | 4.0.0 | `at` with `satellite_id`, `ground_station_id`, or `ground_antenna_id` on MCP tool `get_predictions` |
| `enum mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes 3` | 4.0.0 | `at` with `satellite_id`, `ground_station_id`, or `ground_antenna_id` on MCP tool `get_predictions` |
| `enum mcp-tools.json/get_predictions/inputSchema/properties/horizon_minutes 5` | 4.0.0 | `at` with `satellite_id`, `ground_station_id`, or `ground_antenna_id` on MCP tool `get_predictions` |
| `field mcp-tools.json/get_predictions/inputSchema/properties/as_of_utc` | 4.0.0 | nothing: historical as-of reads are not supported on MCP tool `get_predictions` |

The check sees tool inputs, not responses, so this change is noted here: MCP tool `get_topology` now returns GET /topology's `{config, state, declined}` object where it returned /v2/topology's bare list.
| `endpoint DELETE /topology/demo-fleet` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `endpoint GET /telemetry/pass-logs/demo-sample` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `endpoint POST /topology/demo-fleet` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `field mcp-tools.json/create_scenario/inputSchema/properties/demo` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `field mcp-tools.json/put_workflow/inputSchema/properties/demo` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `field mcp-tools.json/run_workflow/inputSchema/properties/definition/anyOf/0/properties/demo` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `field openapi.json/components/schemas/Scenario/properties/demo` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `field openapi.json/components/schemas/WorkflowDefinition/properties/demo` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/ground_stations/additionalProperties/properties/antennas/additionalProperties/properties/demo` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/demo` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `tool load_demo_fleet` | 3.0.0 | nothing: the demo fleet is gone; add satellites and stations from the asset catalog (`search_catalog`, `GET /assets/*`) |
| `field openapi.json/components/schemas/WhoAmI/properties/sftp_host` | 7.0.0 | nothing: SFTP intake is gone and the field is always null; upload over HTTPS with `PUT /telemetry/files/{source}/{name}` |
| `enum openapi.json/paths//predictions/get/parameters/19/schema "items"` | 5.0.0 | `format` moved to `parameters/17` after removing `link_ids` and `horizon_minutes` from `GET /predictions` |
| `enum openapi.json/paths//predictions/get/parameters/19/schema "records"` | 5.0.0 | `format` moved to `parameters/17` after removing `link_ids` and `horizon_minutes` from `GET /predictions` |
| `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "clear_sky"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "no_link"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "outage"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/conditions/anyOf/0 "rain"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "equipment"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "geometry"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "interference"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "none"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/limit/anyOf/0 "weather"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "aos"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "los"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "modcod_change"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "outage_end"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "outage_start"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "peak"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "rain_end"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "rain_start"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/points/items/properties/kind/anyOf/0 "step"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "elevation"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "interference"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "none"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause/anyOf/0 "rain"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/truncated/items/anyOf/0 "aos"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/truncated/items/anyOf/0 "los"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "elevation"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "interference"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "none"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `enum workflow-result.schema.json/properties/profile/properties/worst/properties/cause/anyOf/0 "rain"` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/aos` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/aos` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/clear_sky_margin_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/elevation_deg` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/margin_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/modcod` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/rain_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/rate_mbps` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/sinr_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/snr_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/aos/properties/t` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/los` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/clear_sky_margin_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/elevation_deg` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/margin_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/modcod` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/rain_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/rate_mbps` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/sinr_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/snr_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/los/properties/t` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/peak` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/clear_sky_margin_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/elevation_deg` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/margin_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/modcod` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/rain_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/rate_mbps` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/sinr_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/snr_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/at/properties/peak/properties/t` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/conditions` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/duration_s` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/limit` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/los` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/peak_at` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points/items/properties/clear_sky_margin_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points/items/properties/elevation_deg` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points/items/properties/kind` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points/items/properties/margin_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points/items/properties/modcod` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points/items/properties/rain_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points/items/properties/rate_mbps` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points/items/properties/sinr_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points/items/properties/snr_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/points/items/properties/t` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/required_snr_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/slices` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/cause` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/from` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/min_margin_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/slices/items/properties/to` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/truncated` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/usable_s` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/worst` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/worst/properties/at` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/worst/properties/cause` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field workflow-result.schema.json/properties/profile/properties/worst/properties/margin_db` | 6.0.0 | the same under `workflow-result.schema.json/properties/trace`: the pass profile is renamed the pass trace |
| `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod/allOf/0/if/properties/adaptive` | 7.0.0 | the same rule on the radio (`allOf/2` of a radio): a fixed MODCOD or standard `other` still states `required_es_n0_db`, unless its `modcods` is one entry stated as Eb/N0. The requirement is relaxed, so every document that validated before still validates |
| `field openapi.json/paths//topology/config/put/requestBody/content/application/json/schema/properties/satellites/additionalProperties/properties/radios/additionalProperties/properties/modcod/allOf/1/if/properties/standard` | 7.0.0 | the same rule on the radio (`allOf/2` of a radio): a fixed MODCOD or standard `other` still states `required_es_n0_db`, unless its `modcods` is one entry stated as Eb/N0. The requirement is relaxed, so every document that validated before still validates |
| `field workflow-result.schema.json/properties/trace/properties/required_snr_db` | 8.0.0 | `required_es_n0_db`, the same value: the Es/N0 the link closes above |
| `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/rain_db` | 8.0.0 | `weather_db`, the same value where the weather the SINR carries is known (it is left out on a measured step); `rain_fade_db` is the rain in it |
| `field workflow-result.schema.json/properties/trace/properties/at/properties/aos/properties/snr_db` | 8.0.0 | `clear_sky_es_n0_db`, the Es/N0 before weather (left out on a measured step, whose value `es_n0_db` holds); `es_n0_db` is the Es/N0 after weather and interference |
| `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/rain_db` | 8.0.0 | `weather_db`, the same value where the weather the SINR carries is known (it is left out on a measured step); `rain_fade_db` is the rain in it |
| `field workflow-result.schema.json/properties/trace/properties/at/properties/los/properties/snr_db` | 8.0.0 | `clear_sky_es_n0_db`, the Es/N0 before weather (left out on a measured step, whose value `es_n0_db` holds); `es_n0_db` is the Es/N0 after weather and interference |
| `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/rain_db` | 8.0.0 | `weather_db`, the same value where the weather the SINR carries is known (it is left out on a measured step); `rain_fade_db` is the rain in it |
| `field workflow-result.schema.json/properties/trace/properties/at/properties/peak/properties/snr_db` | 8.0.0 | `clear_sky_es_n0_db`, the Es/N0 before weather (left out on a measured step, whose value `es_n0_db` holds); `es_n0_db` is the Es/N0 after weather and interference |
| `field workflow-result.schema.json/properties/trace/properties/points/items/properties/rain_db` | 8.0.0 | `weather_db`, the same value where the weather the SINR carries is known (it is left out on a measured step); `rain_fade_db` is the rain in it |
| `field workflow-result.schema.json/properties/trace/properties/points/items/properties/snr_db` | 8.0.0 | `clear_sky_es_n0_db`, the Es/N0 before weather (left out on a measured step, whose value `es_n0_db` holds); `es_n0_db` is the Es/N0 after weather and interference |

In 5.0.0, `GET /predictions` removes the `link_ids` and `horizon_minutes` query parameters; use `at` with `satellite_id`, `ground_station_id`, or `ground_antenna_id` instead.

In 6.0.0, a priced pass's `profile` is `trace`, the same object under a new name, so it is not read as a MODCOD or modem profile. The workflow input's `profile: "sampled" | "full"` is `trace: "key_moments" | "every_step"` (the input's params are not in openapi.json, so the check does not list it).

In 8.0.0, a priced pass's `trace.conditions`, `trace.worst.cause` and `trace.slices[].cause` take the values of `conditions_detail` and `cause_detail`, which add `ionosphere`: a pass whose ionospheric scintillation fades a step by 0.5 dB or more, which `conditions` reads as `clear_sky` and `cause` as `none` or `elevation` until then. Read the `_detail` fields now for the ionosphere; the closed sets stay as they are until 8.0.0 (the check sees fields, not values, so it does not list this).
