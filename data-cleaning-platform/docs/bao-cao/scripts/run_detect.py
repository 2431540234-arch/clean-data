import sys; sys.stdout.reconfigure(encoding="utf-8")
import json, sys, time
from pathlib import Path
sys.path.insert(0, ".")
from app.services.ingestion.reader import read_dataset_file
from app.services.profiling.profiler import profile_dataframe
from app.services.detectors import run_all_detectors

out = {}
for path in sys.argv[2:]:
    p = Path(path)
    res = read_dataset_file(p.read_bytes(), p.name)
    df = res.frame if hasattr(res, "frame") else res.dataframe
    t0 = time.perf_counter()
    prof = profile_dataframe(df)
    t1 = time.perf_counter()
    types = {c.column_name: c.inferred_type for c in prof}
    issues = run_all_detectors(df, types)
    t2 = time.perf_counter()
    out[p.name] = {
        "rows": len(df), "cols": len(df.columns), "types": types,
        "profile_ms": round((t1-t0)*1000,1), "detect_ms": round((t2-t1)*1000,1),
        "columns": [{"name": c.column_name, "type": c.inferred_type, "null": c.null_count, "unique": c.unique_count, "min": c.min_value, "max": c.max_value, "mean": c.mean_value, "fmt": c.detected_format} for c in prof],
        "issues": [{"type": i.issue_type, "kind": i.extra.get("kind"), "column": i.column, "severity": i.severity,
                    "n": len(i.affected_row_indices), "rows": i.affected_row_indices[:12],
                    "examples": i.extra.get("examples", [])[:3], "message": i.message} for i in issues],
    }
Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for name, r in out.items():
    print(f"== {name}: {r['rows']} dòng x {r['cols']} cột; profile {r['profile_ms']}ms detect {r['detect_ms']}ms; {len(r['issues'])} issue")
    for i in r["issues"]:
        print(f"  [{i['severity']:6}] {i['type']:14} {i['kind']:26} {str(i['column']):14} n={i['n']:<3} rows={i['rows']} ex={i['examples']}")
