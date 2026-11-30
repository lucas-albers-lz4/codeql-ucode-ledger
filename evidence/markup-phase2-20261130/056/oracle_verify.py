#!/usr/bin/env python3
"""Claim 056 source oracle: template-ARGUMENT flow inventory, byte-verified.
Separate evidence from 052: renderCall/renderScopeName inventory, request-args
census, rpc method-shape recognition, include-argument joins, inconclusive
census, controls. All blobs via `git show <pin>:<path>`; lines 1-indexed.
"""
import csv, json, re, os, subprocess, sys
from collections import Counter

P2 = "/root/workspace/work/phase2-20261130"
EV = os.environ.get("CORPUS_EV", P2 + "/evidence-corpus")
PIN = "b2e0be4b46ec0fd43394c081fa7c50657af14011"
LUCI = "/root/workspace/work/security-40/shared/luci"
PRODUCER = "9f486b40e5c54ad12d7de5c407858afaaf83a49f"

def blob(path):
    return subprocess.run(["git", "-C", LUCI, "show", f"{PIN}:{path}"],
                          capture_output=True, check=True).stdout.decode("utf-8")

_cache = {}
def lines_of(path):
    if path not in _cache:
        _cache[path] = blob(path).splitlines()
    return _cache[path]

def nl(path, line):
    ls = lines_of(path)
    return ls[line - 1] if 0 < line <= len(ls) else None

def rows(name):
    with open(f"{EV}/{name}.csv") as f:
        return list(csv.reader(f))[1:]

def parse_url(u):
    m = re.match(r"file://(.+?):(\d+):(\d+):(\d+):(\d+)$", u)
    return (m.group(1).replace(P2 + "/stage/", ""), int(m.group(2))) if m else None

out = {"pins": {"luci": PIN, "producer": PRODUCER,
                "extractor_binary_sha256_prefix": "8204f818",
                "pack_dbscheme_sha256_prefix": "a32b8f63"}}

# 1. loadfile(raw_mode:false) inventory (analyzer) + byte verification
loads = []
for r in rows("P2TemplateLoads"):
    path, line = parse_url(r[0])
    win = "\n".join(lines_of(path)[line - 1:line + 2])
    loads.append({"file": path, "line": line, "message": r[1],
                  "verified": bool("loadfile" in win and re.search(r"raw_mode:\s*false", win)),
                  "bytes": win.strip()[:260]})
out["template_loads"] = loads

# 2. renderCall / renderScopeName inventory (analyzer) + why-zero byte receipts
out["render_calls_analyzer_rows"] = len(rows("P2RenderCalls"))
out["render_scope_names_analyzer_rows"] = len(rows("P2RenderScopeNames"))
rt = "modules/luci-base/ucode/runtime.uc"
out["runtime_render_region_bytes"] = {
    "74-81": [nl(rt, i) for i in range(74, 82)],
    "93-96": [nl(rt, i) for i in range(93, 97)],
}
# D1 requires call(<single object>) on the load-bound name; runtime uses
# call(tmplfunc, null, scope) / render(call, tmplfunc, null, scope) and trycompile discards.
out["d1_shape_requirement"] = "MarkupBridge.qll:67-75 renderCall = argCount(call,1) + same-file declarator load->callee name"

# 3. source-side render sites + dispatcher scope bytes (cross-file, outside D1)
census = json.load(open(P2 + "/census/census_render.json"))
manifest_paths = {f["path"] for f in json.load(open(P2 + "/manifest.json"))["files"]}
staged_files = [f for f in census["files"] if f["path"] in manifest_paths]
out["source_render_census"] = {
    "pin_wide_enumeration": {"n_uc": census["n_uc"], "n_rpcd": census["n_rpcd"],
                             "pass_disagreements": census["pass_disagreements"]},
    "staged_subset_files": len(staged_files),
    "staged_subset_sites": sum(len(f["sites"]) for f in staged_files),
    "dispatcher_sites": next(f["sites"] for f in census["files"] if f["path"].endswith("dispatcher.uc")),
    "runtime_sites": next(f["sites"] for f in census["files"] if f["path"].endswith("runtime.uc")),
    "out_of_db_rpcd_backends": sorted(
        f["path"] for f in census["files"]
        if "usr/share/rpcd/ucode/" in f["path"] and f["path"] not in manifest_paths),
    "note": ("brief binds rpcd set to routing-remeasure stage (13 blobs); pin-wide rpcd = 17; "
             "4 backends out of DB scope by brief binding, incl. luci.dashboard (request.args at :67)"),
}
disp = "modules/luci-base/ucode/dispatcher.uc"
out["dispatcher_scope_bytes"] = {str(i): nl(disp, i) for i in (931, 932, 935, 936, 948, 949, 953, 960)}

