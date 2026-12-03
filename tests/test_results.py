"""The workflow results protocol every bridge here shares (constellation_space.results)."""

import io
import json
import threading
import urllib.error
from datetime import UTC, datetime, timezone
from email.message import Message
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import api
import pytest
from constellation_space import results


def test_the_bridges_read_the_item_shape_the_api_publishes():
    assert results.SCHEMA == api.SCHEMA_VERSION


def test_a_paged_run_is_joined_whole_before_it_is_applied():
    """The API pages a large run for a bridge that asks; the bridge fetches every page and joins
    each resource's records before applying, so it never takes a part for the whole run."""
    resource = {"attributes": [{"key": "constellation.connection", "value": {"stringValue": "x"}}]}
    other = {"attributes": [{"key": "constellation.connection", "value": {"stringValue": "y"}}]}

    def logs(res, *ns):
        return {
            "resource": res,
            "scopeLogs": [{"scope": {"name": "s"}, "logRecords": [{"n": n} for n in ns]}],
        }

    pages = {
        1: {"cursor": "c#r", "otlp": {"resourceLogs": [logs(resource, 3, 4)]}, "next_page": 2},
        2: {"cursor": "c#r", "otlp": {"resourceLogs": [logs(resource, 5), logs(other, 6)]}},
    }
    asked = []

    def fetch(cursor, page):
        asked.append((cursor, page))
        return pages[page]

    first = {"cursor": "c#r", "otlp": {"resourceLogs": [logs(resource, 1, 2)]}, "next_page": 1}
    joined = results.whole(first, fetch)
    assert asked == [("c#r", 1), ("c#r", 2)] and "next_page" not in joined
    assert [
        [r["n"] for r in rl["scopeLogs"][0]["logRecords"]] for rl in joined["otlp"]["resourceLogs"]
    ] == [
        [1, 2, 3, 4, 5],
        [6],
    ]


PLAN = json.dumps(
    {"detail": {"error": "plan_required", "plan": "enterprise", "feature": "output:lattice"}}
).encode()


def test_a_plan_refusal_says_what_the_plan_lacks_and_where_to_upgrade():
    why = results.refusal(403, PLAN)
    assert why and "plan does not include output:lattice" in why
    assert "the enterprise plan" in why and "https://platform.constellation.space/billing" in why


@pytest.mark.parametrize(
    "status, body, says",
    [
        (401, b"", "HTTP 401"),
        (403, b'{"detail": {"error": "insufficient_scope", "required": "x:read"}}', "lacks x:read"),
        (403, b'{"detail": {"error": "live_key_required"}}', "test key"),
        (403, b"<html>Forbidden</html>", "HTTP 403"),
    ],
)
def test_a_refused_key_says_how_to_get_one_that_works(status, body, says):
    why = results.refusal(status, body, needs="a:read and b:read")
    assert (
        why
        and says in why
        and "a key with a:read and b:read" in why
        and "https://platform.constellation.space/keys" in why
    )


@pytest.mark.parametrize(
    "api, keys",
    [
        ("https://api.constellation.space", "https://platform.constellation.space/keys"),
        ("https://dev.api.constellation.space/", "https://dev-platform.constellation.space/keys"),
        (
            "https://stage.api.constellation.space",
            "https://stage-platform.constellation.space/keys",
        ),
        (
            "https://s-omeed.api.constellation.space",
            "https://platform.s-omeed.constellation.space/keys",
        ),
        ("http://127.0.0.1:7070", "https://platform.constellation.space/keys"),
    ],
)
def test_a_refusal_links_the_keys_page_of_the_api_the_bridge_uses(monkeypatch, api, keys):
    assert keys in results.refusal(401, b"", api_url=api)
    monkeypatch.setenv("CONSTELLATION_API_URL", api)
    assert keys in results.refusal(401, b"")
    billing = keys.replace("/keys", "/billing")
    assert billing in results.refusal(403, PLAN)


@pytest.mark.parametrize("status", [400, 404, 429, 500, 503])
def test_only_401_and_403_are_refusals(status):
    assert results.refusal(status, PLAN) is None


