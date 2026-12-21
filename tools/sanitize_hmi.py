"""Removes what a Nextion Editor project keeps of deleted content.
Usage: python sanitize_hmi.py FILE.HMI   (edited in place; close it in Nextion Editor first)

The Editor never erases removed pages, pictures or texts: the bytes stay in the file. This zeroes
every byte that belongs to no live section. Needs nextion-hmi-writer (MIT) next to this script or
on PYTHONPATH: it provides research/nextion_hmi_binary.py."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "nextion-hmi-writer"))
from research import nextion_hmi_binary as h

path = Path(sys.argv[1])
f = h.parse_container(path.read_bytes())
dead = 0
for s in f.sections:
    if not s.is_live:      # keep the record as the Editor wrote it, blank its bytes
        s.data = bytes(s.size)
        dead += 1
clean = bytearray(f.total_size)
f.gap = bytes(clean)
# write dead records first so that live data wins where they overlap
order = list(f.sections)
out = bytearray(f.encode())
for s in order:
    if s.is_live:
        out[s.start:s.start + s.size] = s.data
path.write_bytes(bytes(out))
h.parse_container(path.read_bytes())
print("sanitized, deleted records blanked:", dead)
