# Claim 052 — markup-unescaped-substitution: Phase 2 re-discharge (DRAFT for principal)

PROPOSED TRANSITION: Blocked -> Partial (observability partial; model-shape residuals itemized below).
Pins: luci b2e0be4b46ec0fd43394c081fa7c50657af14011; producer 9f486b40e5c54ad12d7de5c407858afaaf83a49f
(PR #189 merge; ancestry verified); extractor binary sha256 8204f818a7d8c6b6443c24b377f7ce45cfd89c538a252f39b66ad39661c93a22;
pack dbscheme a32b8f63d4545439bc632b4afd0d58ad64aa2a634736bcd341fba68b7690ad2b; aligned DB dbscheme
d4a9ef5db2dd934c94ddf59141331ded3531d4ec79d86702d8f75afc361fc9fd. Model: qwen4-max-preview.

## Proposed result text (claim-style)

The #160 gate ("markup production dataflow doesn't exist; .ut unextracted") is SUPERSEDED: all 33 pinned
`.ut` templates extracted with zero ExtractionErrors rows (54 staged blobs, 49 extracted; the 5 drops are
extensionless rpcd blobs without a ucode shebang — extractor accept-rule probe kept in
evidence-corpus/extractor-accept-probe.{sh,out}). The merged m4 machinery runs over the real corpus and its
bounded graph is measurable: 357 expression tags in `.ut` (independent source census agrees exactly),
35 sanitizer-tag rows (22 attribute-safe-barrier, 5 partial-entityencode, 8 striptags-not-barrier), all
35 byte-verified against pinned blobs; every barrier row carries the `true` second argument. 322 tags
carry no sanitizer wrap (raw-strength derived; not sink rows).

MarkupSubstitutionSink.ql returns ZERO rows over the corpus; MarkupInterpolationExec.ql ZERO rows.
These zeros are model-shape results, not absence of the surface: MarkupInconclusive.ql returns 4 rows
(2 non-literal loadfile paths runtime.uc:75/:95; 2 dynamic include paths footer.ut:40, header.ut:7),
all 4 byte-verified. The render-side bridge admits only same-file 2-arg `render(tmpl, scope)` calls whose
loadfile carries `{raw_mode:false}`; the pin's only two such loads are runtime.uc:75/:95, both with
identifier paths built at runtime.uc:119 (`${template_directory}/${path}.ut`) — non-literal, and the
bridge matches literal paths as written (MarkupBridge.qll:106-114), so no render scope resolves
(P2RenderCalls 0 rows). Real taint-bearing backends (ddns, docker_rpc, tailscale, luci.wol: 199
request.args rows) contain no loadfile sites at all; dispatcher.uc's duser/fuser scope (dispatcher.uc:948,
rendered :953/:960) derives from http.formvalue/http.getenv, outside m3 RequestArgsAccess.

Controls: near-miss PASS — the three `entityencode(duser, true)` substitutions (luci-base sysauth.ut:25,
bootstrap sysauth.ut:15, footstrap sysauth.ut:104) are byte-verified barrier exclusions (duser is in the
dispatcher render scope). Negative PASS — bmx7/bmxnodes.ut (21 expression tags, zero loadfile references
in any staged .uc) yields zero rows. Positive FAIL-NO-ELIGIBLE-INSTANCE — census proves no real-corpus
request-args-taintable render site exists at this pin (taint-file set and loadfile-file set are disjoint);
no instance fabricated. Fixture leg on the SAME pack/HEAD: smoke PASS 3/3 core witnesses + D2/D4/exec/
inconclusive controls (SMOKE_EXIT=0), proving the machinery fires on modeled shapes.

Baseline reconciliation (#160: 274 substitutions / 28 entityencode refs, re-measured independently):
entityencode side matches exactly (28 comment-stripped token occurrences = 27 outermost expression-tag
calls + 1 statement-block use at footstrap header.ut:86). The 274 substitution count is NOT reproduced:
357 expression tags measured by two agreeing passes (analyzer + source). Likely #160 counted a narrower
tag class; recorded as discrepancy, not copied.

## Residual gaps (why Partial, not Demonstrated)

R1. Extensionless render/include paths + runtime `.ut` append (runtime.uc:119) unmodeled => 0/2 render
    paths and 0/40 include paths resolve (P2ResolvedIncludes: 40 rows, resolved_roots=0 each).
R2. Real render dispatch is cross-file/3-4-arg (runtime.uc:78/:80, dispatcher.uc 8 sites) — outside
    renderCall's same-file 2-arg declarator shape (MarkupBridge.qll:67).
R3. m3 taint identity = request.args only; dispatcher http.formvalue/http.getenv sources unmodeled.
R4. 5 extensionless rpcd backends silently unextracted (accept rule: extensionless requires
    `#!/usr/bin/ucode`); includes luci-base `luci` (request.args-bearing).
R5. No real-corpus positive sink instance exists (FAIL-NO-ELIGIBLE-INSTANCE with census) — Demonstrated
    requires a real row; none can be produced honestly at this pin.

## Receipts
oracle.json (35/35 sanitizer rows, 4/4 inconclusive, 2/2 loads byte-verified; strength labels; baseline),
controls.json (3 controls + census), evidence/*.csv (10 decoded CSVs), fixture-evidence/*.csv (3),
run_pipeline.sh (idempotent re-run gate). All path:line citations from nl -ba over `git show <pin>` bytes.
No runtime/exploit verdicts; no path_found; no gate lifts proposed.
