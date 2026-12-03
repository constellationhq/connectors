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
| `enum openapi.json/paths//predictions/get/parameters/19/schema "items"` | 5.0.0 | `format` moved to `parameters/17` after removing `link_ids` and `horizon_minutes` from `GET /predictions` |
| `enum openapi.json/paths//predictions/get/parameters/19/schema "records"` | 5.0.0 | `format` moved to `parameters/17` after removing `link_ids` and `horizon_minutes` from `GET /predictions` |

In 5.0.0, `GET /predictions` removes the `link_ids` and `horizon_minutes` query parameters; use `at` with `satellite_id`, `ground_station_id`, or `ground_antenna_id` instead.