SWAP_ACTION = {"verb": "swap", "from": "p1", "to": "p2", "deadline": "2030-01-01T00:00:00+00:00"}


@pytest.mark.parametrize(
    ("facets", "state"),
    [
        ({}, None),
        ({"action": {**SWAP_ACTION, "mode": "suggest"}}, "advice"),
        ({"action": {**SWAP_ACTION, "mode": "approve"}, "action_status": "approved"}, "approved"),
        ({"action_status": "pending"}, "pending"),
        ({"action_status": "rejected"}, "rejected"),
        # A status this bridge does not know is held, never a plain forecast.
        ({"action_status": "expired"}, "pending"),
        # Approved with nothing to carry out: held, never a plain forecast.
        ({"action_status": "approved"}, "pending"),
    ],
)
def test_an_items_action_state_says_whether_it_is_advice_an_instruction_or_held(facets, state):
    item = {"entity": {"type": "pass", "id": "p1"}, "target_at": "2030-01-01T01:00:00+00:00"}
    assert results.action_state({**item, **facets}) == state


def approved(to: str = "q", decision: str | None = "d1", year: int = 2099) -> dict:
    """An approved swap of pass p to `to`, whose pass ends at 01:00 on New Year's Day `year`."""
    item = {
        "entity": {"type": "pass", "id": "p"},
        "target_at": f"{year}-01-01T00:00:00+00:00",
        "until": f"{year}-01-01T01:00:00+00:00",
        "action": {
            "verb": "swap",
            "mode": "approve",
            "to": to,
            "deadline": f"{year - 1}-12-31T23:00:00+00:00",
        },
        "action_status": "approved",
    }
    if decision:
        item["decision_id"] = decision
    return item


def test_a_standing_approval_is_remembered_by_its_decision_and_a_new_decision_is_not(tmp_path):
    acted = results.Acted(str(tmp_path / "acted"))
    acted.add(approved(decision="d1"))
    assert approved(decision="d1") in acted
    assert approved(decision="d2") not in acted


def test_without_a_decision_id_an_action_is_remembered_by_its_content(tmp_path):
    acted = results.Acted(str(tmp_path / "acted"))
    acted.add(approved(decision=None))
    assert approved(decision=None) in acted
    assert approved(to="r", decision=None) not in acted
    assert results.action_key(approved(decision=None)) == "p|swap|q"


def test_what_was_acted_on_survives_a_restart_with_when_it_may_be_forgotten(tmp_path):
    path = str(tmp_path / "acted")
    results.Acted(path).add(approved(decision="d1"))
    assert approved(decision="d1") in results.Acted(path)
    assert (tmp_path / "acted").read_text() == "d1\t2099-01-08T01:00:00+00:00\n"


def test_a_key_is_forgotten_a_week_after_its_action_is_over_and_a_live_one_is_kept(
    tmp_path, monkeypatch
):
    path = str(tmp_path / "acted")
    acted = results.Acted(path)
    acted.add(approved(decision="old", year=2030))
    acted.add(approved(decision="live"))
    monkeypatch.setattr(results, "now", lambda: results.parse_time("2030-01-08T00:59:00Z"))
    assert approved(decision="old") in results.Acted(path)
    monkeypatch.setattr(results, "now", lambda: results.parse_time("2030-01-08T01:01:00Z"))
    restarted = results.Acted(path)
    assert approved(decision="old") not in restarted and approved(decision="live") in restarted
    assert (tmp_path / "acted").read_text() == "live\t2099-01-08T01:00:00+00:00\n"


def test_the_latest_of_the_pass_end_and_the_decide_by_time_sets_when_a_key_is_forgotten():
    late_deadline = {
        **approved(),
        "action": {**approved()["action"], "deadline": "2099-02-01T00:00:00Z"},
    }
    assert results.acted_until(late_deadline) == "2099-02-08T00:00:00+00:00"
    assert results.acted_until({"entity": {"id": "p"}, "target_at": "soon"}) == ""


