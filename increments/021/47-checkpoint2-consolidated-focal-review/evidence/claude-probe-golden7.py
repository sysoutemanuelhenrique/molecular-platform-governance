"""FR-06 independent golden recomputation. Runs the PARENT 2410e122 pure scenario (old namespace),
then replaces ONLY ConnectionDecision.row_key by a hand-written H envelope with category '_struct_conn',
re-hashes connection_decisions_key and plan_key by hand, and compares with HEAD 856bcc5 literals."""
import sys, json, hashlib, ast
sys.path[:0] = ["/tmp/run/src", "/tmp/run/tests"]
import test_receptor_materialization as t
def H(o): return hashlib.sha256(json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()).hexdigest()
src = open("/tmp/h/tests/test_receptor_materialization.py").read()
tree = ast.parse(src)
head_or = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "_IDENTITY_BASIS_HASH_SEED_ORACLES")
fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "test_identity_basis_plan_key_stable_across_hash_seeds")
params = ast.literal_eval(fn.decorator_list[0].args[1])
out = []
for s1, s2, tables_expr, sid in params:
    atoms = (t._atom(ordinal=0, atom_id='a1', label_asym_id='A', label_atom_id='CA'),
             t._atom(ordinal=1, atom_id='a2', label_asym_id='B', entity_id='E2', label_atom_id='CA'))
    sc = t._source_context(); sck = t.compute_source_context_key(sc)
    dec = t._connection_scenario(retained1=False, retained2=False, symmetry1=s1, symmetry2=s2, tables=eval("t." + tables_expr), source_context_key=sck)
    plan = t.build_materialization_plan(source_context=sc, resolved_selection=t._resolution(), unaddressed_components='preserve', atoms=atoms, connection_decisions=dec)
    old = (plan.plan_key, plan.plan.connection_decisions_key)
    ds = [d.model_dump(mode="json") for d in dec]
    for d in ds:
        d["row_key"] = H({"kind": "receptor-materialization-source-row", "version": "1.0", "source_context_key": sck,
                          "category": "_struct_conn", "ordinal": 0, "tokens": [{"tag": "id", "token": "c1"}]})
    cdk = H({"kind": "receptor-materialization-connection-decisions", "version": "1.0", "source_context_key": sck, "decisions": ds})
    pb = plan.plan.model_dump(mode="json"); pb["connection_decisions_key"] = cdk
    pk = H(pb)
    out.append({"scenario": sid, "parent_plan_key": old[0], "parent_cdk": old[1], "recomputed_plan_key": pk, "recomputed_cdk": cdk,
                "head_golden": list(head_or[sid]), "match": [pk, cdk] == list(head_or[sid])})
for o in out: print(o["scenario"], o["match"], o["recomputed_plan_key"][:16], o["parent_plan_key"][:16])
json.dump(out, open("/tmp/ev2/golden7.json", "w"), indent=1)
