"""MINOR-3 reviewer probe: same instance, exactly one call to the injected boundary, no later boundary reached."""
import sys, json
sys.path[:0] = ["/tmp/run/src", "/tmp/run/tests", "/tmp/nat/site"]
import test_receptor_parsing as T
import molecular.receptor_materialization as rm, molecular.receptor_parsing as rp
B = T._INTERRUPTION_BOUNDARIES
out = []
for exc in (KeyboardInterrupt, SystemExit):
    for b in B:
        calls = {x: 0 for x in B}
        saved = {}
        rp._ensure_gemmi_imported()
        def owner(x): return (rp.gemmi.cif, "read_string") if x == "gemmi.cif.read_string" else ((rm, x) if x in ("build_materialization_plan","resolve_connection_decisions","compute_category_decisions") else (rp, x))
        inj = exc(7) if exc is SystemExit else exc()
        for x in B:
            o, n = owner(x); saved[x] = getattr(o, n)
            def wrap(*a, _x=x, _f=saved[x], **k):
                calls[_x] += 1
                if _x == b: raise inj
                return _f(*a, **k)
            setattr(o, n, wrap)
        try:
            rp.materialize_receptor_cif021(source_context=T._cp2_source_context(), resolved_selection=T._cp2_resolution(), unaddressed_components="preserve", raw_bytes=T._MINIMAL_CIF.encode())
            res = "NO_RAISE"
        except BaseException as e:
            res = "SAME" if e is inj else f"OTHER:{type(e).__name__}"
        finally:
            for x in B:
                o, n = owner(x); setattr(o, n, saved[x])
        idx = B.index(b)
        later = {x: calls[x] for x in B[idx+1:] if calls[x]}
        out.append({"exc": exc.__name__, "boundary": b, "result": res, "injected_calls": calls[b], "later_boundaries_called": later})
for o in out: print(json.dumps(o))
json.dump(out, open("/tmp/ev/probe_interrupt.json", "w"), indent=1)