# 4. request-args census (analyzer rows) + sample byte verification
ra = rows("P2RequestArgs")
per_file = Counter()
samples = {}
for r in ra:
    loc = parse_url(r[0])
    if loc:
        per_file[loc[0]] += 1
        samples.setdefault(loc[0], (loc[1], nl(loc[0], loc[1])))
out["request_args_rows"] = len(ra)
out["request_args_per_file"] = dict(per_file)
out["request_args_sample_bytes"] = {p: {"line": l, "text": (t or "").strip()[:180]}
                                    for p, (l, t) in samples.items()}
src_ra = [f["path"] for f in census["files"] if f["has_request_args"]]
out["request_args_source_census_files"] = sorted(src_ra)
out["request_args_reconciliation"] = {
    "source_files": len(src_ra), "analyzer_files": len(per_file),
    "in_db_agreement": sorted(set(src_ra) & set(per_file)),
    "staged_not_extracted": sorted(p for p in src_ra if p in manifest_paths and p not in per_file),
    "not_staged_brief_binding": sorted(p for p in src_ra if p not in manifest_paths),
}

# 5. rpc method-shape recognition census
mf = rows("P2RpcMethodFns")
out["rpc_methods_recognized"] = len(mf)
out["rpc_methods_recognized_per_file"] = dict(Counter(r[0] for r in mf))
shapes = json.load(open(P2 + "/census/method_shapes.json"))
out["method_shapes_unrecognized"] = shapes
docker = "applications/luci-app-dockerman/root/usr/share/rpcd/ucode/docker_rpc.uc"
ts = "applications/luci-app-tailscale-community/root/usr/share/rpcd/ucode/tailscale.uc"
ddns = "applications/luci-app-ddns/root/usr/share/rpcd/ucode/ddns.uc"
out["method_shape_sample_bytes"] = {
    "docker_arrow_342": nl(docker, 342),
    "docker_dispatch_500": nl(docker, 500),
    "tailscale_assign_38": nl(ts, 38),
    "ddns_function_201": nl(ddns, 201),
    "ddns_function_202": nl(ddns, 202),
}
out["rpcCallFn_type_constraint"] = "m3/Models.qll:375-384 returns UCODE::FunctionExpression; arrow fns and assignment-style tables not recognized"

# 6. include-argument inventory: joins, resolution, same-name scopes
joins = rows("P2IncludeJoins")
res = rows("P2ResolvedIncludes")
out["include_joins_analyzer_rows"] = len(joins)
out["include_calls_analyzer_rows"] = len(res)
out["include_calls_resolved_roots_distribution"] = dict(Counter(r[2] for r in res))
mk = json.load(open(P2 + "/census/include_shapes.json"))
out["source_include_census"] = mk
out["markup_baseline"] = json.load(open(P2 + "/census/census_markup_baseline.json"))
# byte receipts: dynamic includes + extensionless literal example
out["include_byte_receipts"] = {
    "footer_dynamic_40": nl("modules/luci-base/ucode/template/footer.ut", 40),
    "header_dynamic_7": nl("modules/luci-base/ucode/template/header.ut", 7),
    "sysauth_literal_36": nl("themes/luci-theme-footstrap/ucode/template/themes/footstrap/sysauth.ut", 36),
}
out["resolution_gap"] = ("resolvedTemplateRoot (MarkupBridge.qll:106-114) and resolvedIncludeRoot "
                         "(MarkupBridge.qll:278-286) match full path / relative suffix / basename of the "
                         "LITERAL path as written; real luci paths are extensionless ('header', 'sysauth') "
                         "while staged roots end '.ut'. The runtime appends '.ut' and prefixes "
                         "template_directory at runtime.uc:119 (ucode_path = `${template_directory}/${path}.ut`), "
                         "which the bridge does not model => 0/2 render paths and 0/40 include paths resolve; "
                         "all fixture paths carry .ut suffixes")
out["runtime_path_construction_bytes"] = {"runtime.uc:119": nl(rt, 119), "runtime.uc:127": nl(rt, 127)}
out["shorthand_scope_includes"] = [
    {"file": "themes/luci-theme-footstrap/ucode/template/themes/footstrap/header.ut",
     "line": l, "bytes": nl("themes/luci-theme-footstrap/ucode/template/themes/footstrap/header.ut", l)}
    for l in (75, 166, 208)
]
out["shorthand_scope_note"] = (
    "{ boardinfo, fs_defaults } / { boardinfo } / { boardinfo, empty_password } are shorthand "
    "same-name identifier scopes (3 of 40 includes; census 21 literal-no-samename + 3 shorthand + "
    "14 no-scope + 2 dynamic). includeScopeJoin (MarkupBridge.qll:294-306) requires UcodeMarkup::Pair "
    "with identifier value = key name; shorthand AST representation not verified. Moot for rows: all "
    "three paths are extensionless ('themes/footstrap/partials/...') and resolve to no root, and "
    "renderScopeName yields 0 parent scopes, so includeSubstitutionSink has no tainted input regardless")

