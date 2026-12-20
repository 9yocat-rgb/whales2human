"""T01 / #333 post hoc checks. Rebuild #100 and the transfer from two raw tables."""
import argparse
import csv
from collections import Counter
import hashlib
from itertools import product
from pathlib import Path

import numpy as np
import rdata

S23 = "a799d02b8ef790b66005969f33911f926817a714216d50e3bd691a710e8e6797"
S160W = "aba021b76f73f759ac98bc435e85faaca4320812a3526502917365b6cbdbd7b8"
TRAIN = "241a 241b 243a 244a 245a 248b 250a 259a 259b".split()
TEST = ["255b", "255c", "255d"]


def load(csv_path, r_path):
    if (hashlib.sha256(csv_path.read_bytes()).hexdigest() != S23 or
            hashlib.sha256(r_path.read_bytes()).hexdigest() != S160W):
        raise ValueError("Check S23 and S160W hashes")
    # Each array has columns for clock (s), depth, mark, strokes and source locator.
    starts = {"199a": 47147, "199b": 52995, "199c": 61032}
    data = {k: [] for k in starts}
    with csv_path.open(newline="") as src:
        for i, row in enumerate(csv.DictReader(src), 2):
            k = row["tagid"].removeprefix("sw05_")
            if k in starts:
                t = starts[k] + round(float(row["sfromtot"]))
                data[k].append([t, float(row["depth"]), int(row["buzz"]), np.nan, i])
    raw = rdata.read_rda(r_path)
    f = raw["mtab"]
    for k in TRAIN + TEST:
        mask = (f.ind == "sw19_" + k) & raw["fitBool_baseline"]
        x = f.loc[mask, ["datetime", "depth_first", "BUZZ_pres", "fluken"]]
        data[k] = np.column_stack((x.to_numpy(dtype=float), np.flatnonzero(mask) + 1))
        data[k][:, 0] = np.round(data[k][:, 0], 3)
    return {k: np.asarray(v) for k, v in data.items()}


def windows(track, past, ahead):
    n = past + ahead
    for i in np.flatnonzero(np.isclose(track[n:, 0] - track[:-n, 0], n*60, rtol=0)):
        yield i + past


def cases(data, keys):
    """Match donor bins backwards by elapsed seconds, independent of clock phase."""
    for k in keys:
        b = data[k]
        other = [a for a in keys if a != k]
        for j in windows(b, 2, 2):
            t, z = b[j, :2]
            if z < 50:
                continue
            donors, layers, flags = [], [], []
            for name in other:
                a = data[name]
                lag = t - a[1:, 0]  # end of each candidate minute
                hit = np.flatnonzero((lag >= 60) & (lag < 120) & (np.diff(a[:, 0]) == 60))
                if hit.size == 1:
                    i = hit[0]
                    donors.append((name, i))
                    layers.append(a[i:i+2, 1].mean())
                    flags.append(a[i, 2])
            if sorted(flags) != [0, 1]:
                continue
            delta = z - b[j-2, 1]
            p = max(0, z + delta/2)
            steps = np.clip(np.array(layers) - p, -10, 10)
            if np.ptp(steps) >= 10:
                yield k, j, donors, flags.index(1), np.array(layers), p + steps


def direction(data, rows, end=0):
    eligible, selected, ties = Counter(), Counter(), 0
    shared, buzz, blind, retained = [], [], [], []
    for k, j, _, pos, layers, choices in rows:
        b = data[k]
        target = b[j+2, 1]
        shared.append(abs(choices.mean() - target))
        buzz.append(abs(choices[pos] - target))
        if j < end+2 or b[j, 0] - b[j-end-2, 0] != 60*(end+2):
            continue
        z = b[j-end, 1]
        delta = z - b[j-end-2, 1]
        allowed = delta * (layers - z) <= 0
        eligible[int(allowed.sum())] += 1
        if allowed[pos]:
            selected[int(allowed.sum())] += 1
            if delta == 0:
                ties += 1
                continue
            guess = np.argmin(layers) if delta > 0 else np.argmax(layers)
            blind.append(abs(choices[guess] - target))
            retained.append((pos == guess, buzz[-1]))
    print("informative / Shared / Buzz", len(rows), np.mean(shared), np.mean(buzz))
    print("lookback", end, "allowed", dict(eligible), "retained", dict(selected),
          "zero motion", ties, "agree", sum(x[0] for x in retained), "/", len(blind))
    if blind:
        print("MAE direction / Buzz on moving subset", np.mean(blind),
              np.mean([x[1] for x in retained]))


