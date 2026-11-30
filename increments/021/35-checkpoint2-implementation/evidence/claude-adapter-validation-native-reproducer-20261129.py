"""R-EMPTY native reproducer: real public materialize_receptor_cif021, real Gemmi."""
import sys, json, subprocess
sys.path.insert(0, "tests")
import test_receptor_parsing as t
from pydantic import ValidationError
from molecular.receptor_materialization import MaterializationExecutionError

A1 = "ATOM 1 C CA . ALA A E1 1 A 1 ? 1"
cases = {
    "label_comp_id_single_quoted_empty": "ATOM 1 C CA . '' A E1 1 A 1 ? 1",
    "label_comp_id_double_quoted_empty": 'ATOM 1 C CA . "" A E1 1 A 1 ? 1',
    "label_asym_id_single_quoted_empty": "ATOM 1 C CA . ALA '' E1 1 A 1 ? 1",
    "auth_asym_id_single_quoted_empty": "ATOM 1 C CA . ALA A E1 1 '' 1 ? 1",
    "label_atom_id_single_quoted_empty": "ATOM 1 C '' . ALA A E1 1 A 1 ? 1",
    "control_valid_baseline": A1,
}
out = {"code_head": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()}
for name, row in cases.items():
    text = t._fr_sub(A1, row)
    try:
        r = t._materialize_mutated_minimal_cif(text)
        out[name] = {"outcome": "ACCEPTED", "plan_key": r.plan.plan_key}
    except MaterializationExecutionError as e:
        chain = []
        c = e
        while c is not None:
            chain.append(type(c).__module__ + "." + type(c).__qualname__)
            c = c.__cause__
        out[name] = {"outcome": "TYPED", "code": e.code, "phase": e.phase, "message": str(e), "cause_chain": chain}
    except ValidationError as e:
        out[name] = {"outcome": "UNTYPED_ESCAPE", "type": type(e).__module__ + "." + type(e).__qualname__,
                     "has_code": hasattr(e, "code"), "has_phase": hasattr(e, "phase"),
                     "fields": [".".join(map(str, x["loc"])) for x in e.errors()], "error_count": e.error_count()}
print(json.dumps(out, indent=2))
