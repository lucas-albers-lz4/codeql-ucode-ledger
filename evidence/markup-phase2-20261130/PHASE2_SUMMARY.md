# #182 Phase 2 — claims 052/056 re-discharge summary

Model: qwen4-max-preview (provider alibaba). Lane: autonomous evidence; NO commits/pushes; no writes to
codeql-ucode-ledger, codeql-ucode, codeql-openwrt, or any shared/ checkout (luci blobs read via
`git show <pin>:<path>` only; no pickaxe). Principal applies transitions.

## Pins
- luci corpus: b2e0be4b46ec0fd43394c081fa7c50657af14011 (blobless clone; git ls-tree/git show only)
- producer: 9f486b40e5c54ad12d7de5c407858afaaf83a49f (main, PR #189 merge; merge-base ancestry OK)
- extractor binary sha256: 8204f818a7d8c6b6443c24b377f7ce45cfd89c538a252f39b66ad39661c93a22
- pack dbscheme: a32b8f63d4545439bc632b4afd0d58ad64aa2a634736bcd341fba68b7690ad2b
- aligned DB dbscheme: d4a9ef5db2dd934c94ddf59141331ded3531d4ec79d86702d8f75afc361fc9fd
- codeql CLI: gh codeql 2.27.4 via bin/codeql shim; --threads=1 --ram=2048 discipline

## Corpus / DB stats
- Staged 54 blobs: 33 .ut (all pin-wide) + 8 modules/luci-base/ucode/*.uc + 13 rpcd backends
  (routing-remeasure binding; sha-verified copy). manifest.json: path/sha256/git-blob-sha1/bytes per blob.
- Extracted 49/54; ExtractionErrors 0 rows. 5 silent drops = extensionless rpcd blobs without
  `#!/usr/bin/ucode` shebang (luci, luci.adblock-fast, luci.advanced-reboot, luci.lldpd, luci.upnp);
  accept-rule probe kept: evidence-corpus/extractor-accept-probe.{sh,out}.
- Pin-wide rpcd = 17; 4 outside brief binding (luci.dashboard, luci.openconnect, luci.openfortivpn,
  luci.wireguard) — enumerated, not silently omitted.
- Peak RSS (measure_rss.py): init 154.1 MB, index-files 152.3 MB, finalize 342.0 MB; TRAP archive 95.59 KiB.
- HEAVY_SLOT.lock held (owner phase2-lane) for the single heavy run; released after completion.

## Proposed transitions (principal applies)
- 052 markup-unescaped-substitution: Blocked -> PARTIAL. One-line reason: the old gate is superseded
  (33/33 .ut extracted, 0 errors; bounded graph + D2 sanitizer strengths measurable and byte-verified:
  357 tags, 35/35 sanitizer rows, 4/4 inconclusive), but 0 real-corpus sink/exec rows because real
  render/include shapes fall outside the model — itemized residuals R1-R5 in 052/DRAFT_RESULT.md.
- 056 template-arg-untrusted: Blocked -> PARTIAL. One-line reason: argument-flow machinery verified on
  fixtures (3/3 + D2/D4/exec/inconclusive) and fully instrumented on the corpus, but every real edge
  starves (renderCall 0, renderScopeName 0, includeJoins 0, 0/40 resolved roots) — residuals R1-R6 in
  056/DRAFT_RESULT.md. Neither claim is Demonstrated (no real positive instance exists; census-backed
  FAIL-NO-ELIGIBLE-INSTANCE); neither remains Blocked on the superseded gate.

## Residual gaps (consolidated)
1. Extensionless literal paths + runtime `.ut` append/prefix (runtime.uc:119) unmodeled by
   resolvedTemplateRoot/resolvedIncludeRoot (MarkupBridge.qll:106-114, 278-286) => 0/2 + 0/40 resolution.
2. Real render dispatch: cross-file runtime.render + 3/4-arg render/call with `scope ?? {}` — outside
   same-file 2-arg renderCall (MarkupBridge.qll:67).
3. rpcCallFn FunctionExpression-only (Models.qll:375-384): docker_rpc 58 arrow methods, tailscale 7
   assignment-table methods unrecognized (19 methods recognized in 6 files).
4. m3 taint identity = request.args only; dispatcher http.formvalue/http.getenv (duser/fuser) unmodeled.
5. Extractor accept rule: extensionless files need ucode shebang => 5 backends silently unextracted.
6. Shorthand scope pairs ({ boardinfo, ... }, 3 includes) — AST Pair representation unverified (moot).
7. #160 baseline 274 substitutions not reproduced (357 measured, two agreeing passes); entityencode 28 matches.

## Controls (both claims, separate evidence)
- positive: FAIL-NO-ELIGIBLE-INSTANCE + completeness census (taint files ∩ loadfile files = ∅)
- near-miss: PASS (052: 3 byte-verified entityencode(duser,true) barrier exclusions; 056: runtime.uc:95
  discarded trycompile loadfile)
- negative: PASS (052: bmxnodes.ut 21 tags / 0 callers / 0 rows; 056: ddns.uc 7 request.args / 0 loads)
- fixture leg (same pack/HEAD): SMOKE_EXIT=0, 3/3 core + D2/D4/exec/inconclusive; 7 sink rows, 1 exec, 2 inconclusive.

## Deliverables
052/{oracle.json,controls.json,run_pipeline.sh,DRAFT_RESULT.md,evidence/(10 CSVs),fixture-evidence/(3 CSVs)}
056/{oracle.json,controls.json,run_pipeline.sh,DRAFT_RESULT.md,evidence/(11 CSVs),fixture-evidence/(3 CSVs)}
Shared: stage/+manifest.json, db-corpus/, evidence-corpus/ (15 query BQRS+CSV+logs), census/*.json
(regenerable via source_censuses.py + census_shapes.py), logs/, fixture-work/, extractor-pack/ (read-only).
Every number traces to a decoded CSV; every path:line to nl -ba over pinned bytes. No runtime/exploit
verdicts, no path_found, no gate lifts.