def test_expected_gb_needs_every_quantile_and_falls_back_to_the_value():
    full = {"p10": 2.0, "p50": 10, "p90": 11.0}
    assert results.expected_gb({"explain": {"expected_gb": {"value": full}}}) == full
    assert results.expected_gb({"explain": {"expected_gb": {"value": {"p10": 2.0}}}}) is None
    assert results.expected_gb({"explain": {"gb": {"value": full}}, "value": full}) == full
    assert results.expected_gb({"value": {**full, "p90": "11"}}) is None


def test_a_bridge_that_carries_out_approvals_each_run_counts_each_decision_once(monkeypatch):
    monkeypatch.setattr(results, "now", lambda: datetime(2098, 6, 1, tzinfo=timezone.utc))
    acted: dict[str, str] = {}
    assert results.first_acted([approved(decision="d1")], acted) == 1
    assert results.first_acted([approved(decision="d1")], acted) == 0
    assert results.first_acted([approved(decision="d2")], acted) == 1
    # Past its decide-by time an approval is closed, never carried out.
    assert results.first_acted([approved(decision="d3", year=2030)], acted) == 0
    # A key whose action is long over is dropped.
    acted["old"] = "2030-01-01T00:00:00+00:00"
    results.first_acted([], acted)
    assert sorted(acted) == ["d1", "d2", "d3"]


def test_each_approval_is_reported_acted_once_and_one_past_its_deadline_refused_once(monkeypatch):
    monkeypatch.setattr(results, "now", lambda: datetime(2098, 6, 1, tzinfo=timezone.utc))
    acted: dict[str, str] = {}
    open_, late = approved(decision="d1"), approved(decision="d2", year=2030)
    # An API from before outcomes sends no action_id: nothing it could match is reported.
    old = approved(decision="d3")
    for item in (open_, late):
        item["action_id"] = f"a-{item['decision_id']}"
    said: list[dict] = []
    assert results.first_acted([open_, late, old], acted, said, "shown") == 2
    assert results.first_acted([open_, late, old], acted, said, "shown") == 0
    assert said == [
        {"action_id": "a-d1", "decision_id": "d1", "outcome": "acted", "reason": "shown"},
        {
            "action_id": "a-d2",
            "decision_id": "d2",
            "outcome": "refused",
            "reason": "it arrived after its decide-by time, 2029-12-31 23:00Z",
        },
    ]


def _calls(*failures: int):
    """A Constellation call that fails with each of `failures` in turn, then answers; it records
    every body it was sent."""
    sent: list[dict] = []
    left = list(failures)

    def call(method, path, body=None):
        sent.append(body)
        if left:
            raise urllib.error.HTTPError(path, left.pop(0), "", Message(), io.BytesIO(b"{}"))

    return call, sent


OUTCOME = {"action_id": "a1", "decision_id": "d1", "outcome": "acted", "reason": ""}


def test_a_report_carries_the_outcomes_and_none_when_there_are_none():
    call, sent = _calls()
    results.report(call, "c", "x#run_1", {"events": 1}, "t", [OUTCOME])
    results.report(call, "c", "x#run_1", {"events": 1}, "t", [])
    assert sent[0]["actions"] == [OUTCOME] and "actions" not in sent[1]


@pytest.mark.parametrize("status", [409, 422])
def test_an_api_that_refuses_the_outcomes_still_gets_the_delivery(status):
    # 422: an API from before outcomes forbids the field. 409: the decision moved on.
    call, sent = _calls(status)
    logged: list[str] = []
    results.report(call, "c", "x#run_1", {"events": 1}, "t", [OUTCOME], logged.append)
    assert [("actions" in b) for b in sent] == [True, False]
    assert f"HTTP {status}" in logged[0]


def test_any_other_refusal_of_a_report_with_outcomes_is_raised():
    call, sent = _calls(500)
    with pytest.raises(urllib.error.HTTPError):
        results.report(call, "c", "x#run_1", {}, "t", [OUTCOME])
    assert len(sent) == 1


