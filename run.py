"""Checks the practice data and input validation. Run from any folder: python run.py"""
import csv
from pathlib import Path

OUT = Path(__file__).resolve().parent
SRC = OUT.parent / "01_Input_Files" / "practice-data.csv"
IN = ["reset", "enable", "input_a", "input_b"]

def evaluate(row):
    for f in IN:
        v = (row.get(f) or "").strip()
        if v == "": return f"ERROR missing {f}"
        if v not in ("0", "1"): return f"ERROR invalid {f}={v}"
    reset, enable, a, b = (int(row[f]) for f in IN)
    return str(int(not reset and enable and a and b))

def write(name, header, rows):
    with open(OUT / name, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)

with open(SRC, newline="") as fh:
    data = list(csv.DictReader(fh))
rows = []
for r in data:
    obs = evaluate(r)
    rows.append([r["case_id"], *(r[f] for f in IN), r["expected_output"], obs,
                 "PASS" if obs == r["expected_output"] else "FAIL"])
    print(*rows[-1])
print(sum(x[-1] == "PASS" for x in rows), "of", len(rows), "rows passed")
write("digital_controller_output.csv",
      ["case_id", *IN, "expected_output", "observed_output", "verification_status"], rows)

base = next(r for r in data if r["case_id"] == "T08")
results = []
for tid, name, change, exp in [
    ("T01", "Normal input", {}, "1"),
    ("T02", "Missing or empty input", {"input_b": ""}, "ERROR missing input_b"),
    ("T03", "Constraint violation", {"input_a": "2"}, "ERROR invalid input_a=2"),
    ("T04", "Reset overrides enable (synthetic)", {"reset": "1"}, "0")]:
    row = {**base, **change}
    obs = evaluate(row)
    status = "PASS" if obs == exp else "FAIL"
    results.append([tid, name, exp, obs, status, "validation-log.txt"])
    print(tid, " ".join(f"{f}={row[f]}" for f in IN), "| expected", exp, "| observed", obs, "|", status)
write("validation_results.csv",
      ["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"], results)
