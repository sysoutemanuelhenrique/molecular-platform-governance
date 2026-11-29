"""Independent derivation of the 7 pure IdentityBasis oracles after FR-06.
argv[1] = code root of the PARENT (2410e122, old 'struct_conn' category).
Takes the parent's own PlanBinding/ConnectionDecision dumps, replaces ONLY the
row_key by a hand-written H envelope with category '_struct_conn', and
re-derives connection_decisions_key and plan_key with a hand-written H.
"""
import sys, json, hashlib
root = sys.argv[1]
sys.path[:0] = [root + "/src", root + "/tests"]
import test_receptor_materialization as t

def H(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()).hexdigest()

SC = [("1_555","1_555","_no_tables","T021-164"),("1_555",None,"_no_tables","T021-166"),("2_555","2_555","_WITH_OPERATOR_2","T021-168"),
      ("2_555",None,"_WITH_OPERATOR_2","T021-169"),(None,"1_555","_no_tables","T021-170"),(None,"2_555","_WITH_OPERATOR_2","T021-171"),(None,None,"_no_tables","T021-172")]
out = {}
for s1, s2, tx, sid in SC:
    tables = getattr(t, tx)
    tables = tables() if callable(tables) else tables
    atoms = (t._atom(ordinal=0, atom_id='a1', label_asym_id='A', label_atom_id='CA'),
             t._atom(ordinal=1, atom_id='a2', label_asym_id='B', entity_id='E2', label_atom_id='CA'))
    sc = t._source_context(); sck = t.compute_source_context_key(sc)
    dec = t._connection_scenario(retained1=False, retained2=False, symmetry1=s1, symmetry2=s2, tables=tables, source_context_key=sck)
    plan = t.build_materialization_plan(source_context=sc, resolved_selection=t._resolution(), unaddressed_components='preserve', atoms=atoms, connection_decisions=dec)
    old_row = H({"kind":"receptor-materialization-source-row","version":"1.0","source_context_key":sck,"category":"struct_conn","ordinal":0,"tokens":[{"tag":"id","token":"c1"}]})
    assert dec[0].row_key == old_row, sid
    new_row = H({"kind":"receptor-materialization-source-row","version":"1.0","source_context_key":sck,"category":"_struct_conn","ordinal":0,"tokens":[{"tag":"id","token":"c1"}]})
    dd = [d.model_dump(mode="json") for d in dec]; dd[0]["row_key"] = new_row
    cdk = H({"kind":"receptor-materialization-connection-decisions","version":"1.0","source_context_key":sck,"decisions":dd})
    pb = plan.plan.model_dump(mode="json")
    assert H(pb) == plan.plan_key
    pb["connection_decisions_key"] = cdk
    out[sid] = {"old_plan_key": plan.plan_key, "old_cdk": plan.plan.connection_decisions_key, "old_row_key": old_row,
                "new_row_key": new_row, "new_cdk": cdk, "new_plan_key": H(pb)}
print(json.dumps(out, indent=1))