SWAP_ADVICE = {
    "entity": {"type": "pass", "id": "p"},
    "target_at": "2026-01-16T01:00:00+00:00",
    "value": {"p10": 0.6, "p50": 0.6, "p90": 0.6},
    "action": {
        "verb": "swap",
        "to_antenna_id": "ant-2",
        "to_at": "2026-01-16T01:30:00Z",
        "to_until": "2026-01-16T01:35:00Z",
        "to_gb": 2.0,
        "gain_gb": 2.0,
        "gain_gb_p10": 9.9,
        "action": "add",
        "reason": "adds_capacity",
        "deadline": "2026-01-16T00:45:00+00:00",
    },
    "note": "Rain costs 60% of its dry 1.5 GB. Advice: add a backup pass on ant-2 ...",
}


def test_a_swap_reads_as_advice_to_add_a_backup_with_its_gain_never_a_cancel():
    assert results.advice(SWAP_ADVICE) == (
        "Add a backup pass on ant-2 at 2026-01-16 01:30Z to 01:35Z (2.0 GB) and keep this one,"
        " +2.0 GB: it adds capacity; decide by 2026-01-16 00:45Z"
    )
    moved = {**SWAP_ADVICE["action"], "action": "move", "reason": "overlap", "gain_gb": 1.4}
    assert results.advice({**SWAP_ADVICE, "action": moved}) == (
        "Move to the backup on ant-2 at 2026-01-16 01:30Z to 01:35Z (2.0 GB) instead of this"
        " one, +1.4 GB: both passes use one radio at once; decide by 2026-01-16 00:45Z"
    )
    for reason in results.REASONS.values():
        assert "cancel" not in reason


def test_an_older_swap_reads_as_advice_with_no_gain_rather_than_the_p10_one():
    # Before gain_gb an API sent gain_gb_p10 alone: the original's p10 taken off, wrongly.
    old = {k: v for k, v in SWAP_ADVICE["action"].items() if k not in ("gain_gb", "action", "reason", "to_until", "to_gb")}
    assert results.advice({"action": old}) == (
        "Add a backup pass on ant-2 at 2026-01-16 01:30Z and keep this one; decide by 2026-01-16 00:45Z"
    )
    assert results.advice({"action": {"verb": "swap"}}) == "No backup pass in the window"


def test_the_loss_is_the_notes_own_sentence_else_the_p50_never_the_p10():
    assert results.loss(SWAP_ADVICE) == "Rain costs 60% of its dry 1.5 GB"
    assert results.loss({**SWAP_ADVICE, "note": "Waiting for approval"}) == "0.6 GB expected in the rain"


def _feed(*connections: str | None) -> list[dict]:
    """A feed with one run per connection in turn; None is a run with nothing for this one."""
    entries = []
    for n, connection in enumerate(connections, 1):
        otlp = api.to_otlp("t", [], datetime.now(UTC), {"workflow": "w", "run_id": f"run_{n}"})
        entries.append(
            {"cursor": f"c{n:03d}#run_{n}", "otlp": otlp if connection else {"resourceLogs": []}}
        )
    return entries


class OlderApi(api.ResultsApi):
    """An API before contract 1.5.0: it ignores from=latest and serves a page."""

    def call(self, method, path, body=None):
        return super().call(method, path.replace("from=latest&", ""), body)


@pytest.mark.parametrize(
    "connections",
    [(), ("me",), ("me", None), ("me", "me", None, None), (None, None), ("me",) * 45],
)
def test_a_first_start_asks_the_api_once_where_to_read_from(connections):
    """The head lookup reads no run: one request, never a walk of the feed."""
    head = api.ResultsApi(_feed(*connections))
    assert results.start_cursor(head.call, "me") == api.start(head.entries)
    ((_, _, query),) = head.calls
    assert query["from"] == "latest" and query["consumer"] == "me"


