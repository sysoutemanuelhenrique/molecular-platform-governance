"""Consolidated CP2 focal review (2026-12-08): new native probes on immutable 856bcc5 (/tmp/h).
FR-01 limits, FR-02/R-EMPTY narrowness and cause chain, FR-05 contexts, FR-06 native audit identity."""
import sys, json, hashlib, re
sys.path.insert(0, "/tmp/probes2")
from harness import BASE, T, run_text, record, dump, RESULTS  # noqa: E402
import molecular.receptor_materialization as rm  # noqa: E402
import molecular.receptor_parsing as rp  # noqa: E402
import pydantic  # noqa: E402

ns = {}
exec(open("/tmp/probes2/probes_more.py").read().split("# ---- MINOR-5")[0].replace("record(", "(lambda *a, **k: None)("), ns)
branched_text, LIST_OK, LINK_OK, SCH_OK, br_check = (ns[k] for k in ("branched_text", "LIST_OK", "LINK_OK", "SCH_OK", "br_check"))
B_ATOM = ns["B_ATOM"]


def H(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def chain(e):
    out, c = [], e
    while c is not None:
        out.append(type(c).__module__ + "." + type(c).__name__)
        c = c.__cause__
    return out


def rec_chain(pid, finding, exp, fn):
    try:
        fn(); o = {"outcome": "ACCEPTED"}
    except BaseException as e:  # probe
        o = {"outcome": "REFUSED", "class": type(e).__name__, "code": getattr(e, "code", None),
             "phase": getattr(e, "phase", None), "cause_chain": chain(e), "msg": str(e)[:200], "msg_len": len(str(e))}
    o.update(id=pid, finding=finding, expected=exp)
    RESULTS.append(o); print(json.dumps(o, ensure_ascii=False))


# ---------------- FR-01 limits ----------------
SWAP_LIST = "E3 1 BMA\nE3 2 NAG"
SWAP_LINK = "1 E3 2 NAG C1 O1 1 BMA O4 HO4"
record("FR01-list-swapped-scheme-absent", "FR-01", "REFUSED? (branch_list present, scheme absent: mapping cannot be proved)",
       lambda: run_text(branched_text(SWAP_LIST, SWAP_LINK, None)), check=br_check)
record("FR01-list-ok-scheme-absent", "FR-01", "observation (coherent list, no scheme)",
       lambda: run_text(branched_text(LIST_OK, LINK_OK, None)), check=br_check)


def no_branch_categories():
    t = branched_text(LIST_OK, None, None)
    t = re.sub(r"loop_\n_pdbx_entity_branch_list\.[^#]*#\n?", "", t)
    t = re.sub(r"loop_\n_pdbx_entity_branch\.entity_id[^#]*#\n?", "", t)
    assert "_pdbx_entity_branch" not in t
    return run_text(t)


record("FR01-no-branch-categories", "FR-01", "observation (nothing declared to contradict)", no_branch_categories, check=br_check)
record("FR01-scheme-other-asym-only", "FR-01", "REFUSED (retained atom has no scheme row)",
       lambda: run_text(branched_text(LIST_OK, LINK_OK, "D E3 NAG 1 D NAG 1 1\nD E3 BMA 2 D BMA 2 2")), check=br_check)
record("FR01-valid-pdb_seq-differs-auth_seq_num", "FR-01", "ACCEPTED (auth_seq_num not aliased; pdb_seq_num matches)",
       lambda: run_text(branched_text(LIST_OK, LINK_OK, "C E3 NAG 1 C NAG 1 901\nC E3 BMA 2 C BMA 2 902")), check=br_check)
# branched entity NOT retained (chain C removed): contradictory scheme vs atoms is irrelevant to retained M


# ---------------- FR-02 / R-EMPTY ----------------
WAT = "HETATM 10 O O . HOH W E4 . W {s} ? 1 5.000 5.000 5.000 1.00 20.00"


def water(seq_tok, auth_tok):
    t = BASE.replace("E2 polymer", "E2 polymer\nE4 water").replace("A E1\nB E2", "A E1\nB E2\nW E4")
    t = t.replace("MET 'L-peptide linking'", "MET 'L-peptide linking'\nHOH non-polymer")
    row = f"HETATM 10 O O . HOH W E4 {seq_tok} W {auth_tok} ? 1 5.000 5.000 5.000 1.00 20.00"
    return t.replace(B_ATOM, B_ATOM + "\n" + row)


rec_chain("FR02-no-label-no-auth", "FR-02", "INVALID_CIF/plan Execution<-Adapter", lambda: run_text(water(".", "?")))
rec_chain("FR02-quoted-q-label", "FR-02", "ACCEPTED ('?' is a real string token)", lambda: run_text(water("'?'", "?")))
rec_chain("FR02-quoted-dot-auth", "FR-02", "ACCEPTED", lambda: run_text(water(".", "'.'")))
rec_chain("FR02-auth-only", "FR-02", "ACCEPTED", lambda: run_text(water(".", "52")))

A4 = "ATOM 4 N N  . ALA A E1 1 A 1 ? 1"
assert A4 in BASE
for pid, old, new in [
    ("REMPTY-label_comp-single", "ALA A E1 1 A 1", "'' A E1 1 A 1"),
    ("REMPTY-label_comp-double", "ALA A E1 1 A 1", '"" A E1 1 A 1'),
    ("REMPTY-label_asym", "ALA A E1 1 A 1", "ALA '' E1 1 A 1"),
    ("REMPTY-auth_asym", "ALA A E1 1 A 1", "ALA A E1 1 '' 1"),
    ("REMPTY-label_atom_id", "ATOM 4 N N  . ALA", "ATOM 4 N ''  . ALA"),
    ("REMPTY-altloc", "ATOM 4 N N  . ALA", "ATOM 4 N N  '' ALA"),
    ("REMPTY-atom_id", "ATOM 4 N N  . ALA", "ATOM '' N N  . ALA"),
    ("REMPTY-entity_id", "ALA A E1 1 A 1", "ALA A '' 1 A 1"),
    ("REMPTY-auth_seq", "ALA A E1 1 A 1 ?", "ALA A E1 1 A '' ?"),
    ("REMPTY-ins_code", "ALA A E1 1 A 1 ?", "ALA A E1 1 A 1 ''"),
    ("REMPTY-ctl-quoted-nonempty-comp", "ALA A E1 1 A 1", "'ALA' A E1 1 A 1"),
]:
    rec_chain(pid, "R-EMPTY", "INVALID_CIF/plan with Execution->Adapter->ValidationError, bounded msg (or ACCEPTED for ctl)",
              lambda o=old, n=new: run_text(BASE.replace(A4, A4.replace(o, n, 1), 1) if o in A4 else BASE.replace(o, n, 1)))

# quoted empty elsewhere (outside the single translated constructor): observation of other DTO boundaries
CONN2 = "conn2 metalc A CYS 2 SG 1_555 B MET 1 SD 1_555"
for pid, new in [("EMPTY-struct_conn-ptnr1-asym", "conn2 metalc '' CYS 2 SG 1_555 B MET 1 SD 1_555"),
                 ("EMPTY-struct_conn-ptnr1-atom", "conn2 metalc A CYS 2 '' 1_555 B MET 1 SD 1_555"),
                 ("EMPTY-struct_conn-id", "'' metalc A CYS 2 SG 1_555 B MET 1 SD 1_555"),
                 ("EMPTY-struct_conn-type", "conn2 '' A CYS 2 SG 1_555 B MET 1 SD 1_555")]:
    rec_chain(pid, "R-EMPTY-scope", "observation: typed or untyped?", lambda n=new: run_text(BASE.replace(CONN2, n, 1)))
for pid, old, new in [("EMPTY-entity-id", "E2 polymer", "'' polymer"), ("EMPTY-struct_asym-id", "B E2", "'' E2"),
                      ("EMPTY-chem_comp-id", "MET 'L-peptide linking'", "'' 'L-peptide linking'")]:
    rec_chain(pid, "R-EMPTY-scope", "observation", lambda o=old, n=new: run_text(BASE.replace(o, n, 1)))


# injected exceptions at the real constructor
def inject(exc):
    real = rm.AtomObservation
    calls = {"n": 0}

    def fake(*a, **k):
        calls["n"] += 1
        raise exc
    rp.rm.AtomObservation = fake
    try:
        run_text(BASE); return {"res": "NO_RAISE"}
    except BaseException as e:
        return {"same_instance": e is exc, "type": type(e).__name__, "calls": calls["n"]}
    finally:
        rp.rm.AtomObservation = real


for exc in (KeyboardInterrupt(), SystemExit(7), RuntimeError("x"), ValueError("v")):
    o = inject(exc); o.update(id=f"REMPTY-inject-{type(exc).__name__}", finding="R-EMPTY", expected="same instance propagates, 1 call")
    RESULTS.append(o); print(json.dumps(o))

# ---------------- FR-06 native audit identity ----------------


def fr06(r):
    conns = sorted(r.plan.connection_decisions, key=lambda c: c.ordinal)
    cat = {c.category: c for c in r.plan.category_decisions}["_struct_conn"]
    sck = r.plan.plan.source_context_key
    return {"n_conn": len(conns), "srk_equals_H_of_conn_row_keys": cat.source_rows_key == H({
        "kind": "receptor-materialization-source-category", "version": "1.0", "source_context_key": sck,
        "category": "_struct_conn", "rows": [c.row_key for c in conns]})}


record("FR06-minimal", "FR-06", "connection row_keys are exactly the rows of _struct_conn source_rows_key", lambda: run_text(BASE), check=fr06)
FIX = "/tmp/h/tests/fixtures/receptor_materialization/"
from molecular.receptor_resolution import ResolvedChainSelection  # noqa: E402
chainsA = (ResolvedChainSelection(label_asym_id="A", label_entity_id="1", model_number=1),)
disp = (T._remove_dispositions([("D", "ZN"), ("E", "ZN"), ("F", "ZN")], "metal-ion")
        + T._remove_dispositions([("G", "HOH"), ("H", "HOH"), ("I", "HOH")], "water"))
raw_iso = open(FIX + "ncs_1a2p/1A2P_ncs_isolated.cif", "rb").read()
record("FR06-1A2P-isolated-real", "FR-06", "same identity on real deposited struct_conn rows",
       lambda: T._real_fixture_materialize(pdbid="1A2P", raw_bytes=raw_iso, resolved_model=1, resolved_chains=chainsA, dispositions=disp),
       check=fr06)

dump("/tmp/ev2/probes_consolidated.json")
