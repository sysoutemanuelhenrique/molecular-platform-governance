"""Native probes: MAJOR-3 (K=0), MAJOR-5, MAJOR-6, MINOR-5, MINOR-6, quoted NCS/tensor, literal controls."""
import sys, hashlib, re
sys.path.insert(0, "/tmp/probes2")
from harness import BASE, T, run_text, record, dump, RESULTS  # noqa: E402
import gemmi  # noqa: E402
from molecular.receptor_resolution import ResolvedChainSelection  # noqa: E402

FIX = "/tmp/h/tests/fixtures/receptor_materialization/"


def sub(old, new, text=BASE, count=1):
    assert old in text, old
    return text.replace(old, new, count)


# ---- literal controls (preserved free-text column: _chem_comp.type of retained CYS) ----
def out_value(r, cat, tag):
    doc = gemmi.cif.read_string(r.output_bytes.decode())
    return list(doc.sole_block().find_values(f"_{cat}.{tag}"))


record("M1-ctl-multiline-preserved", "MAJOR-1", "ACCEPTED; multiline literal with SAVE_/save_ lines survives in output",
       lambda: run_text(sub("CYS 'L-peptide linking'", "CYS\n;L-peptide linking\nsave_literal_inside_text\n  SAVE_X\n;")),
       check=lambda r: [v for v in out_value(r, "chem_comp", "type") if "save_" in v.lower()])
record("M1-ctl-quoted-preserved", "MAJOR-1", "ACCEPTED; quoted save_x token survives",
       lambda: run_text(sub("CYS 'L-peptide linking'", "CYS 'save_x'")),
       check=lambda r: [v for v in out_value(r, "chem_comp", "type") if "save_" in v])

# ---- MAJOR-3 at K=0: connection between two unretained chain-B atoms ----
B_ATOM = "ATOM 5 S SD . MET B E2 1 B 1 ? 1 9.000 9.000 9.000 1.00 12.00"
B2 = B_ATOM + "\nATOM 6 C CE . MET B E2 1 B 1 ? 1 9.500 9.000 9.000 1.00 12.00"
CONN2 = "conn2 metalc A CYS 2 SG 1_555 B MET 1 SD 1_555"
for pid, tok, exp in [("M3-K0-quoted-q", "'?'", "ACCEPTED; symmetry_class unsupported-discarded"),
                      ("M3-K0-quoted-dot", "'.'", "ACCEPTED; unsupported-discarded"),
                      ("M3-K0-real-q", "?", "ACCEPTED; one-null"),
                      ("M3-K0-real-dot", ".", "ACCEPTED; one-null"),
                      ("M3-K0-both-real-null", None, "ACCEPTED; both-null")]:
    t = sub(B_ATOM, B2)
    if tok is None:
        t = sub(CONN2, CONN2 + "\nconn3 metalc B MET 1 SD ? B MET 1 CE ?", t)
    else:
        t = sub(CONN2, CONN2 + f"\nconn3 metalc B MET 1 SD {tok} B MET 1 CE 1_555", t)
    record(pid, "MAJOR-3", exp, lambda t=t: run_text(t),
           check=lambda r: [(c.id, c.symmetry_class, c.identity_basis, c.action, c.retained_endpoints, c.row_key[:12])
                            for c in r.plan.connection_decisions if c.id == "conn3"])

# ---- MAJOR-6: indistinguishable atoms ----
HOH = """loop_
_entity.id
_entity.type
E1 polymer
E2 polymer
E4 water"""
WAT_ASYM = "A E1\nB E2\nW E4"
CC = "MET 'L-peptide linking'"


def water_text(rows, conn=None):
    t = sub("loop_\n_entity.id\n_entity.type\nE1 polymer\nE2 polymer", HOH)
    t = sub("A E1\nB E2", WAT_ASYM, t)
    t = sub(CC, CC + "\nHOH non-polymer", t)
    t = sub(B_ATOM, B_ATOM + "\n" + "\n".join(rows), t)
    if conn:
        t = sub(CONN2, CONN2 + "\n" + conn, t)
    return t


W1 = "HETATM 10 O O {alt} HOH W E4 . W 52 ? 1 5.000 5.000 5.000 {occ} 20.00"
W2 = "HETATM 11 O O {alt} HOH W E4 . W 52 ? 1 5.100 5.000 5.000 {occ} 20.00"
CONNW = "conn9 metalc A CYS 2 SG 1_555 W HOH . O 1_555"
# struct_conn lacks auth_seq columns in BASE; add ptnr*_auth_seq_id columns to struct_conn for water endpoint


