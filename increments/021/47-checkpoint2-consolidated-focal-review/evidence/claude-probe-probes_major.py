"""Native probes for MAJOR-1/2/3/4/7 and MINOR-1 through the real adapter."""
import sys
sys.path.insert(0, "/tmp/probes2")
from harness import BASE, run_text, record, dump  # noqa: E402

ATOM1 = "A 1 ? 1 1.000 2.000 3.000 1.00 10.00"
assert ATOM1 in BASE


def sub(old, new, text=BASE, count=1):
    assert old in text, old
    return text.replace(old, new, count)


def with_formal_charge(values):
    """Adds _atom_site.pdbx_formal_charge as the last column; values per atom row."""
    lines = BASE.split("\n")
    out, i = [], 0
    for ln in lines:
        out.append(ln)
        if ln == "_atom_site.B_iso_or_equiv":
            out.append("_atom_site.pdbx_formal_charge")
    text = "\n".join(out)
    rows = [l for l in text.split("\n") if l.startswith("ATOM ")]
    for r, v in zip(rows, values):
        text = text.replace(r, f"{r} {v}", 1)
    return text


# ---- MAJOR-1: save frames ----
for pid, frag in [("M1-lower-col0", "save_fr\n_x.y 1\nsave_\n"), ("M1-upper", "SAVE_fr\n_x.y 1\nSAVE_\n"),
                  ("M1-mixed", "Save_Fr\n_x.y 1\nsave_\n"), ("M1-indented", "  save_fr\n_x.y 1\n  save_\n"),
                  ("M1-tab-upper", "\tSAVE_fr\n_x.y 1\nsave_\n"),
                  ("M1-empty-frame", "save_e\nsave_\n")]:
    record(pid, "MAJOR-1", "REFUSED ExecutionError INVALID_CIF/parse cause CifSaveFrameRejectedError",
           lambda f=frag: run_text(BASE + f))
record("M1-ctl-multiline", "MAJOR-1", "ACCEPTED; literal survives",
       lambda: run_text(sub("'Doe, J.'", "\n;\nsave_literal_inside_text\nSAVE_X\n;\n")),
       check=lambda r: "save_literal_inside_text" in r.output_bytes.decode())
record("M1-ctl-quoted", "MAJOR-1", "ACCEPTED; quoted token survives",
       lambda: run_text(sub("'Doe, J.'", "'save_x'")),
       check=lambda r: "save_x" in r.output_bytes.decode())

# ---- MAJOR-2: numeric raw grammar ----
cases = [
    ("M2-quoted-x", sub(ATOM1, "A 1 ? 1 '1.000' 2.000 3.000 1.00 10.00"), "REFUSED INVALID_CIF/plan"),
    ("M2-quoted-y", sub(ATOM1, "A 1 ? 1 1.000 '2.000' 3.000 1.00 10.00"), "REFUSED INVALID_CIF/plan"),
    ("M2-dquoted-z", sub(ATOM1, 'A 1 ? 1 1.000 2.000 "3.000" 1.00 10.00'), "REFUSED INVALID_CIF/plan"),
    ("M2-multiline-x", sub(ATOM1, "A 1 ? 1\n;1.000\n;\n2.000 3.000 1.00 10.00"), "REFUSED INVALID_CIF/plan"),
    ("M2-quoted-occ", sub(ATOM1, "A 1 ? 1 1.000 2.000 3.000 '1.00' 10.00"), "REFUSED INVALID_CIF/plan"),
    ("M2-quoted-B", sub(ATOM1, "A 1 ? 1 1.000 2.000 3.000 1.00 '10.00'"), "REFUSED INVALID_CIF/plan"),
    ("M2-quoted-null-occ", sub(ATOM1, "A 1 ? 1 1.000 2.000 3.000 '?' 10.00"), "REFUSED (quoted ? is not real null)"),
    ("M2-real-null-occ-B", sub(ATOM1, "A 1 ? 1 1.000 2.000 3.000 ? ."), "ACCEPTED (real null)"),
    ("M2-zero-occ", sub(ATOM1, "A 1 ? 1 1.000 2.000 3.000 0.00 10.00"), "ACCEPTED"),
    ("M2-signed-coords", sub(ATOM1, "A 1 ? 1 -1.000 +2.000 3.0e0 1.00 10.00"), "ACCEPTED"),
    ("M2-underscore-x", sub(ATOM1, "A 1 ? 1 1_000 2.000 3.000 1.00 10.00"), "REFUSED"),
    ("M2-su-exp-x", sub(ATOM1, "A 1 ? 1 1.2(4)e3 2.000 3.000 1.00 10.00"), "REFUSED"),
    ("M2-su-x", sub(ATOM1, "A 1 ? 1 1.000(3) 2.000 3.000 1.00 10.00"), "ACCEPTED (su allowed by regex, token preserved)"),
    ("M2-neg-occ", sub(ATOM1, "A 1 ? 1 1.000 2.000 3.000 -0.5 10.00"), "REFUSED"),
]
for pid, text, exp in cases:
    record(pid, "MAJOR-2", exp, lambda t=text: run_text(t),
           check=lambda r: "token-check" if r is None else None)

