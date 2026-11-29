"""Checks untyped escapes at the public boundary, at HEAD and parent (argv[1] = code root)."""
import sys, hashlib, traceback
root = sys.argv[1]
sys.path[:0] = [root + "/src", root + "/tests", "/tmp/nat/site"]
import test_receptor_parsing as T
from molecular.receptor_parsing import materialize_receptor_cif021
B = T._MINIMAL_CIF
def run(text):
    raw = text.encode(); ctx = T._cp2_source_context().model_copy(update={"raw_sha256": hashlib.sha256(raw).hexdigest(), "raw_size_bytes": len(raw)})
    return materialize_receptor_cif021(source_context=ctx, resolved_selection=T._cp2_resolution(), unaddressed_components="preserve", raw_bytes=raw)
cases = {
 "water-no-seq": B.replace("E2 polymer", "E2 polymer\nE4 water").replace("A E1\nB E2", "A E1\nB E2\nW E4").replace("MET 'L-peptide linking'", "MET 'L-peptide linking'\nHOH non-polymer").replace("ATOM 5 S SD . MET B E2 1 B 1 ? 1 9.000 9.000 9.000 1.00 12.00", "ATOM 5 S SD . MET B E2 1 B 1 ? 1 9.000 9.000 9.000 1.00 12.00\nHETATM 10 O O . HOH W E4 . W ? ? 1 5.000 5.000 5.000 1.00 20.00"),
 "atom-null-label-atom-id": B.replace("ATOM 4 N N  . ALA", "ATOM 4 N ?  . ALA"),
 "atom-null-asym": B.replace("ATOM 4 N N  . ALA A E1", "ATOM 4 N N  . ALA ? E1"),
 "atom-null-comp": B.replace("ATOM 4 N N  . ALA A E1", "ATOM 4 N N  . ? A E1"),
}
for k, t in cases.items():
    try:
        run(t); print(k, "ACCEPTED")
    except BaseException as e:
        tb = traceback.extract_tb(e.__traceback__)
        print(k, type(e).__module__ + "." + type(e).__name__, getattr(e, "code", None), getattr(e, "phase", None), "| raised in", tb[-1].name, "| via", [f.name for f in tb if "receptor_" in f.filename][-3:], "|", str(e).splitlines()[0][:100])
