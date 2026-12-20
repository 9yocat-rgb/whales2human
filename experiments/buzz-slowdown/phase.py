"""T-402. Can the first bin expose an ending's position on the clock?"""
import argparse
import csv
import hashlib
import io
import zipfile
from collections import Counter, defaultdict
from pathlib import Path


def ms(x):
    return round(float(x) * 1000)


def inspect(path, transfer=False):
    if hashlib.sha256(path.read_bytes()).hexdigest() != (
            "2b11e1a81e552916a49a3a494ad588dddaa992a8d728b25bd2f1cdc9897b7be5"):
        raise ValueError("Expected S101B Data Sheet 1")

    groups = defaultdict(list)
    status = defaultdict(Counter)
    with zipfile.ZipFile(path) as book:
        def rows(table):
            blank = 0
            with book.open(f"IsojunnoMiller_2018_{table}.csv") as csvfile:
                for r in csv.DictReader(io.TextIOWrapper(csvfile)):
                    tag = r["ind"]
                    if tag == "NA" and all(v == "NA" for k, v in r.items() if k):
                        blank += 1
                        continue
                    if transfer or not tag.startswith(("sw17_182", "sw17_186")):
                        yield tag, ms(r["sfromtot"]), ms(r["duration"]), r[""]
            print(table, "empty records", blank)

        widths = defaultdict(list)
        for tag, start, width, _ in rows("ltab"):
            widths[tag, start].append(width)
        for tag, start, duration, key in rows("btab"):
            s = status[tag]
            s["marks"] += 1
            first = widths.get((tag, start), [])
            if len(first) != 1:
                s["ambiguous" if first else "no_bin"] += 1
                continue
            w = first[0]
            if widths.get((tag, start + w)) != [500] or w + 500 > duration + 10:
                s["no_full_second_bin"] += 1
                continue
            groups[tag].append((start, duration, w, key))
            s["scored"] += 1

    totals = defaultdict(Counter)
    for tag in sorted(status):
        s = status[tag]
        seq = sorted(groups[tag])
        if len(seq) == 1:
            s["singleton"] += 1
        for (_, length, w, key), (_, _, placebo, _) in zip(seq, seq[1:] + seq[:1]):
            expected = 10 + length % 500
            if w != expected:
                s["wrong"] += 1
                print("wrong", key, w, expected)
            s["rotated_right"] += placebo == expected
            s["off_tenth"] += length % 100 != 0
            if length > 9900:
                s["at_risk"] += 1
                s["end"] += length <= 10000
                for label, width in [("actual", w), ("rotated", placebo)]:
                    if width == 10:
                        s[label + ("_hit" if length <= 10000 else "_false")] += 1
        group = ("train" if tag.startswith("sw05_199") else
                 "test" if tag.startswith(("sw17_182", "sw17_186")) else "other")
        totals[group].update(s)
        totals[group]["tags"] += 1
        print(tag, dict(s))
    for group, s in sorted(totals.items()):
        print(group, dict(s))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sheet", type=Path)
    parser.add_argument("--all", action="store_true", help="include the two test encounters")
    args = parser.parse_args()
    inspect(args.sheet, args.all)
