"""Offline comparison utility; does not call models or certify independence."""
import argparse
import hashlib
import json
import secrets
from pathlib import Path

DIMENSIONS = ("structure", "problem_location", "evidence", "transfer", "action")

def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def write(path, data):
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def prepare(task, out):
    for k in ("intent", "scope", "evidence", "holdout", "budget", "model"):
        if not task.get(k):
            raise ValueError("Missing task field: " + k)
    out.mkdir(parents=True, exist_ok=False)
    common = {k: task[k] for k in ("intent", "scope", "evidence", "budget", "model")}
    common["output"] = "Same format: structure, problems, evidence, alternative mechanisms, action and acceptance criteria. Mark unknowns. Do not access holdout or other arm."
    prompts = {
        "B": "Organize a practical domain outline, explain relationships, dependencies, alternatives and steps; check claims against supplied evidence.",
        "S": "Identify cognitive seeds, grow nodes and relationships, calibrate against supplied evidence, then map resources and acceptance criteria."
    }
    for arm, instruction in prompts.items():
        write(out / (arm + "-input.json"), dict(common, method=instruction))
    write(out / "holdout.json", task["holdout"])
    write(out / "manifest.json", {"task_hash": digest(json.dumps(task, sort_keys=True, ensure_ascii=False)), "model": task["model"], "budget": task["budget"]})

def blind(folder, b, s):
    folder.mkdir(parents=True, exist_ok=False)
    pairs = [("B", b), ("S", s)]
    if secrets.randbelow(2):
        pairs.reverse()
    key = {}
    for label, (arm, value) in zip(("X", "Y"), pairs):
        if not value.strip():
            raise ValueError("Empty output")
        write(folder / (label + ".json"), {"output": value, "sha256": digest(value)})
        key[label] = arm
    write(folder / "PRIVATE-key.json", key)

def score(records):
    if set(records) != {"X", "Y"}:
        raise ValueError("Expected X and Y")
    result = {}
    for label, record in records.items():
        if set(record) != set(DIMENSIONS):
            raise ValueError("Expected all five dimensions")
        values = []
        for dim in DIMENSIONS:
            item = record[dim]
            n = item["score"]
            if n is not None and (type(n) is not int or not 0 <= n <= 4):
                raise ValueError("Score must be integer 0–4 or null")
            if not isinstance(item.get("reason"), str) or not item["reason"].strip():
                raise ValueError("Every score requires a reason")
            if n is not None:
                values.append(n)
        result[label] = {"rated": len(values), "subtotal": sum(values), "total": sum(values) if len(values) == 5 else None}
    return result

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("prepare"); a.add_argument("task", type=Path); a.add_argument("out", type=Path)
    a = sub.add_parser("blind"); a.add_argument("b", type=Path); a.add_argument("s", type=Path); a.add_argument("out", type=Path)
    a = sub.add_parser("score"); a.add_argument("ratings", type=Path)
    args = parser.parse_args()
    if args.cmd == "prepare":
        prepare(json.loads(args.task.read_text(encoding="utf-8")), args.out)
    elif args.cmd == "blind":
        blind(args.out, args.b.read_text(encoding="utf-8"), args.s.read_text(encoding="utf-8"))
    else:
        print(json.dumps(score(json.loads(args.ratings.read_text(encoding="utf-8"))), indent=2))

if __name__ == "__main__":
    main()
