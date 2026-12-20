"""Check the annotated run on the other three hydrophones of each buoy."""
import argparse
from collections import defaultdict
import hashlib
from pathlib import Path
from runpy import run_path

import h5py
import numpy as np
from scipy import signal
import soundfile as sf

HERE = Path(__file__).parent
audit = run_path(str(HERE/"audit.py"))
reader = run_path(str(HERE.parent/"lead_download.py"))
delay = run_path(str(HERE.parent/"lead_local.py"))["delay"]


def recordings(root, local):
    name = reader["FILES"][0][0]
    hashes = {k: v for v, k in (s.split() for s in (HERE/"local.sha256").read_text().splitlines())}
    src = None
    for b in "BCD":
        dest = root/f"wait-local-{b}.npy"
        if dest.exists():
            data = np.load(dest, allow_pickle=False)
        else:
            if src is None:
                src = root/name if local else reader["Archive"](name)
            with h5py.File(src, "r") as f:
                group = f[f"recorders/Rec-{b}/channels"]
                chans = [group["Tetra-"+k] for k in ("A", "B", "C", "Top")]
                data = np.array([ch[157300000:158200000] if local else src.piece(ch, 1573, 9)
                                 for ch in chans], dtype="<f4")
        assert data.shape == (4, 900000) and hashlib.sha256(data).hexdigest() == hashes[dest.name]
        if not dest.exists():
            with dest.open("xb") as out:
                np.save(out, data, allow_pickle=False)
        yield b, data


def inspect(root, log, local):
    files, rows = audit["read_log"](log)
    clip, = [name for name in files if name.endswith(".wav")]
    audit["check"](root/clip)
    paths = defaultdict(set)
    for status, a, b, *marks in rows[clip]:
        assert status == "scored"
        paths[a].update(marks[:4])
        paths[b].update(marks[4:])
    a, b = [sorted(paths[k]) for k in sorted(paths)]
    assert len(a) == 8 and len(b) == 7
    # S87M starts at 1325.14030 s, downloaded S09 slice at 1573 s.
    origin = 24785970
    sos = signal.butter(4, [4000, 20000], "band", fs=100000, output="sos")
    clip_data, fs = sf.read(root/clip, start=origin, frames=900000)
    assert fs == 100000
    for i, (buoy, data) in enumerate(recordings(root, local)):
        raw = signal.sosfilt(sos, data)
        x = signal.sosfilt(sos, clip_data[:, i+1])[100000:-100000]
        y = raw[3, 99900:800100]
        sums = np.r_[0, np.cumsum(y*y)]
        norm = np.sqrt((sums[len(x):]-sums[:-len(x)])*(x@x))
        score = signal.correlate(y, x, mode="valid", method="fft")/norm
        offset = score.argmax()-100
        print(buoy, "offset in samples, correlation", offset, round(score.max(), 6))
        if abs(offset) > 1 or score.max() < .95:
            continue
        times = [2*p[i]-origin+offset for p in a+b]
        lag, ok = np.array([[delay(raw[3], y, t) for y in raw[:3]] for t in times]).transpose(2, 0, 1)
        sep = abs(np.median(lag[:8], axis=0)-np.median(lag[8:], axis=0))
        spread = np.maximum(np.ptp(lag[:8], axis=0), np.ptp(lag[8:], axis=0))
        passed = ok.all() and max(spread) <= 6 and max(sep) >= 10
        print("usable of 45, spread and contrast (us), passed", int(ok.sum()),
              spread*10, sep*10, bool(passed))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("log", type=Path)
    parser.add_argument("--local", action="store_true", help="use full local S09 HDF5")
    args = parser.parse_args()
    inspect(args.root, args.log, args.local)
