"""Focused pure production calls outside repository. Not native/Windows qualification."""
import importlib.abc,importlib.metadata,json,sys
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
class BlockOptionals(importlib.abc.MetaPathFinder):
 def find_spec(self,fullname,path=None,target=None):
  if fullname.split('.')[0] in {'gemmi','rdkit'}:raise ModuleNotFoundError('Optional engine blocked for pure receipt probe')
sys.meta_path.insert(0,BlockOptionals())
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(sys.argv[1])/'src'))
from molecular import receptor_materialization_registry as reg
from molecular import receptor_materialization_service as svc
connections=(NS(action='omit',reason='both-removed',conn_type_token='metalc'),NS(action='omit',reason='whole-partner-removed-metalc',conn_type_token='metalc'))
summary=reg.compute_summary(model=1,atoms=(),occurrences=(),connections=connections,categories=(),exclusions=(),outside=())
missing=importlib.metadata.PackageNotFoundError('molecular-platform')
with patch.object(svc.importlib.metadata,'version',side_effect=missing):
 try:svc._application_version()
 except svc.rm.MaterializationConfigurationError as e:
  version_error=dict(code=e.code,phase=e.phase,cause_preserved=e.__cause__ is missing)
interruptions=[]
for error in [KeyboardInterrupt('same-instance'),SystemExit(17)]:
 def body():raise error
 try:svc._guarded(None,None,body)
 except BaseException as e:interruptions.append(dict(kind=type(e).__name__,same_instance=e is error,system_exit_code=getattr(e,'code',None)))
print(json.dumps(dict(source_commit='382bde46f0465f8b3593387048ce870bf242bb8d',python=sys.version,optional_modules_loaded=[k for k in sys.modules if k.split('.')[0] in {'gemmi','rdkit'}],pure_call_only=True,native_materialization_executed=False,windows_executed=False,summary_two_omitted_metalc_lines=dict(omitted_connection_count=summary.omitted_connection_count,omitted_metalc_count=summary.omitted_metalc_count,observed_meaning='counts only whole-partner-removal reason, not all omitted metalc rows; contract interpretation remains for independent review'),application_version_absent=version_error,interruptions_without_resources=interruptions),indent=2))
