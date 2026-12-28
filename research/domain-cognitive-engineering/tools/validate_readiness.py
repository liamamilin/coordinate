#!/usr/bin/env python3
"""Check explicit resource-mapping readiness records, not evidence truth."""
import argparse
import json
from pathlib import Path

CONF = {"documented", "tested", "unknown", "excluded"}
COMP = {"documented", "tested", "unknown", "conflict"}
TEST = {"passed", "failed", "pending"}

def evaluate(doc):
    errors = []
    def require(ok, msg):
        if not ok: errors.append(msg)
    def index(items, label):
        result = {}
        for item in items:
            key = item.get("id")
            require(isinstance(key, str) and bool(key), f"{label}: invalid ID")
            if not isinstance(key, str) or not key: continue
            require(key not in result, f"{label}: duplicate ID {key}")
            result[key] = item
        return result
    def refs(ids, lookup, label):
        require(isinstance(ids, list), f"{label}: expected list")
        if not isinstance(ids, list): return []
        require(len(ids) == len(set(ids)), f"{label}: duplicate reference")
        for key in ids: require(key in lookup, f"{label}: unknown reference {key}")
        return [lookup[k] for k in ids if k in lookup]
    def evidence(ids, label, level=None):
        found = refs(ids, ev, label)
        if level == "tested":
            require(any(e.get("kind") == "experiment" for e in found), f"{label}: experimental evidence required")
        elif level == "documented":
            require(bool(found), f"{label}: evidence required")
        return found
    require(doc.get("schema_version") == "0.1", "schema_version must be 0.1")
    require(bool(doc.get("model_ref")), "missing model_ref")
    ev = index(doc.get("evidence", []), "evidence")
    slots = index(doc.get("slots", []), "slots")
    resources = index(doc.get("resources", []), "resources")
    profiles = index(doc.get("profiles", []), "profiles")
    require(bool(profiles), "at least one profile required")
    for k,e in ev.items():
        require(e.get("kind") in {"document", "experiment"}, f"{k}: invalid kind")
        require(all(e.get(x) for x in ("source","scope","date")), f"{k}: source, scope, date required")
    for k,s in slots.items():
        require(all(s.get(x) for x in ("node","requirement","acceptance")), f"{k}: node, requirement, acceptance required")
    for k,r in resources.items():
        require(bool(r.get("mechanism")), f"{k}: mechanism required")
    edges = {}
    for m in doc.get("mappings", []):
        s,r = m.get("slot"),m.get("resource")
        key = (s,r)
        require(s in slots and r in resources, f"mapping {key}: bad endpoint")
        require(key not in edges, f"mapping {key}: duplicate")
        require(m.get("status") in CONF, f"mapping {key}: invalid status")
        require(bool(m.get("conditions")), f"mapping {key}: missing conditions")
        require(bool(m.get("scope")), f"mapping {key}: missing scope")
        evidence(m.get("evidence", []), f"mapping {key}", m.get("status"))
        edges[key] = m
    out = {}
    for name,p in profiles.items():
        require(bool(p.get("intent")), f"{name}: intent required")
        require(bool(p.get("limits")), f"{name}: limits required")
        required = p.get("required_slots",[])
        chosen = p.get("selected_resources",[])
        refs(required,slots,f"{name}: slots")
        refs(chosen,resources,f"{name}: resources")
        require(bool(required), f"{name}: no required slots")
        compat = p.get("compatibility",{})
        require(compat.get("status") in COMP, f"{name}: invalid compatibility")
        require(bool(compat.get("scope")), f"{name}: compatibility scope required")
        evidence(compat.get("evidence",[]),f"{name}: compatibility",compat.get("status"))
        tests = {}
        for t in p.get("acceptance",[]):
            sid = t.get("slot")
            require(sid in required, f"{name}: acceptance references nonrequired/unknown slot {sid}")
            require(sid not in tests, f"{name}: duplicate acceptance {sid}")
            require(t.get("status") in TEST, f"{name}: invalid acceptance")
            require(bool(t.get("scope")), f"{name}: acceptance scope required")
            evidence(t.get("evidence",[]),f"{name}: acceptance {sid}","tested" if t.get("status") in {"passed","failed"} else None)
            tests[sid] = t
        blocked, pending = [], []
        if compat.get("status") == "conflict":
            blocked.append("combination compatibility conflict")
        elif compat.get("status") != "tested":
            pending.append("combination compatibility not tested")
        for sid in required:
            candidates = [edges[(sid,r)] for r in chosen if (sid,r) in edges]
            supported = [m for m in candidates if m.get("status") in {"documented","tested"}]
            if not supported: blocked.append(f"{sid}: no supported selected mapping")
            elif not any(m["status"] == "tested" for m in supported): pending.append(f"{sid}: mapping not tested")
            t = tests.get(sid,{})
            if t.get("status") == "failed": blocked.append(f"{sid}: acceptance failed")
            elif t.get("status") != "passed": pending.append(f"{sid}: acceptance not passed")
        status = "blocked" if blocked else ("candidate" if pending else "verified_for_declared_scope")
        out[name] = {"status":status,"blocked":blocked,"pending":pending}
    if errors:
        return {"valid":False,"errors":errors,"profiles":{}}
    return {"valid":True,"errors":[],"profiles":out}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path)
    a=p.parse_args()
    try:
        data=json.loads(a.manifest.read_text(encoding="utf-8"))
        result=evaluate(data)
    except (OSError,ValueError,TypeError,AttributeError,KeyError) as exc:
        result={"valid":False,"errors":[str(exc)],"profiles":{}}
    print(json.dumps(result,indent=2,ensure_ascii=False))
    raise SystemExit(0 if result["valid"] else 1)

if __name__ == "__main__":
    main()