def add_auth_seq(t):
    t = t.replace("_struct_conn.ptnr2_symmetry\n", "_struct_conn.ptnr2_symmetry\n_struct_conn.ptnr1_auth_seq_id\n_struct_conn.ptnr2_auth_seq_id\n", 1)
    t = t.replace("conn1 disulf A ALA 1 CA 1_555 A ALA 1 N 1_555", "conn1 disulf A ALA 1 CA 1_555 A ALA 1 N 1_555 1 1")
    t = t.replace("conn2 metalc A CYS 2 SG 1_555 B MET 1 SD 1_555", "conn2 metalc A CYS 2 SG 1_555 B MET 1 SD 1_555 2 1")
    t = t.replace(CONNW, CONNW + " 2 52")
    return t


for pid, rows, conn, exp in [
    ("M6-dup-null-altloc-conn", [W1.format(alt=".", occ="1.00"), W2.format(alt=".", occ="1.00")], CONNW, "REFUSED AMBIGUOUS_ENDPOINT/INVALID_CIF"),
    ("M6-dup-same-altloc-conn", [W1.format(alt="A", occ="0.50"), W2.format(alt="A", occ="0.50")], CONNW, "REFUSED"),
    ("M6-AB-altloc-conn", [W1.format(alt="A", occ="0.50"), W2.format(alt="B", occ="0.50")], CONNW, "ACCEPTED (real altloc variants)"),
    ("M6-dup-null-altloc-noconn", [W1.format(alt=".", occ="1.00"), W2.format(alt=".", occ="1.00")], None, "observation"),
    ("M6-no-seq-occurrence", ["HETATM 10 O O . HOH W E4 . W ? ? 1 5.000 5.000 5.000 1.00 20.00"], None, "REFUSED (no label_seq/auth_seq, §6)"),
]:
    t = add_auth_seq(water_text(rows, conn))
    record(pid, "MAJOR-6", exp, lambda t=t: run_text(t),
           check=lambda r: [(c.id, c.endpoint_atom_ids, c.action) for c in r.plan.connection_decisions if c.id == "conn9"]
           or {"water_atoms_retained": [d.atom_id for d in r.plan.atom_decisions if d.atom_id in ("10", "11") and d.retained]})

# ---- MAJOR-5: branched entity, native ----
BR_ENT = HOH.replace("E4 water", "E3 branched")
BR_ATOMS = ["HETATM 20 C C1 . NAG C E3 . C 1 ? 1 6.000 6.000 6.000 1.00 20.00",
            "HETATM 21 C C1 . BMA C E3 . C 2 ? 1 7.000 6.000 6.000 1.00 20.00"]


def branched_text(lst, link, scheme, atom_comps=("NAG", "BMA")):
    t = sub("loop_\n_entity.id\n_entity.type\nE1 polymer\nE2 polymer", BR_ENT)
    t = sub("A E1\nB E2", "A E1\nB E2\nC E3", t)
    t = sub(CC, CC + "\nNAG 'D-saccharide'\nBMA 'D-saccharide'", t)
    rows = [BR_ATOMS[0].replace("NAG", atom_comps[0]), BR_ATOMS[1].replace("BMA", atom_comps[1])]
    t = sub(B_ATOM, B_ATOM + "\n" + "\n".join(rows), t)
    blocks = ["loop_\n_pdbx_entity_branch.entity_id\n_pdbx_entity_branch.type\nE3 oligosaccharide\n#"]
    if lst is not None:
        blocks.append("loop_\n_pdbx_entity_branch_list.entity_id\n_pdbx_entity_branch_list.num\n_pdbx_entity_branch_list.comp_id\n" + lst + "\n#")
    if link is not None:
        blocks.append("loop_\n" + "\n".join(f"_pdbx_entity_branch_link.{c}" for c in [
            "link_id", "entity_id", "entity_branch_list_num_1", "comp_id_1", "atom_id_1", "leaving_atom_id_1",
            "entity_branch_list_num_2", "comp_id_2", "atom_id_2", "leaving_atom_id_2"]) + "\n" + link + "\n#")
    if scheme is not None:
        blocks.append("loop_\n" + "\n".join(f"_pdbx_branch_scheme.{c}" for c in [
            "asym_id", "entity_id", "mon_id", "num", "pdb_asym_id", "pdb_mon_id", "pdb_seq_num", "auth_seq_num"]) + "\n" + scheme + "\n#")
    return t + "\n".join(blocks) + "\n"


