"""Reviewer-owned native 7-pair IdentityBasis proof (MINOR-4 / A42-01).

Real RAW (MINIMAL_CIF + one extra chain-B atom + K=0 conn3, optional real
_symmetry_equiv table), four real YAML document snapshots (repository helper),
real Gemmi 0.7.5, real public adapter. argv: scenario permute(0/1).
`permute=1` rewraps the parsed DOM so every category dict and every column dict
is visited in REVERSED insertion order (a genuine in-memory visit permutation of
the same RAW bytes); the RAW bytes and four documents stay identical.
Independently recomputes plan_key, connection_decisions_key, source_context_key
binding and conn3 row_key with the frozen H (sort_keys, compact, ensure_ascii=False).
"""
import sys, hashlib, json, dataclasses
sys.path[:0] = ["/tmp/run/src", "/tmp/run/tests", "/tmp/nat/site"]
import test_receptor_parsing as T
import molecular.receptor_parsing as rp
from molecular.receptor_parsing import materialize_receptor_cif021

SCEN = {
    "T021-164": ("1_555", "1_555", False), "T021-166": ("1_555", "?", False),
    "T021-168": ("2_555", "2_555", True), "T021-169": ("2_555", "?", True),
    "T021-170": ("?", "1_555", False), "T021-171": ("?", "2_555", True), "T021-172": ("?", "?", False),
}
EXPECTED_BASIS = {
    "T021-164": ["pdbx-1_555-convention", "pdbx-1_555-convention"], "T021-166": ["pdbx-1_555-convention", "not-applicable"],
    "T021-168": ["source-operator", "source-operator"], "T021-169": ["source-operator", "not-applicable"],
    "T021-170": ["not-applicable", "pdbx-1_555-convention"], "T021-171": ["not-applicable", "source-operator"],
    "T021-172": ["not-applicable", "not-applicable"],
}


def H(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")).hexdigest()


def raw_text(scen):
    s1, s2, ops = SCEN[scen]
    B = T._MINIMAL_CIF
    b5 = "ATOM 5 S SD . MET B E2 1 B 1 ? 1 9.000 9.000 9.000 1.00 12.00"
    t = B.replace(b5, b5 + "\nATOM 6 C CE . MET B E2 1 B 1 ? 1 9.500 9.000 9.000 1.00 12.00", 1)
    c2 = "conn2 metalc A CYS 2 SG 1_555 B MET 1 SD 1_555"
    t = t.replace(c2, c2 + f"\nconn3 covale B MET 1 SD {s1} B MET 1 CE {s2}", 1)
    t = t.replace("loop_\n_struct_conn_type.id\ndisulf\nmetalc", "loop_\n_struct_conn_type.id\ncovale\ndisulf\nmetalc", 1)
    if ops:
        t += "loop_\n_symmetry_equiv.id\n_symmetry_equiv.pos_as_xyz\n1 x,y,z\n2 -x,-y,z\n#\n"
    return t


def main(scen, permute):
    raw = raw_text(scen).encode("utf-8")
    if permute:
        orig = rp.parse_receptor_cif_dom021

        def permuted(b):
            dom = orig(b)
            cats = {}
            for name in reversed(list(dom.categories)):
                c = dom.categories[name]
                cats[name] = type(c)(name=c.name, row_count=c.row_count,
                                     columns={k: c.columns[k] for k in reversed(list(c.columns))})
            return dataclasses.replace(dom, categories=cats, category_names=tuple(reversed(dom.category_names)))
        rp.parse_receptor_cif_dom021 = permuted
        rp.reparse_and_extract_cif_dom021 = lambda b: orig(b)  # output reparse stays the real, unwrapped parser
    ctx = T._cp2_source_context().model_copy(update={"raw_sha256": hashlib.sha256(raw).hexdigest(), "raw_size_bytes": len(raw)})
    r = materialize_receptor_cif021(source_context=ctx, resolved_selection=T._cp2_resolution(),
                                    unaddressed_components="preserve", raw_bytes=raw)
    pb = r.plan.plan
    c3 = [c for c in r.plan.connection_decisions if c.id == "conn3"][0]
    scx = pb.source_context_key
    conn_payload = {"kind": "receptor-materialization-connection-decisions", "version": "1.0", "source_context_key": scx,
                    "decisions": [c.model_dump(mode="json") for c in r.plan.connection_decisions]}
    # row_key of conn3 from my own reading of RAW struct_conn tokens (sorted lowercase tags, raw tokens, nulls included)
    import gemmi
    blk = gemmi.cif.read_string(raw.decode()).sole_block()
    tab = blk.find_mmcif_category("_struct_conn.")
    tags = [t.split(".", 1)[1].lower() for t in tab.tags]
    row = [r_ for r_ in tab if r_[0] == "conn3"][0]
    toks = sorted(zip(tags, [row[i] for i in range(len(tags))]))
    row_key_mine = H({"kind": "receptor-materialization-source-row", "version": "1.0", "source_context_key": scx,
                      "category": "struct_conn", "ordinal": 2, "tokens": [{"tag": a, "token": b} for a, b in toks]})
    print(json.dumps({
        "scenario": scen, "permute": permute, "raw_sha256": hashlib.sha256(raw).hexdigest(),
        "basis": list(c3.identity_basis), "basis_expected": EXPECTED_BASIS[scen], "symmetry_class": c3.symmetry_class,
        "retained_endpoints": c3.retained_endpoints,
        "plan_key": r.plan.plan_key, "plan_key_recomputed": H(pb.model_dump(mode="json")),
        "connection_decisions_key": pb.connection_decisions_key, "cdk_recomputed": H(conn_payload),
        "source_context_key_recomputed": H({"kind": "receptor-materialization-sources", "version": "1.0",
                                            "sources": ctx.model_dump(mode="json")}) == scx,
        "row_key": c3.row_key, "row_key_recomputed": row_key_mine,
        "output_sha256": hashlib.sha256(r.output_bytes).hexdigest(),
    }))


main(sys.argv[1], sys.argv[2] == "1")