def test_a_first_start_fails_plainly_against_an_api_that_ignores_from_latest():
    """An API before contract 1.5.0 serves the feed's first page instead: the bridge says so and
    reads nothing, rather than walking a week of the feed."""
    older = OlderApi(_feed("me", "me"))
    with pytest.raises(RuntimeError, match=r"from=latest.*contract 1\.5\.0 or later"):
        results.start_cursor(older.call, "me")
    assert len(older.calls) == 1


def test_the_stub_bounds_a_page_by_bytes_as_the_api_does():
    """A page stops at the byte cap, always with one entry, one over the cap alone and marked."""
    feed = _feed("me", "me", "me")
    size = len(json.dumps(api.ResultsApi(feed)._page(feed[0], 0), separators=(",", ":")))
    page = api.ResultsApi(feed, page_bytes=2 * size).call("GET", "/predictions/feed?after=")
    assert [e["cursor"] for e in page["entries"]] == [e["cursor"] for e in feed[:2]]
    (only,) = api.ResultsApi(feed, page_bytes=10).call("GET", "/predictions/feed")["entries"]
    assert only["oversized"] is True and only["cursor"] == feed[0]["cursor"]


def serve(answer):
    """A local server whose `answer(handler)` answers each GET; returns its URL and the request
    headers it got."""
    got: list[dict[str, str]] = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            got.append(dict(self.headers))
            answer(self)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_address[1]}", got, server


def test_a_redirect_never_takes_the_api_key_elsewhere_and_other_calls_still_follow_one():
    def ok(h):
        h.send_response(200)
        h.end_headers()
        h.wfile.write(b'{"ok": true}')

    there, reached, s1 = serve(ok)

    def moved(h):
        h.send_response(302)
        h.send_header("Location", f"{there}/x")
        h.end_headers()

    here, _, s2 = serve(moved)
    try:
        with pytest.raises(urllib.error.HTTPError) as refused:
            results.http("GET", f"{here}/predictions/feed", headers={"X-API-Key": "secret"})
        assert refused.value.code == 302 and reached == []
        # A call without the key (a Yamcs or Lattice call of the bridges) follows it as before.
        assert results.http("GET", f"{here}/api") == {"ok": True}
        assert len(reached) == 1
    finally:
        s1.shutdown()
        s2.shutdown()


def test_a_runs_totals_are_read_as_the_api_serves_them_and_none_when_it_serves_none():
    """Bridges show the API's totals, never their own sums: overlapping passes of one radio or
    antenna count once only there. A run from before the API served them has none."""
    totals = {"overall": {"gb": 12.5}}
    asked: list[str] = []

    def call(method, path):
        asked.append(path)
        return {"items": [], "totals": totals}

    assert results.run_totals(call, "run_1", print) == totals
    assert asked == ["/predictions?run_id=run_1&page_records=1"]
    assert results.run_totals(lambda m, p: {"items": []}, "run_1", print) is None
    assert results.run_totals(call, None, print) is None


def test_a_failed_totals_read_is_logged_and_shows_nothing():
    said: list[str] = []

    def down(method, path):
        raise OSError("unreachable")

    assert results.run_totals(down, "run_1", said.append) is None
    assert said == ["could not read the totals of run run_1 (OSError: unreachable): showing none"]


# --- contract-minimum (SLA) alerts ------------------------------------------------------------


def test_sla_alerts_are_read_for_this_connection_only_and_never_taken_for_a_run():
    otlp = api.sla_otlp([api.sla_alert()], "yamcs-bridge")
    otlp["resourceLogs"] += api.sla_otlp([api.sla_alert("minimum_missed")], "other")["resourceLogs"]
    said = []
    (alert,) = results.sla_alerts(otlp, "yamcs-bridge", said.append)
    # As every item body: a null field is left out.
    assert alert == {k: v for k, v in api.sla_alert().items() if v is not None}
    # Not a run: unpack leaves it alone, and says nothing of a shape it does not read.
    assert results.unpack(otlp, "yamcs-bridge", said.append) == [] and said == []