LIST_OK = "E3 1 NAG\nE3 2 BMA"
LINK_OK = "1 E3 2 BMA C1 O1 1 NAG O4 HO4"
SCH_OK = "C E3 NAG 1 C NAG 1 1\nC E3 BMA 2 C BMA 2 2"


def br_check(r):
    d = {c.category: c for c in r.plan.category_decisions}
    return {k: d[k].kept_row_ordinals for k in ("_pdbx_entity_branch_list", "_pdbx_entity_branch_link", "_pdbx_branch_scheme") if k in d} | {
        "branch_atoms_retained": [a.atom_id for a in r.plan.atom_decisions if a.atom_id in ("20", "21") and a.retained]}


for pid, args, exp in [
    ("M5-valid", (LIST_OK, LINK_OK, SCH_OK), "ACCEPTED, whole branch kept"),
    ("M5-valid-unobserved-monomer", ("E3 1 NAG\nE3 2 BMA\nE3 3 MAN", LINK_OK + "\n2 E3 3 MAN C1 O1 2 BMA O3 HO3", SCH_OK + "\nC E3 MAN 3 C MAN 3 3"), "ACCEPTED (unobserved MAN, leaving atoms without coords)"),
    ("M5-link-wrong-num", (LIST_OK, "1 E3 9 BMA C1 O1 1 NAG O4 HO4", SCH_OK), "REFUSED INVALID_CIF"),
    ("M5-link-wrong-comp", (LIST_OK, "1 E3 2 MAN C1 O1 1 NAG O4 HO4", SCH_OK), "REFUSED INVALID_CIF"),
    ("M5-link-wrong-entity", (LIST_OK, "1 E1 2 BMA C1 O1 1 NAG O4 HO4", SCH_OK), "REFUSED INVALID_CIF"),
    ("M5-link-null-num", (LIST_OK, "1 E3 ? BMA C1 O1 1 NAG O4 HO4", SCH_OK), "REFUSED INVALID_CIF"),
    ("M5-scheme-swapped-vs-list", (LIST_OK, LINK_OK, "C E3 BMA 1 C BMA 1 1\nC E3 NAG 2 C NAG 2 2"), "REFUSED INVALID_CIF"),
    ("M5-list-and-scheme-swapped-vs-atoms", ("E3 1 BMA\nE3 2 NAG", "1 E3 2 NAG C1 O1 1 BMA O4 HO4", "C E3 BMA 1 C BMA 1 1\nC E3 NAG 2 C NAG 2 2"),
     "REFUSED (atoms NAG@1/BMA@2 contradict list/scheme; §11 branch<->CCD coherence)"),
    ("M5-scheme-num-ok-atom-comp-contradicts", (LIST_OK, LINK_OK, SCH_OK), "REFUSED (atom comp contradicts scheme/list)"),
    ("M5-link-absent", (LIST_OK, None, SCH_OK), "ACCEPTED (link absent: unavailability, no invented links)"),
    ("M5-list-absent-with-scheme", (None, None, SCH_OK), "REFUSED"),
]:
    comps = ("BMA", "NAG") if pid == "M5-scheme-num-ok-atom-comp-contradicts" else ("NAG", "BMA")
    t = branched_text(*args, atom_comps=comps)
    record(pid, "MAJOR-5", exp, lambda t=t: run_text(t), check=br_check)

# ---- MINOR-5: special positions on real 3DG1 trimmed bytes (in-memory mutation) ----
raw3 = open(FIX + "3dg1/3DG1_trimmed.cif", "rb").read().decode()
MODEL_LINE = "_pdbx_struct_special_symmetry.PDB_model_num   1 "
assert MODEL_LINE in raw3
chainsA = (ResolvedChainSelection(label_asym_id="A", label_entity_id="1", model_number=1),)


def m3dg1(text):
    return T._real_fixture_materialize(pdbid="3DG1", raw_bytes=text.encode(), resolved_model=1, resolved_chains=chainsA)


def sp(r):
    s = r.plan.special_positions
    return (s.source_annotation_count, s.retained_annotation_count, s.retained_unique_atom_count)


for pid, tok, exp in [("m5-model-1", "1", "ACCEPTED 1/1/1"), ("m5-model-01", "01", "ACCEPTED 1/1/1"),
                      ("m5-model-+1", "+1", "ACCEPTED 1/1/1"), ("m5-model-quoted", "'1'", "REFUSED INVALID_CIF"),
                      ("m5-model-0", "0", "REFUSED"), ("m5-model--1", "-1", "REFUSED"), ("m5-model-1.0", "1.0", "REFUSED"),
                      ("m5-model-abc", "abc", "REFUSED"), ("m5-model-null", "?", "ACCEPTED (no model filter, informed absent)"),
                      ("m5-model-2-nonexistent", "2", "observation: model absent from source")]:
    record(pid, "MINOR-5", exp, lambda tok=tok: m3dg1(raw3.replace(MODEL_LINE, f"_pdbx_struct_special_symmetry.PDB_model_num   {tok} ")), check=sp)