def state(a, j):
    z = a[j, 1]
    return [z/200, (z-a[j-1, 1])/50, (z-a[j-2, 1])/100, (z-a[j-5, 1])/200,
            a[j-2:j, 3].sum()/10, a[j-2:j, 2].mean()]


def history(data, rows, details):
    train = np.array([state(a, j) + [a[j+2, 1]-a[j, 1], a[j, 2]]
                      for k in TRAIN for a in [data[k]] for j in windows(a, 5, 2)])
    assert np.isfinite(train).all()
    print("history training", len(train))

    def nearest(key, j):
        a = data[key]
        assert j >= 5 and a[j, 0] - a[j-5, 0] == 300
        d = np.linalg.norm(train[:, :6] - state(a, j), axis=1)
        return train[np.argsort(d, kind="stable")[:50]]

    scores, cycles = [], []
    for k in TEST:
        group, labels = [], []
        for tag, j, donors, pos, layers, original in rows:
            if k != tag:
                continue
            b = data[k]
            y = b[j+2, 1]
            p = max(0, b[j, 1] + np.median(nearest(k, j)[:, 6]))
            choices = p + np.clip(layers - p, -10, 10)
            counts = np.array([nearest(*d)[:, 7].sum() for d in donors])
            odds = (1 + counts) / (51 - counts)
            weighted = choices @ odds / odds.sum()
            likely = choices[counts.argmax()] if counts[0] != counts[1] else choices.mean()
            guesses = np.array([p, weighted, choices[pos], choices.mean(), likely])
            end = b[j+2, 0] if k == "255d" else data["255d"][dict(donors)["255d"]+1, 0]
            kept = end <= data["255d"][-1, 0] - 1800
            gain = abs(original.mean() - y) - abs(original[pos] - y)
            scores.append([TEST.index(k), b[j, 0]//900, kept, gain, *abs(guesses - y)])
            group.append(abs(choices - y))
            labels.append(pos)
            if details:
                print("audit", int(b[j, 4]), *(int(data[a][i, 4]) for a, i in donors),
                      pos, *original, y, *guesses)
        cycles.append([sum(cost[label] for cost, label in zip(group, np.roll(labels, i)))
                       for i in range(len(labels))])

    x = np.array(scores)
    print("n / original saving / MAEs own, context, buzz, equal, likely / context saving")
    for title, sub in [("all", x), ("trim", x[x[:, 2] == 1]), ("removed", x[x[:, 2] == 0]),
                       *(("omit "+k, x[x[:, 0] != i]) for i, k in enumerate(TEST))]:
        print(title, len(sub), *sub[:, 3:].mean(axis=0), np.mean(sub[:, 5] - sub[:, 6]))
    gain = x[:, 5] - x[:, 6]
    drops = [gain[x[:, 1] != q].mean() for q in set(x[:, 1])]
    better = sum(sum(c) <= x[:, 6].sum() + 1e-9 for c in product(*cycles))
    print("drop quarter", min(drops), max(drops), "rotation MAE / at least as good / total",
          sum(np.mean(c) for c in cycles)/len(x), better, np.prod(list(map(len, cycles))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("s23", type=Path)
    parser.add_argument("s160w", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    tracks = load(args.s23, args.s160w)
    direction(tracks, list(cases(tracks, ["199a", "199b", "199c"])))
    test = list(cases(tracks, TEST))
    direction(tracks, test)
    direction(tracks, test, 3)
    history(tracks, test, args.details)