def test_an_sla_alert_in_another_shape_or_without_a_key_or_known_kind_is_skipped_and_said():
    alerts = [
        api.sla_alert(schema="constellation.sla_alert/v2"),
        api.sla_alert(key=None),
        api.sla_alert(kind="minimum_exceeded"),
        api.sla_alert("minimum_missed"),
    ]
    said = []
    found = results.sla_alerts(api.sla_otlp(alerts, "c"), "c", said.append)
    assert [a["kind"] for a in found] == ["minimum_missed"] and len(said) == 3
    assert "constellation.sla_alert/v2" in said[0] and "minimum_exceeded" in said[2]


def test_an_sla_alert_with_only_its_key_and_kind_reads_with_nothing_else_made_up():
    bare = {"key": "k", "kind": "minimum_missed"}
    values = results.sla_values(bare)
    assert values["kind"] == "minimum_missed" and values["key"] == "k"
    assert all(values[k] is None for k in ("target", "forecast", "shortfall", "satellite", "period"))
    assert results.sla_level(bare) == "CRITICAL"
    assert results.sla_text(bare) == "a satellite: contract minimum missed"
    assert results.sla_values({**bare, "scope": "x", "period": [1], "target": "100"})["target"] is None


def test_an_sla_alerts_numbers_are_the_apis_never_recomputed():
    values = results.sla_values(api.sla_alert())
    assert (values["target"], values["forecast"], values["shortfall"]) == (100.0, 80.5, 19.5)
    assert values["delivered"] is None and values["evidence"] == "pass_a, pass_b"
    assert results.sla_text(api.sla_alert()) == (
        "Sat One X-band: forecast 19.5 GB short of its weekly minimum. Forecast 80.5 GB against a"
        " minimum of 100 GB for the period from 2026-11-02 00:00Z."
    )


def test_sla_levels_are_warning_at_risk_critical_missed_and_info_cleared():
    assert results.sla_level(api.sla_alert()) == "WARNING"
    assert results.sla_level(api.sla_alert("minimum_missed")) == "CRITICAL"
    assert results.sla_level(api.sla_alert(cleared=True)) == "INFO"


def test_each_alert_key_fires_once_and_is_forgotten_a_week_after_its_period(monkeypatch):
    monkeypatch.setattr(results, "now", lambda: datetime(2026, 11, 5, tzinfo=UTC))
    at_risk, missed = api.sla_alert(), api.sla_alert("minimum_missed")
    fired: dict[str, str] = {}
    assert results.unfired([at_risk, at_risk, missed], fired) == [at_risk, missed]
    fired[at_risk["key"]] = results.fired_until(at_risk)
    assert fired[at_risk["key"]] == "2026-11-16T00:00:00+00:00"
    assert results.unfired([at_risk, missed], fired) == [missed]
    # A re-fire of the same period (another run) is another key, so it fires.
    again = api.sla_alert(key=at_risk["key"].replace("run_1", "run_2"))
    assert results.unfired([again], fired) == [again]
    monkeypatch.setattr(results, "now", lambda: datetime(2026, 11, 17, tzinfo=UTC))
    assert results.unfired([], fired) == [] and fired == {}


def test_a_pass_trace_is_read_as_sent_and_a_missing_or_odd_field_is_none():
    assert results.trace_summary({}) is None
    assert results.trace_summary({"trace": api.pass_trace(truncated=["aos", "los"])}) == {
        "usable_s": 540.0,
        "duration_s": 600.0,
        "conditions": "rain",
        "limit": "weather",
        "worst_margin_db": -1.25,
        "worst_cause": "rain",
        "worst_at": "2026-11-05T10:05:00+00:00",
        "truncated": "aos, los",
    }
    odd = results.trace_summary({"trace": {"usable_s": True, "worst": "low", "limit": 3}})
    assert odd is not None and set(odd.values()) == {None}


def test_a_pass_trace_sent_as_profile_before_the_rename_reads_the_same():
    sent = api.pass_trace()
    assert results.trace_summary({"profile": sent}) == results.trace_summary({"trace": sent})
    assert results.trace_summary({"trace": sent, "profile": {}})["usable_s"] == 540.0