ALT_ANCHOR = "_pdbx_struct_special_symmetry.label_seq_id    . "
for pid, alt, exp in [("m5-altloc-nonexistent", "Z", "REFUSED INVALID_CIF"), ("m5-altloc-null", "?", "ACCEPTED 1/1/1")]:
    record(pid, "MINOR-5", exp, lambda alt=alt: m3dg1(raw3.replace(ALT_ANCHOR, ALT_ANCHOR + f"\n_pdbx_struct_special_symmetry.label_alt_id    {alt} ")), check=sp)

# ---- MINOR-6 / NCS / tensor on 1A2P isolation derivative ----
raw_iso = open(FIX + "ncs_1a2p/1A2P_ncs_isolated.cif", "rb").read().decode()
raw_trim = open(FIX + "ncs_1a2p/1A2P_trimmed.cif", "rb").read().decode()
disp = (T._remove_dispositions([("D", "ZN"), ("E", "ZN"), ("F", "ZN")], "metal-ion")
        + T._remove_dispositions([("G", "HOH"), ("H", "HOH"), ("I", "HOH")], "water"))


def m1a2p(text):
    return T._real_fixture_materialize(pdbid="1A2P", raw_bytes=text.encode(), resolved_model=1, resolved_chains=chainsA, dispositions=disp)


def ncs(r):
    d = {c.category: c for c in r.plan.category_decisions}
    n = d["_struct_ncs_oper"]
    a = d.get("_atom_site_anisotrop")
    return {"ncs_action": n.action, "kept": n.kept_row_ordinals, "omitted": n.omitted_row_ordinals,
            "srk": (n.source_rows_key or "")[:16], "warnings": r.plan.plan.warnings,
            "anisotrop_kept": len(a.kept_row_ordinals) if a else None,
            "ncs_in_output": "_struct_ncs_oper" in r.output_bytes.decode(), "plan_key": r.plan.plan_key[:16]}


record("m6-trimmed-original-negative", "MINOR-6", "REFUSED UNSUPPORTED_SYMMETRY (metalc2 3_675)", lambda: m1a2p(raw_trim))
record("m6-isolated-full", "MINOR-6", "ACCEPTED; NCS guard_then_omit, rows 0,1 omitted-audited", lambda: m1a2p(raw_iso), check=ncs)
NCS1 = "1 given ? 0.757790 "
record("m6-isolated-generate-nonidentity", "MINOR-6", "REFUSED (generate non-identity NCS)",
       lambda: m1a2p(raw_iso.replace(NCS1, "1 generate ? 0.757790 ", 1)))
record("m6-isolated-unknown-code", "MINOR-6", "REFUSED INVALID_CIF (unknown code)",
       lambda: m1a2p(raw_iso.replace(NCS1, "1 bogus ? 0.757790 ", 1)))
record("M2-ncs-quoted-component", "MAJOR-2", "REFUSED INVALID_CIF (quoted NCS component)",
       lambda: m1a2p(raw_iso.replace(NCS1, "1 given ? '0.757790' ", 1)))
record("M2-ncs-nan-component", "MAJOR-2", "REFUSED INVALID_CIF",
       lambda: m1a2p(raw_iso.replace(NCS1, "1 given ? NaN ", 1)))
# anisotrop: first real anisotrop row of retained chain A
lines = raw_iso.split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("_atom_site_anisotrop.id"))
hdr = []
i = start
while lines[i].startswith("_atom_site_anisotrop."):
    hdr.append(lines[i].strip().split(".", 1)[1]); i += 1
row = lines[i]
toks = row.split()
u11 = hdr.index("U[1][1]")
qrow_toks = toks.copy(); qrow_toks[u11] = f"'{toks[u11]}'"
record("M2-anisotrop-quoted-U11", "MAJOR-2", "REFUSED INVALID_CIF (quoted tensor component)",
       lambda: m1a2p(raw_iso.replace(row, " ".join(qrow_toks), 1)))
record("M2-anisotrop-ctl-unquoted", "MAJOR-2", "ACCEPTED (same row re-spaced, unquoted)",
       lambda: m1a2p(raw_iso.replace(row, " ".join(toks), 1)), check=ncs)

dump("/tmp/ev2/probes_more.json")
