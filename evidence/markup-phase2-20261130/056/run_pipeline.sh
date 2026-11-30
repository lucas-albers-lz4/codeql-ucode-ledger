#!/usr/bin/env bash
# Claim 056 re-discharge pipeline (issue #182 Phase 2). IDEMPOTENT. Evidence only:
# no commits/pushes, no writes to shared checkouts. Re-stages blobs, verifies shas,
# builds DB if absent (env CORPUS_DB), runs claim queries, byte-oracle + controls gate.
set -euo pipefail
P2=/root/workspace/work/phase2-20261130
C=$P2/056
ROOT=$P2/producer; PACK=$P2/extractor-pack; STAGE=$P2/stage
DB=${CORPUS_DB:-$P2/db-corpus}
EV=${CORPUS_EV:-$P2/evidence-corpus}
LOCK=/root/workspace/work/security-extension-20261125/HEAVY_SLOT.lock
OWNER=phase2-lane-056
export PATH="$P2/bin:$PATH"
export CORPUS_EV="$EV"
mkdir -p "$EV" "$C/evidence" "$C/fixture-evidence" "$P2/logs"

# --- pins ---
git -C "$ROOT" merge-base --is-ancestor 9f486b40e5c54ad12d7de5c407858afaaf83a49f HEAD
git -C "$ROOT" rev-parse HEAD > "$C/producer-head.txt"
BINSHA=$(sha256sum "$PACK/tools/linux64/extractor" | cut -d" " -f1)
DBSHA=$(sha256sum "$PACK/ucode.dbscheme" | cut -d" " -f1)
[ "${BINSHA:0:8}" = "8204f818" ] && [ "${DBSHA:0:8}" = "a32b8f63" ]

# --- re-stage blobs + sha verify (git show only; never shared working tree) ---
/usr/bin/python3 "$P2/stage_corpus.py" > "$P2/logs/restage-056.log" 2>&1
/usr/bin/python3 "$P2/source_censuses.py" > "$P2/logs/census-056.log" 2>&1
/usr/bin/python3 "$P2/census_shapes.py" >> "$P2/logs/census-056.log" 2>&1
# --- heavy-slot lock (never two heavy runs concurrently) ---
acquire() {
  for _ in $(seq 1 60); do
    if mkdir "$LOCK" 2>/dev/null; then echo "$OWNER" > "$LOCK/owner"; return 0; fi
    own=$(cat "$LOCK/owner" 2>/dev/null || echo unknown)
    [ "$own" = "$OWNER" ] && return 0
    sleep 60
  done
  echo "LOCK busy (foreign owner) after 60min" >&2; return 1
}
acquire
trap 'rm -rf "$LOCK"' EXIT

# --- DB (build if absent; dbscheme alignment idempotent) ---
if [ ! -d "$DB/db-ucode" ]; then
  CORPUS_DB="$DB" bash "$P2/build_corpus_db.sh"
fi
cp "$ROOT/ql/lib/ucode.dbscheme" "$DB/db-ucode/ucode.dbscheme"

# --- claim queries ---
QLPATH="$PACK:$ROOT/ql/lib:$ROOT/ql/src"
run() {
  local name=$1 ql=$2
  /usr/bin/python3 "$P2/measure_rss.py" "query-$name" -- \
    codeql query run "$ql" --database="$DB" --search-path="$QLPATH" \
    --output="$EV/$name.bqrs" --threads=1 --ram=2048 >"$EV/$name.run.log" 2>&1
  codeql bqrs decode "$EV/$name.bqrs" --format=csv --entities=url >"$EV/$name.csv"
}
run SuccessfullyExtractedFiles "$ROOT/ql/src/diagnostics/SuccessfullyExtractedFiles.ql"
run ExtractionErrors "$ROOT/ql/src/diagnostics/ExtractionErrors.ql"
run MarkupInconclusive "$ROOT/ql/src/m4/MarkupInconclusive.ql"
run P2TemplateLoads "$ROOT/ql/src/diagnostics/phase2/P2TemplateLoads.ql"
run P2RenderCalls "$ROOT/ql/src/diagnostics/phase2/P2RenderCalls.ql"
run P2RenderScopeNames "$ROOT/ql/src/diagnostics/phase2/P2RenderScopeNames.ql"
run P2RequestArgs "$ROOT/ql/src/diagnostics/phase2/P2RequestArgs.ql"
run P2RpcMethodFns "$ROOT/ql/src/diagnostics/phase2/P2RpcMethodFns.ql"
run P2IncludeJoins "$ROOT/ql/src/diagnostics/phase2/P2IncludeJoins.ql"
run P2ResolvedIncludes "$ROOT/ql/src/diagnostics/phase2/P2ResolvedIncludes.ql"
run P2ExecSinks "$ROOT/ql/src/diagnostics/phase2/P2ExecSinks.ql"
# --- fixture machinery leg (skip if evidence present) ---
if [ ! -f "$P2/evidence-fixture/substitution-sink.csv" ]; then
  CODEQL_BINARY="$P2/bin/codeql" CODEQL_EXTRACTOR_UCODE_ROOT="$PACK" \
    MARKUP_BRIDGE_WORK="$P2/fixture-work" \
    bash "$ROOT/scripts/m4-markup-bridge-smoke.sh" > "$P2/logs/fixture-smoke.log" 2>&1
  mkdir -p "$P2/evidence-fixture"
  for q in substitution-sink interpolation-exec markup-inconclusive; do
    codeql bqrs decode "$P2/fixture-work/evidence/$q.bqrs" --format=csv --entities=url \
      > "$P2/evidence-fixture/$q.csv"
  done
fi

# --- oracle + controls (byte verification against pinned blobs) ---
/usr/bin/python3 "$C/oracle_verify.py" "$C/oracle.json" > "$C/oracle-run.log" 2>&1
for n in SuccessfullyExtractedFiles ExtractionErrors MarkupInconclusive P2TemplateLoads P2RenderCalls P2RenderScopeNames P2RequestArgs P2RpcMethodFns P2IncludeJoins P2ResolvedIncludes P2ExecSinks; do cp "$EV/$n.csv" "$C/evidence/$n.csv"; done
for q in substitution-sink interpolation-exec markup-inconclusive; do
  cp "$P2/evidence-fixture/$q.csv" "$C/fixture-evidence/$q.csv"
done

# --- controls gate ---
/usr/bin/python3 - "$C" <<'PY'
import json, sys
c = sys.argv[1]
ctl = json.load(open(f"{c}/controls.json"))
o = json.load(open(f"{c}/oracle.json"))
assert ctl["near_miss"]["status"] == "PASS"
assert ctl["negative"]["status"] == "PASS"
assert ctl["positive"]["status"] in ("PASS", "FAIL-NO-ELIGIBLE-INSTANCE")
if ctl["positive"]["status"] == "FAIL-NO-ELIGIBLE-INSTANCE":
    assert ctl["positive"]["census"], "census required for no-eligible-instance"
if c.endswith("052"):
    s = o["summary"]
    a, b = s["sanitizer_rows_verified"].split("/"); assert a == b and int(a) > 0
    assert s["all_barrier_rows_carry_true_arg"]
    assert s["inconclusive_rows_verified"] == len(o["rows"]["inconclusive_rows"])
    assert s["template_load_rows_verified"] == len(o["rows"]["template_load_rows"])
else:
    assert all(l["verified"] for l in o["template_loads"])
    assert all(x["verified"] for x in o["inconclusive_rows"])
print("CONTROLS_GATE_OK")
PY
echo PIPELINE_OK_056