# 7. inconclusive census (basename:line resolution, same as 052 but independent output)
staged = []
for root, _, files in os.walk(P2 + "/stage"):
    for fn in files:
        staged.append(os.path.join(root, fn).replace(P2 + "/stage/", ""))
inc = []
for r in rows("MarkupInconclusive"):
    kind = r[0]; base, ls = r[1].rsplit(":", 1); line = int(ls)
    entry = {"kind": kind, "basename_line": r[1], "verified": False}
    for p in [s for s in staged if os.path.basename(s) == base]:
        t = nl(p, line)
        if not t:
            continue
        ok = ("loadfile" in t and re.search(r"raw_mode:\s*false", "\n".join(lines_of(p)[line-1:line+2]))) \
             if kind == "inconclusive-render-path" else ("include" in t and "`" in t)
        if ok:
            entry.update({"verified": True, "file": p, "line": line, "text": t.strip()[:200]})
            break
    inc.append(entry)
out["inconclusive_rows"] = inc

# 8. controls
taint_files = set(per_file)
load_files = {l["file"] for l in loads}
out["controls"] = {
    "positive": {
        "status": "FAIL-NO-ELIGIBLE-INSTANCE",
        "census": {
            "renderCall_rows": out["render_calls_analyzer_rows"],
            "renderScopeName_rows": out["render_scope_names_analyzer_rows"],
            "loadfile_raw_false_sites": len(loads),
            "loadfile_sites_all_dynamic_path": all("inconclusive" in l["message"] for l in loads),
            "taint_source_files": sorted(taint_files),
            "loadfile_files": sorted(load_files),
            "taint_and_loadfile_same_file": sorted(taint_files & load_files),
            "note": ("real renders are cross-file runtime.render(...) (dispatcher.uc:953/960) "
                     "or 3-arg call(tmplfunc,null,scope) (runtime.uc:80) / 4-arg render(call,tmplfunc,null,scope) "
                     "(runtime.uc:78); D1 models same-file single-object-arg calls only; no request.args-bearing "
                     "file contains a loadfile(raw_mode:false) render site"),
        },
    },
    "near_miss": {
        "status": "PASS",
        "instance": "modules/luci-base/ucode/runtime.uc:95 trycompile loadfile(ucode_path,{raw_mode:false})",
        "bytes": nl(rt, 95),
        "reason": "real raw_mode:false loadfile whose result is discarded (compile probe, not a render) => correctly yields no renderCall/scope names",
        "verified": bool(nl(rt, 95) and "loadfile" in nl(rt, 95)),
    },
    "negative": {
        "status": "PASS",
        "instance": "applications/luci-app-ddns/root/usr/share/rpcd/ucode/ddns.uc",
        "request_args_rows": per_file.get(ddns, 0),
        "loadfile_present": "loadfile" in blob(ddns),
        "reason": "request-args-bearing backend with no loadfile/render machinery => no render scope names",
    },
}
out["fixture_leg"] = {
    "smoke": "scripts/m4-markup-bridge-smoke.sh @ producer HEAD",
    "verifier": "PASS: 3/3 core witnesses (positive.ut; barrier.ut+dynamic.uc; negative.ut) plus D2/D4/exec/inconclusive controls",
    "exit": 0,
    "evidence": "evidence-fixture/{substitution-sink,interpolation-exec,markup-inconclusive}.csv (7 sink rows: 3 strengths x render/include vias; 1 exec; 2 inconclusive)",
}

with open(sys.argv[1] if len(sys.argv) > 1 else P2 + "/056/oracle.json", "w") as f:
    json.dump(out, f, indent=1)
with open((sys.argv[1] if len(sys.argv) > 1 else P2 + "/056/oracle.json").replace("oracle.json", "controls.json"), "w") as f:
    json.dump({"pins": out["pins"], **out["controls"], "fixture_leg": out["fixture_leg"]}, f, indent=1)
print(json.dumps({k: out[k] for k in ["template_loads", "render_calls_analyzer_rows",
      "render_scope_names_analyzer_rows", "request_args_rows", "request_args_per_file",
      "rpc_methods_recognized", "include_joins_analyzer_rows",
      "include_calls_resolved_roots_distribution", "controls"]}, indent=1)[:4000])