# model_num
for spelling, exp in [("+1", "ACCEPTED model 1"), ("01", "ACCEPTED model 1"), ("'1'", "REFUSED"), ('"1"', "REFUSED"),
                      ("1.0", "REFUSED"), ("0", "REFUSED"), ("-1", "REFUSED"), ("1_0", "REFUSED"),
                      ("١", "REFUSED (non-ASCII digit)"), ("abc", "REFUSED"), ("?", "REFUSED (null)")]:
    t = sub(ATOM1, f"A 1 ? {spelling} 1.000 2.000 3.000 1.00 10.00")
    record(f"M2-model-{spelling}", "MAJOR-2", exp, lambda t=t: run_text(t),
           check=lambda r: {"atom1_retained": {d.atom_id: d.retained for d in r.plan.atom_decisions}["1"],
                            "token_in_output": None})

# formal charge, 5 atom rows
for v, exp in [("?", "ACCEPTED (null)"), (".", "ACCEPTED (null)"), ("0", "ACCEPTED"), ("-1", "ACCEPTED"),
               ("+1", "ACCEPTED"), ("'1'", "REFUSED"), ("1.5", "REFUSED"), ("abc", "REFUSED"),
               ("1_0", "REFUSED"), ("١", "REFUSED"), ("'?'", "REFUSED")]:
    t = with_formal_charge([v, "?", "?", "?", "?"])
    record(f"M2-fcharge-{v}", "MAJOR-2", exp, lambda t=t: run_text(t),
           check=lambda r, v=v: {"token_written": (f" {v}" in r.output_bytes.decode()) if v not in "?." else "null"})

# ---- MAJOR-3: quoted ?/. symmetry at K=0 ----
CONN2 = "conn2 metalc A CYS 2 SG 1_555 B MET 1 SD 1_555"
for pid, p1, exp in [("M3-K0-quoted-q", "'?'", "unsupported-discarded (not one-null)"),
                     ("M3-K0-quoted-dot", "'.'", "unsupported-discarded"),
                     ("M3-K0-real-q", "?", "one-null"), ("M3-K0-real-dot", ".", "one-null")]:
    t = sub(CONN2, f"conn2 metalc A CYS 2 SG {p1} B MET 1 SD 1_555")
    record(pid, "MAJOR-3", exp, lambda t=t: run_text(t),
           check=lambda r: [(c.connection_id if hasattr(c, "connection_id") else None,
                             getattr(c, "symmetry_class", None), getattr(c, "identity_basis", None))
                            for c in r.plan.connection_decisions])

# ---- MAJOR-4: chem_comp / entry guards ----
CC = "ALA 'L-peptide linking'\nCYS 'L-peptide linking'\nMET 'L-peptide linking'"
for pid, text, exp in [
    ("M4-chemcomp-dup", sub(CC, CC + "\nALA 'L-peptide linking'"), "REFUSED INVALID_CIF"),
    ("M4-chemcomp-null-id", sub(CC, CC + "\n? 'L-peptide linking'"), "REFUSED INVALID_CIF"),
    ("M4-chemcomp-unknown-tag", sub("_chem_comp.type\n", "_chem_comp.type\n_chem_comp.zz_unknown\n").replace(
        "ALA 'L-peptide linking'", "ALA 'L-peptide linking' x").replace("CYS 'L-peptide linking'", "CYS 'L-peptide linking' x").replace(
        "MET 'L-peptide linking'", "MET 'L-peptide linking' x"), "REFUSED UNSUPPORTED_TAG"),
    ("M4-chemcomp-missing-type", sub("loop_\n_chem_comp.id\n_chem_comp.type\n" + CC, "loop_\n_chem_comp.id\nALA\nCYS\nMET"), "REFUSED INVALID_CIF"),
    ("M4-entry-unknown-tag", sub("_entry.id 5XYZ\n", "_entry.id 5XYZ\n_entry.zz_unknown x\n"), "REFUSED UNSUPPORTED_TAG"),
    ("M4-entry-two-rows", sub("_entry.id 5XYZ\n", "loop_\n_entry.id\n5XYZ\n6XYZ\n"), "REFUSED INVALID_CIF"),
    ("M4-entry-dup-rows", sub("_entry.id 5XYZ\n", "loop_\n_entry.id\n5XYZ\n5XYZ\n"), "REFUSED INVALID_CIF"),
    ("M4-entry-null-id", sub("_entry.id 5XYZ\n", "_entry.id ?\n"), "REFUSED INVALID_CIF"),
]:
    record(pid, "MAJOR-4", exp, lambda t=text: run_text(t))


def entry_audit(r):
    d = {c.category: c for c in r.plan.category_decisions}["_entry"]
    out = r.output_bytes.decode()
    return {"source_rows_key": d.source_rows_key, "omitted": getattr(d, "omitted_row_ordinals", None),
            "kept": d.kept_row_ordinals, "generated_tags": getattr(d, "generated_tags", None),
            "output_entry_is_tbmp": f"_entry.id tbmp_{r.plan.plan_key}" in out, "5XYZ_in_entry": "_entry.id 5XYZ" in out,
            "fields": sorted(k for k in d.model_dump().keys())}


