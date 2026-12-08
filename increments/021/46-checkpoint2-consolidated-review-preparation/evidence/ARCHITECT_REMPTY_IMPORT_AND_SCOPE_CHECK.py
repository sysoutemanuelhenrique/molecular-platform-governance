"""Read-only import/AST verification; no native Gemmi or pytest execution.
Usage: python -B [this file] [external exact-code/src]
"""
import ast,hashlib,importlib.abc,json,pathlib,sys
sys.dont_write_bytecode=True
src=pathlib.Path(sys.argv[1]).resolve()
source=src/'molecular/receptor_parsing.py'
if hashlib.sha256(source.read_bytes()).hexdigest()!='16afcc43051468c6439695c646340cdd0dde7fbdda0d8c58455368848fb4dd63':
    raise SystemExit('Unexpected source identity')
tree=ast.parse(source.read_text())
fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='_build_atom_observations')
trs=[n for n in ast.walk(fn) if isinstance(n,ast.Try)]
if len(trs)!=1:raise SystemExit('Unexpected number of try boundaries')
t=trs[0]
if len(t.body)!=1 or len(t.handlers)!=1:raise SystemExit('Constructor boundary widened')
call=t.body[0].value
if not (isinstance(call,ast.Call) and ast.unparse(call.func)=='rm.AtomObservation'):raise SystemExit('Not the expected constructor')
h=t.handlers[0]
if ast.unparse(h.type)!='_PydanticValidationError':raise SystemExit('Wrong exception class')
if not (len(h.body)==1 and isinstance(h.body[0],ast.Raise) and isinstance(h.body[0].cause,ast.Name) and h.body[0].cause.id==h.name):raise SystemExit('Cause not preserved')
attempts=[]
class BlockOptionals(importlib.abc.MetaPathFinder):
    def find_spec(self,fullname,path=None,target=None):
        if fullname.split('.')[0] in ('gemmi','rdkit'):
            attempts.append(fullname)
            raise ModuleNotFoundError('Optional native module blocked by read-only import check: '+fullname)
sys.meta_path.insert(0,BlockOptionals())
sys.path.insert(0,str(src))
import molecular.receptor_parsing
import molecular.receptor_materialization
if attempts:raise SystemExit('Pure import attempted optional native dependency')
print(json.dumps({'code_commit':'856bcc5ac377f619febf7fc58643b50506303ef1','python':sys.version,'optimized':not __debug__,'ast_constructor_only_boundary':True,'caught_type':'pydantic.ValidationError','cause_preserved':True,'optional_import_attempts':attempts,'native_gemmi_executed':False,'pytest_executed':False},indent=2))
