"""Pure production corroboration at 2410e122; no Gemmi/pytest/native proof.
Usage: python -B [this file] [external exact-code/src]
"""
import hashlib, json, pathlib, sys
sys.dont_write_bytecode = True
src = pathlib.Path(sys.argv[1]).resolve()
for p,h in {'molecular/receptor_materialization.py':'f4983d3be6e32a39a97e5a8d28c8626158dfbc3ed2744543828ef689627f69d8','molecular/receptor_parsing.py':'f457f734b3e89aaa608f688d09c8c383e0c0654fd0d2bdce93a2d68ecbcb51a4'}.items():
    assert hashlib.sha256((src/p).read_bytes()).hexdigest()==h
sys.modules['gemmi']=None; sys.modules['rdkit']=None
sys.path.insert(0,str(src))
from molecular import receptor_materialization as rm

def H(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
observed={}
def probe(name, fn):
    try:r=fn()
    except (ValueError,rm.MaterializationExecutionError,rm.MaterializationConfigurationError) as e:
        observed[name]={'accepted':False,'type':type(e).__name__,'code':getattr(e,'code',None),'phase':getattr(e,'phase',None)}
    else:observed[name]={'accepted':True,'value':r}

poly=rm.AtomObservation(ordinal=0,atom_id='p1',model=1,label_asym_id='A',entity_id='E1',entity_type='polymer',ccd='ALA',label_seq_id='1',auth_asym_id='A',auth_seq_id='1',label_atom_id='CA')
br1=rm.AtomObservation(ordinal=1,atom_id='s1',model=1,label_asym_id='C',entity_id='E3',entity_type='branched',ccd='NAG',label_seq_id=None,auth_asym_id='C',auth_seq_id='1',label_atom_id='C1')
br2=br1.model_copy(update={'ordinal':2,'atom_id':'s2','ccd':'BMA','auth_seq_id':'2'})
atoms=[poly,br1,br2]
decisions={a.ordinal:rm.AtomDecision(ordinal=a.ordinal,atom_id=a.atom_id,occurrence_key=rm.compute_occurrence_key(rm._build_occurrence_identity(a)),retained=True,reason='selected-asym') for a in atoms}
def tab(**columns):return rm.RawCategoryTable(columns=columns)
acols={
 'id':tuple(a.atom_id for a in atoms),'type_symbol':('C',)*3,'label_atom_id':('CA','C1','C1'),'label_alt_id':(None,)*3,
 'label_comp_id':tuple(a.ccd for a in atoms),'label_asym_id':('A','C','C'),'label_entity_id':('E1','E3','E3'),
 'label_seq_id':('1',None,None),'auth_asym_id':('A','C','C'),'auth_seq_id':('1','1','2'),'pdbx_pdb_ins_code':(None,)*3,
 'pdbx_pdb_model_num':('1',)*3,'cartn_x':('1.0',)*3,'cartn_y':('1.0',)*3,'cartn_z':('1.0',)*3,'occupancy':('1.0',)*3,'b_iso_or_equiv':('10.0',)*3}
cats={'_atom_site':tab(**acols),'_entity':tab(id=('E1','E3'),type=('polymer','branched')),'_struct_asym':tab(id=('A','C'),entity_id=('E1','E3')),
 '_chem_comp':tab(id=('ALA','NAG','BMA'),type=('L-peptide linking','D-saccharide','D-saccharide')),
 '_entity_poly':tab(entity_id=('E1',),type=('polypeptide(L)',)), '_entity_poly_seq':tab(entity_id=('E1',),num=('1',),mon_id=('ALA',)),
 '_pdbx_poly_seq_scheme':tab(asym_id=('A',),entity_id=('E1',),seq_id=('1',),mon_id=('ALA',)),
 '_pdbx_entity_branch':tab(entity_id=('E3',),type=('oligosaccharide',)),
 '_pdbx_entity_branch_list':tab(entity_id=('E3','E3'),num=('1','2'),comp_id=('BMA','NAG')),
 '_pdbx_branch_scheme':tab(asym_id=('C','C'),entity_id=('E3','E3'),mon_id=('BMA','NAG'),num=('1','2'),pdb_asym_id=('C','C'),pdb_mon_id=('BMA','NAG'),pdb_seq_num=('1','2'),auth_seq_num=('1','2'))}
def branch():
    ds=rm.compute_category_decisions(source_context_key=H({'probe':'documentary-only'}),categories=cats,retained_entity_ids=frozenset({'E1','E3'}),retained_asym_ids=frozenset({'A','C'}),resolved_model=1,atoms_by_ordinal={a.ordinal:a for a in atoms},atom_decisions_by_ordinal=decisions,connection_decisions=())
    return {d.category:d.kept_row_ordinals for d in ds if d.category in ('_pdbx_entity_branch_list','_pdbx_branch_scheme')}
probe('M5_list_and_scheme_coherent_but_swapped_against_atom_occurrences',branch)
water=rm.AtomObservation(ordinal=5,atom_id='w1',model=1,label_asym_id='W',entity_id='EW',entity_type='water',ccd='HOH',label_seq_id=None,auth_asym_id='W',auth_seq_id=None,label_atom_id='O')
probe('pure_DTO_empty_label_comp_id_is_validationerror', lambda:rm.AtomObservation(**{**poly.model_dump(), 'ccd':''}).model_dump())
sp=tab(id=('1',),label_asym_id=('A',),label_seq_id=('1',),pdb_model_num=('2',))
probe('O2_model_not_present_in_source_returns_zero_intersection',lambda:rm.compute_special_position_summary(categories={'_pdbx_struct_special_symmetry':sp},atoms_by_ordinal={0:poly},atom_decisions_by_ordinal={0:decisions[0]}).model_dump())
tokens=(('id','c1'),('ptnr1_label_asym_id','A'))
rowkeys={}
for category in ('struct_conn','_struct_conn'):
    expected=H({'kind':'receptor-materialization-source-row','version':'1.0','source_context_key':'a'*64,'category':category,'ordinal':0,'tokens':[{'tag':t,'token':v} for t,v in tokens]})
    actual=rm.compute_row_key(source_context_key='a'*64,category=category,ordinal=0,tokens=tokens)
    assert expected==actual
    rowkeys[category]=actual
observed['NA_same_tokens_different_category_namespace']={'rowkeys':rowkeys,'different':rowkeys['struct_conn']!=rowkeys['_struct_conn'],'independent_envelope_recomputation_matches':True,'callsite_actual_category':'_struct_conn'}
print(json.dumps({'code_commit':'3390550c2c8c3b7b9d7921f9e4acc47266ffefb7','native_executed':False,'pytest_executed':False,'optimized':not __debug__,'python':sys.version,'observed':observed},indent=2))