record("M4-entry-present-audit", "MAJOR-4", "ACCEPTED; source_rows_key non-null; source row covered as omitted",
       lambda: run_text(BASE), check=entry_audit)
record("M4-entry-absent-audit", "MAJOR-4", "ACCEPTED; source_rows_key None; generated entry",
       lambda: run_text(sub("_entry.id 5XYZ\n#\n", "")), check=entry_audit)

# ---- MAJOR-7: taxonomy at public boundary ----
record("M7-bom", "MAJOR-7", "ExecutionError INVALID_CIF/raw cause InvalidCifEncodingError", lambda: run_text("﻿" + BASE))


def _bad_utf8():
    import hashlib
    from harness import T, materialize_receptor_cif021
    raw = BASE.encode() + b"\xff\xfe"
    ctx = T._cp2_source_context().model_copy(update={"raw_sha256": hashlib.sha256(raw).hexdigest(), "raw_size_bytes": len(raw)})
    return materialize_receptor_cif021(source_context=ctx, resolved_selection=T._cp2_resolution(),
                                       unaddressed_components="preserve", raw_bytes=raw)


def _raw(raw):
    import hashlib
    from harness import T, materialize_receptor_cif021
    ctx = T._cp2_source_context().model_copy(update={"raw_sha256": hashlib.sha256(raw).hexdigest(), "raw_size_bytes": len(raw)})
    return materialize_receptor_cif021(source_context=ctx, resolved_selection=T._cp2_resolution(),
                                       unaddressed_components="preserve", raw_bytes=raw)


import gzip  # noqa: E402
record("M7-invalid-utf8", "MAJOR-7", "ExecutionError INVALID_CIF/raw", _bad_utf8)
record("M7-gzip", "MAJOR-7", "ExecutionError INVALID_CIF/raw", lambda: _raw(gzip.compress(BASE.encode())))
record("M7-two-blocks", "MAJOR-7", "ExecutionError INVALID_CIF/parse", lambda: run_text(BASE + "data_two\n_x.y 1\n"))
record("M7-syntax", "MAJOR-7", "ExecutionError INVALID_CIF/parse", lambda: run_text(BASE + "loop_\n_x.a\n_x.b\n1\n"))
record("M7-dup-tag", "MAJOR-7", "ExecutionError INVALID_CIF/parse", lambda: run_text(sub("_cell.length_a       10.000\n", "_cell.length_a       10.000\n_cell.LENGTH_A 10.000\n")))
record("M7-atom-entity-missing", "MAJOR-7", "ExecutionError INVALID_CIF/plan cause MaterializationAdapterError",
       lambda: run_text(sub(ATOM1, ATOM1).replace("ATOM 5 S SD . MET B E2 1", "ATOM 5 S SD . MET B E9 1")))
record("M7-over-16MiB", "MAJOR-7", "ExecutionError LIMIT_EXCEEDED/raw", lambda: _raw(BASE.encode() + b"#" * (16 * 1024 * 1024)))


def parser_mismatch():
    import hashlib
    from harness import T, materialize_receptor_cif021
    from molecular.receptor_inspection import ParserProvenance
    raw = BASE.encode()
    ctx = T._cp2_source_context()
    ctx = ctx.model_copy(update={"parser": ParserProvenance(name="gemmi", version="0.7.4")})
    return materialize_receptor_cif021(source_context=ctx, resolved_selection=T._cp2_resolution(),
                                       unaddressed_components="preserve", raw_bytes=raw)


record("M7-source-parser-mismatch", "MAJOR-7", "ConfigurationError IDENTITY_MISMATCH (not ENGINE_UNAVAILABLE)", parser_mismatch)

# ---- MINOR-1 ordering + determinism ----


def tag_order(r):
    import re
    out = r.output_bytes.decode()
    tags = re.findall(r"^(_[A-Za-z0-9_\-\[\]]+)\.(\S+)", out, re.M)
    cats = []
    by = {}
    for c, t in tags:
        if c not in by:
            cats.append(c); by[c] = []
        by[c].append(t)
    return {"categories_sorted": cats == sorted(cats), "tags_sorted_all": all(v == sorted(v) for v in by.values()),
            "atom_site_tags": by.get("_atom_site"), "atom_site_ids_order": re.findall(r"^ATOM (\d+)", out, re.M)}


r1 = record("m1-order", "MINOR-1", "categories and tags alphabetical; rows unchanged", lambda: run_text(BASE), check=tag_order)
r2 = record("m1-determinism", "MINOR-1", "identical bytes on rerun", lambda: run_text(BASE),
            check=lambda r: {"same_bytes": r.output_bytes == r1.output_bytes, "same_plan_key": r.plan.plan_key == r1.plan.plan_key})

dump("/tmp/ev2/probes_major.json")
