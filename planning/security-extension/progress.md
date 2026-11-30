# Security extension progress — 2026-11-25

## State

- 091–105 Demonstrated (orchestrator re-ran pipelines, controls 3/3). Wave N (096–101) gated from lanes N1/N2/O; Wave P (105, ASU) gated from openwrt-org sweep.
- Lanes I/J/M hit provider quota after partial artifacts; orchestrator completed 091–094 source oracles from pinned blobs (lane I terminal receipt: quota exit 1; 091/093 pipelines re-run exit 0, controls 3/3). Lane M routing re-measurement completed at current main (receipt archived; codeql-ucode#154 comment 7151772428).
- Deferred uhttpd resource-lifecycle advisories: lane L decision packet accepted; claims 102–104 Demonstrated from pinned-source census/controls.
- Current-main application-routing re-measurement completed (lane M); receipt archived and posted to codeql-ucode#154.
- No gate lifted; no worker commit/push.

## Log

- 2026-11-25: Reconciled ledger to `origin/main` `ec6e1c1`; verified current-model
  tool-use smoke by independent SHA-256 match. Confirmed eight unused catalog
  advisories. Resolved non-deferred source pins for LXC, adblock-fast, EAD,
  ltq-ptm, and jsonpath; created claims 091–095 and extension plan.
- 2026-11-25: Launched lanes I/J/K (091–095) and L (uhttpd decision). Re-checked
  current-main extractor/query source for #154 and posted two public comments
  (source re-check + 12-backend census). Discovered odhcpd/mdnsd project
  advisories; verified fix ancestry and reserved claims 096–101 (Wave N).
- 2026-11-25: Gated 092 (adblock-fast bounded cron-field chokepoint, setCronEntry
  absent from method table/ACL) and 094 (ltq-ptm CAP_NET_ADMIN + copy_*_user)
  Demonstrated after orchestrator pipeline re-runs; controls 3/3 each.
- 2026-11-25: Gated Wave N 096–101 Demonstrated after orchestrator re-ran all six
  pipelines (exit 0); oracle checks pass, controls 3/3 each, no gate lift/path_found.
- 2026-11-25: openwrt-org sweep (90 repos) found one unclaimed advisory (asu
  GHSA-r3gq-96h6-3v7q). Gated 105 Demonstrated (full request hash + STRING_PATTERN
  package/profile validation + list exec_run); oracle 9/9, controls 3/3.
- 2026-11-25: Lane I (091/093) background process exited 1 on provider quota after
  partial artifacts; orchestrator re-ran both pipelines (exit 0): 091 oracle PASS,
  controls 27/27 (gate 3/3); 093 oracle pass, controls 3/3. Claims remain Demonstrated.
- 2026-11-25: Lane L uhttpd decision packet completed (exit 0); orchestrator re-ran
  run_pipeline.sh (exit 0): all three advisory shapes fixed_at_pin, eligible=false,
  3 positive + 5 near-miss controls pass. Recommendation Option B is already realized
  by claims 102–104 (Demonstrated); no duplicate claims filed. Public-safe packet,
  census, and sanitized provenance archived under evidence/uhttpd-decision-20261125/.
  The Security-40 resource-lifecycle deferral condition is satisfied.
- 2026-11-25: Lane M routing re-measurement run by orchestrator at producer main
  9166af76 (stock extractor sha256 8204f818…, CodeQL 2.27.4; M1 patches obsolete).
  db1 (7 .uc extracted) all four m4 queries 0 rows; db2 (8 extracted incl luci.wol)
  ShellInjection 1 row (luci.wol:42 popen candidate), others 0; ExtractionErrors 0.
  Receipt archived evidence/routing-remeasure-20261125/; posted to codeql-ucode#154
  (comment 7151772428). Gap refined to partial/query-dependent routing, not blanket
  extraction failure. No gate lift / path_found.

## Log

- 2026-11-28: Phase 1 bridge lane completed (CONDITIONAL, honest): branch
  `markup-bridge-phase1-182` @ `67d7e3a` pushed to codeql-ucode (18 witnesses,
  pack pristine). Gate lane dispatched for: nested-sanitizer under-attribution fix
  + witness (review finding), doc hygiene, run-tests.sh, baseline check of the
  pre-existing markup-association failure, final ci-ql-smoke. Remaining beyond the
  branch (also in work/phase1-20261128/evidence/RESUME.md addendum): principal PR
  open+merge on approval; #181 item 4 (general standing unmodeled-kind diagnostic,
  not discharged by the markup-specific bridge queries); #182 Phase 2 (re-discharge
  052/056) and Phase 3 (per-package corpus) after merge. Restart audit: nothing lost
  — earlier lane died pre-work on a host-runtime break (stale user-scoped
  hermes-gateway after the webui update; fixed via `systemctl --user restart
  hermes-gateway`, captured in skill).
- 2026-11-29: #182 Phase 1 rebased onto main@0984570 (absorbed parallel #179
  template-arg identity nodes + #186 testing-only pilot; zero conflicts), smoke +
  TemplateNoValueFlow invariant re-verified green post-rebase; PR #189 opened at
  head 5283992; #181 status/caveat comment 7251256184; CI watcher armed. Merge
  awaits green + user approval.
- 2026-11-30: PR #189 MERGED (`9f486b4`) — #182 Phase 1 landed (rebased onto
  b38a7dd post smoke-cutover; bridge smoke registered in ci-smoke-inventory,
  guard counts 69; CI 8/8 green; local 38/38 + witness PASS). #181 CLOSED
  (comment 7266486591): item 1 = audit passes 1-3, items 2-3 = #189, item 4 =
  upstream #193 AnalysisKindInventory (all 29 kinds verified covered). Next:
  Phase 2 re-discharge of claims 052/056 against the merged bridge, then Phase 3
  per-package .ut sweep.
