"""Reviewer-owned native probe harness (021 CP2 focal review, 2026-11-29).

Imports the repository's own test helpers (read-only, from an external
git-archive copy of 2410e122) only to build a real SourceContext over the
mutated RAW bytes, then calls the real public adapter
`materialize_receptor_cif021` with real Gemmi 0.7.5. No production code is
patched here.
"""
import hashlib, sys, json, traceback
sys.path[:0] = ["/tmp/run/src", "/tmp/run/tests", "/tmp/nat/site"]
import gemmi  # noqa: E402
import test_receptor_parsing as T  # noqa: E402
from molecular.receptor_parsing import materialize_receptor_cif021  # noqa: E402
from molecular import receptor_materialization as rm  # noqa: E402

BASE = T._MINIMAL_CIF
RESULTS = []


def run_text(text, *, resolution=None, unaddressed="preserve"):
    raw = text.encode("utf-8")
    ctx = T._cp2_source_context().model_copy(update={
        "raw_sha256": hashlib.sha256(raw).hexdigest(), "raw_size_bytes": len(raw)})
    return materialize_receptor_cif021(
        source_context=ctx, resolved_selection=resolution or T._cp2_resolution(),
        unaddressed_components=unaddressed, raw_bytes=raw)


def outcome(fn):
    try:
        r = fn()
        return {"outcome": "ACCEPTED", "plan_key": r.plan.plan_key, "_result": r}
    except BaseException as e:  # probe only; KI/SystemExit not expected here
        d = {"outcome": "REFUSED", "class": type(e).__name__, "code": getattr(e, "code", None),
             "phase": getattr(e, "phase", None),
             "cause": type(e.__cause__).__name__ if e.__cause__ else None, "msg": str(e)[:160]}
        return d


def record(probe_id, finding, expect, fn, check=None):
    o = outcome(fn)
    r = o.pop("_result", None)
    extra = check(r) if (check and r is not None) else None
    if extra is not None:
        o["observed"] = extra
    o.update(id=probe_id, finding=finding, expected=expect)
    RESULTS.append(o)
    print(json.dumps(o, ensure_ascii=False, default=str))
    return r


def dump(path):
    json.dump({"gemmi": gemmi.__version__, "python": sys.version.split()[0], "results": RESULTS},
              open(path, "w"), indent=1, ensure_ascii=False, default=str)
