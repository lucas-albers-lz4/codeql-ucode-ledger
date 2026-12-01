# R4 decision note — extractor extensionless/shebang accept rule (issue #194 M1c)

Lane: autonomous read-only decision support, 2026-12-01. Model: qwen4-max-preview.
Outputs confined to /root/workspace/work/r4-decision-20261130/. No CodeQL execution,
no DB creation, no writes to any shared repo. All corpus reads via `git ls-tree` /
`git show <pin>:<path>` on blobless/shallow clones; no working-tree use.

VERDICT: CONDITIONAL — recommendation below is decision input for the principal +
user gate; the drop mechanism is a tight static derivation (no re-run permitted in
this lane) and should be confirmed by one `routing.json` receipt before acting.

## Recommendation (3 lines)

1. Do NOT extend the accept rule: current main already accepts EVERY file under
   installed `usr/share/rpcd/ucode/` regardless of extension/shebang
   (`rpcd_raw_mode_full_path`, extractor.rs:142-147 @9f486b40). Options (a)/(b) as
   framed solve a gap that does not exist for rpcd installed paths.
2. The 5 Phase-2 drops are a STAGING-LAYOUT artifact: repo-layout stage +
   `CODEQL_UCODE_STAGED_ROOT` makes installed_path = `applications/*/root/usr/...`,
   which misses the `usr/share/rpcd/ucode/` prefix; the luci.mk `root/` mapping runs
   only in the NON-staged branch (extractor.rs:447-464). Choose the consumer-side
   convention: stage installed-path-shaped trees (R2.5 contract,
   docs/linux-release-bundle.md:62-72) — then 0 of 17 luci rpcd backends and 1/1
   packages mwan3 drop, with zero producer/release churn.
3. File a SEPARATE scoped producer bug (not an R4 accept-rule extension): "staged
   mode ignores luci.mk root/ layout mapping" — minimal fix is applying
   `installed_path_for_source` to the stripped relative path in the staged branch.
   Defer it behind the convention fix; it forces a pack rebuild + new immutable
   release + codeql-openwrt pin bump.

## Pins and provenance (all re-verified this lane)

| Item | Value | How verified |
|---|---|---|
| producer main | `9f486b40e5c54ad12d7de5c407858afaaf83a49f` (PR #189 merge, 2026-11-29) | blobless clone `repos/codeql-ucode`, `git rev-parse origin/main` |
| pack build-time main | `742d2d4e80306c263754927e59a0b7ea2f549e27` (#165, 2026-11-24) | last main commit before routing-remeasure build (db-index.log 2026-11-25T03:05Z); `git diff 742d2d4e origin/main -- extractor/ codeql-extractor.yml` EMPTY |
| phase2 pack binary | sha256 `8204f818a7d8c6b6443c24b377f7ce45cfd89c538a252f39b66ad39661c93a22` | sha256sum; local `cargo build --release` "stock main" per routing-remeasure/logs/build.log:2,111-112; NOT the GitHub release binary |
| release v0.1.0-rc.1 | tag commit `131605a726b7a79eb926886d07bf44eb721fe450`; tarball sha256 `efd10ca853ad94c63e12f40ce92b10523d5cb9be5e647fb4312f82ed62c1e153`; binary sha256 `c8ec9e894898b96314c07a476916f557c8b35d809418b3a6950e5f66b6460e50` | gh release download + tar extract + sha256sum (survey/release-pack/); `git diff 131605a7 origin/main -- extractor/` EMPTY |
| routing-rule string in binaries | `rpcd_raw_mode_full_path` present (count 1) in BOTH 8204f818 and c8ec9e89 | `strings … | grep -c` |
| luci pin | `b2e0be4b46ec0fd43394c081fa7c50657af14011` | blobless checkout /root/workspace/luci-fork (remote lucas-albers-lz4/luci); ALL 54 phase2 staged blobs byte-identical to this pin (git blob sha1, 0 mismatches) |
| packages pin | `07e0d16305d2b5903b37ad7913e33e18795f81a4` (2026-11-11) | lane-owned `git fetch --depth 1` into repos/packages; tree sha `a6b0fc0935cbfeedb810e6e991b6940f71548ea7` == GitHub API tree sha |
| historical blocked-claim producer | `734555a9f56893e89e678cdee63028fc17ea5bc8` | ledger claims 041-061 headers (read-only) |

Pack yml vs main yml: only comment lines 18-19 differ (pack predates 7541e4c's
comment edit); `file_globs` are advisory — the pack's tools/index-files.sh drives
extraction via explicit `--file-list` + `--staged-root`, not globs.

## Task 1 — the rule in source (extractor/src/extractor.rs @9f486b40)

`classify_installed(path, source, legacy)` at lines 129-194 is the whole accept
ladder. Quoted predicates (line numbers from `nl -ba` of src-snapshot/extractor.rs,
byte-identical to `git show 9f486b40:extractor/src/extractor.rs`):

```rust
136: let rpcd_raw_mode = is_rpcd_ucode_path(installed_path);
140: // rpcd's raw_mode loader is authoritative: extension and markup-like
141: // content do not change how these plugin files are parsed.
142: if rpcd_raw_mode {
143:     return Some(Classification { mode: ExtractionMode::Plain,
144:         reason: "rpcd_raw_mode_full_path", inconclusive_reason: None });
147: }
149: if extension == "ut" { … Markup, "ut_markup_extension" }
156: if has_ucode_shebang(source) { … Plain, "ucode_shebang" }
163: if has_markup_tag(source) { … Markup, "markup_tag_content" }
170: if extension == "uc" || extension == "ucode" { … Plain, "ucode_extension" }
177: if ucode_share_path { … Uncertain, "unclassified_usr_share_ucode_path" }
186: if legacy && is_legacy_smoke_input(installed_path) { … Plain, "explicit_extractor_smoke_input" }
193: None   // -> Excluded, reason "no_ucode_route" (run():505-527; excluded = no TRAP, no error)
```

Supporting predicates:
- `is_rpcd_ucode_path` :228-232 — `installed_path.starts_with("usr/share/rpcd/ucode/") && len > prefix`.
- `has_ucode_shebang` :265-300 — accepts `#!/usr/bin/ucode`, `#!/usr/bin/env ucode`,
  `#!/bin/env ucode`, `env -S`/quoted variants; rejects `sh -c ucode`, `python ucode` etc.
- `has_markup_tag` :302-307 — any line trim-starts `{%`/`{{`/`{#`.
- `installed_path_for_source` :202-226 — maps luci.mk repo layouts
  `<applications|modules|protocols|themes>/<pkg>/root/<tail>` → `<tail>` and
  `<cat>/<pkg>/ucode/<tail>` → `usr/share/ucode/luci/<tail>`; also
  `ql/test/extractor-smoke/<tail>` → `<tail>`. Does NOT map the packages feed
  `<cat>/<pkg>/files/<tail>` layout.
- Installed-path derivation in `run()`: staged branch :447-460 =
  `path.strip_prefix(staged_root)` (raw relative path, NO root/ mapping);
  non-staged branch :461-464 = `installed_path_for_source(path)`. Source bytes read
  once at :478 BEFORE classification (:480) — relevant to option (b) cost.
- Behavior pinned by tests :672-727 (nested rpcd `.ut` → Plain raw-mode;
  extensionless `usr/libexec/helper` needs shebang; extensionless
  `usr/share/ucode/extensionless` → Uncertain) and staged_root_tests.rs:6-77
  (staged root must be a directory; env/flag conflict errors).
- Rule history: `2115a3c` #59 (2026-11-13) path-aware gate; `31f094a` #68
  (2026-11-14) introduced `is_rpcd_ucode_path`/`rpcd_raw_mode_full_path`
  (pickaxe: single hit); `c38ba2c` #98 (2026-11-15) staged-root rpcd routing.

**The mission's background premise ("extensionless accepted ONLY with shebang") is
true only OUTSIDE installed rpcd paths.** For installed `usr/share/rpcd/ucode/*`
the accept rule is already unconditional (option (a) is implemented).

## Why Phase 2 dropped exactly 5 (static derivation — not re-executed)

Evidence chain (each link read this lane):
1. Stage is REPO layout: `phase2-20261130/stage/applications/luci-app-*/root/usr/share/rpcd/ucode/…`
   and `modules/luci-base/root/usr/share/rpcd/ucode/luci` (find; 13 rpcd blobs).
2. `build_corpus_db.sh:13-26` runs `codeql database index-files` from inside the
   stage with `CODEQL_UCODE_STAGED_ROOT="$STAGE"` and includes `**/*.ut **/*.uc
   **/luci* **/luci.*` — all 5 drop names match `**/luci*`, so the CLI passed them
   to the extractor.
3. Pack `tools/index-files.sh:5-7` forwards `--staged-root "$CODEQL_UCODE_STAGED_ROOT"`
   → extractor runs in STAGED mode.
4. Staged mode (extractor.rs:447-460): installed_path =
   `applications/luci-app-X/root/usr/share/rpcd/ucode/luci.X` → does NOT start with
   `usr/share/rpcd/ucode/` → rpcd rule misses. The `root/` mapping (:202-226) is
   only called in the non-staged else-branch (:463). No shebang, no `.uc/.ut`
   extension, no markup tag → `None` → Excluded `no_ucode_route` (:505-527):
   no TRAP, no ExtractionError → SILENT drop. Matches "49/54, ExtractionErrors 0".
5. The other 8 staged rpcd blobs pass regardless of layout: 7 `.uc` via extension
   rule (:170), `luci.wol` via `#!/usr/bin/ucode` (:156). 49 = 33 `.ut` + 8
   luci-base `.uc` + 8 rpcd. The 5 drops are exactly the no-shebang non-uc-extension
   rpcd files in the staged set.
6. Corroboration (producer evidence @main, read-only):
   `evidence/receiver-direct-copy-20261122/README.md:10-15` — extensionless `luci`
   in an installed-layout fixture extracted WHEN `CODEQL_UCODE_STAGED_ROOT` pointed
   at the fixture root, dropped when omitted. R2.5 wifi-scripts oracle
   (tests/fixtures/r25-installed-stage/wifi-scripts-ucode-y-oracle.json @main)
   expects extensionless no-shebang shell (`sbin/wifi`, hotplug) → excluded
   `no_ucode_route`, and `usr/bin/iwinfo` (ucode shebang) → plain `ucode_shebang`.
7. The accept probe (evidence-corpus/extractor-accept-probe.sh:8-17) stages FLAT
   basenames under `--staged-root "$S/files"` → installed_path = `luci.xyz` (not an
   rpcd path) → tests the shebang regime only. Its header conclusion (line 3)
   overgeneralizes; it never exercises `files/usr/share/rpcd/ucode/…`. Probe design
   gap, not an extractor gap.

Confidence: high (source bytes + invocation scripts + binary strings + 49/54
arithmetic all agree). NOT verified by execution (lane forbids it). No routing.json
was retained under phase2 db-corpus; one re-run receipt would close the loop.
Note: the issue's "extensionless" label is loose — `luci.adblock-fast` etc. have
Rust `Path::extension()` = `adblock-fast`; they are "no recognized ucode extension",
which the ladder treats identically to extensionless.

## Task 2 — corpus surveys (machine-readable: survey/luci-survey.json, survey/packages-survey.json, survey/summary-counts.json)

Method: `git ls-tree -r <pin>` (blobs only) + `git show <pin>:<path>` first 2 lines;
installed-path mapping mirrors extractor.rs:202-226 (luci) / `<cat>/<pkg>/files/`
(packages). "Exec dirs" = usr/share/rpcd/ucode, usr/libexec, usr/bin, usr/sbin, bin,
sbin, etc/init.d, etc/hotplug.d, etc/uci-defaults, www/cgi-bin, usr/share/ucode,
etc/rc.button, lib/netifd, lib/wifi, usr/lib. Full per-file records (first 2 lines,
blob sha1, language guess) in the JSONs.

### luci @b2e0be4b — 5323 blobs, 256 extensionless pin-wide

| Bucket | Count | Detail |
|---|---|---|
| usr/share/rpcd/ucode members | 17 | 7 `.uc` + 10 non-uc-extension |
| — no shebang, non-uc ext | 8 | ALL ucode: `luci`, `luci.adblock-fast`, `luci.advanced-reboot`, `luci.lldpd`, `luci.upnp`, `luci.dashboard`, `luci.openconnect`, `luci.wireguard` |
| — ucode shebang | 2 | `luci.wol` (#!/usr/bin/ucode), `luci.openfortivpn` (#!/usr/bin/env ucode) |
| usr/libexec/rpcd (shell rpcd plugins) | 9 | ALL `#!/bin/sh`: luci.https-dns-proxy, olsr-services, olsrvizinfo, olsrinfo, luci.pbr, luci.squid, luci.battstatus, luci.yggdrasil, luci.yggdrasil-jumper |
| usr/share/ucode theme markers | 2 | `template/themes/bootstrap-dark`, `bootstrap-light` — content literally `bootstrap`, NOT ucode; currently Uncertain |
| exec-dir no-shebang total | 10 | 8 rpcd ucode + 2 theme markers |
| other exec-dir scripts | 45 | all non-ucode shebangs (sh/ash/env sh); incl. `usr/libexec/stat-genconfig` + `usr/sbin/wifihistory` with `#!/usr/bin/env ucode` (accepted today) |
| acl.d registration JSONs | 119 | package-keyed ubus ACLs; object names ≈ plugin basenames (`luci.upnp`, `luci`) — indirect allowlist only |
| repo-only extensionless | 10 | applications/luci-app-advanced-reboot/tests/* (test descriptions; never installed) |

No-shebang first lines (full records in JSON): `luci`/`luci.upnp`/`luci.wireguard`
start `// Copyright 2022 Jo-Philipp Wich`; `luci.lldpd`/`luci.dashboard`/
`luci.openconnect` start `'use strict';`; `luci.adblock-fast` starts SPDX comment
then `import adb from '/lib/adblock-fast/adblock-fast.uc';` (line 22);
`luci.advanced-reboot` starts `/* luci.advanced-reboot.uc — ucode port …`.
All 8 confirmed ucode by content markers (import/'use strict'/function).

### packages @07e0d163 — 4918 blobs (tree hash verified vs GitHub), 1762 extensionless pin-wide

| Bucket | Count | Detail |
|---|---|---|
| usr/share/rpcd/ucode members | 1 | `net/mwan3/files/usr/share/rpcd/ucode/mwan3` — extensionless, NO shebang, ucode (`'use strict'; import { popen, readfile } from 'fs'; import { cursor } from 'uci';`) |
| exec-dir non-ucode-ext surveyed | 166 | 117 other-shebang + 48 no-shebang + 1 ucode-shebang (`usr/sbin/uneighbord`) |
| no-shebang refined languages | 48 | 34 lua (prometheus-collectors), 11 shell (uci-defaults/hotplug/ddns .sh), 1 json (ovsd.json), 1 placeholder (.keep), 1 ucode (mwan3) |
| acl.d registration JSONs | 0 | mwan3's ACL lives in the LUCI feed (luci-app-mwan3.json); no local registration data for the plugin file |

**mwan3 is dropped by current main in EVERY mode**: staged repo-layout misses the
rpcd prefix; non-staged `installed_path_for_source` does not map `<cat>/<pkg>/files/`
layouts (only luci.mk categories); no shebang/extension fallback. It routes only
when staged at installed path `usr/share/rpcd/ucode/mwan3` (R2.5-style IPK stage).

### Phase-2 corpus reconciliation

54 staged = 33 `.ut` + 8 luci-base `.uc` + 13 rpcd; 49 extracted; 5 silent drops =
the 5 no-shebang non-uc-extension members of the staged 13. Pin-wide the no-shebang
set is 8 (dashboard/openconnect/wireguard excluded by the Phase-2 brief binding;
openfortivpn has a shebang). All 54 staged blobs byte-identical to luci-fork@pin.

## Task 3 — options analysis

False-accept (FA) = non-ucode file extracted as ucode; false-drop (FD) = ucode file
not extracted. "At pins" = observed in the two surveys, not a universal guarantee.

| Option | FA risk at pins | FD risk at pins | Rust surface | CI/pack/release impact | Net |
|---|---|---|---|---|---|
| (a) accept all extensionless under rpcd/ucode-style dirs | **0/9** if scoped to installed `usr/share/rpcd/ucode/` (8 luci + mwan3, all ucode) — ALREADY IMPLEMENTED (:142-147). Broadening to `usr/libexec/rpcd` adds **9 shell** FA; to `usr/share/ucode` adds **2 theme-marker** FA | 0 for installed-layout stages; repo-layout staged runs still drop 5+3 luci & mwan3 unless path derivation also fixed | extractor.rs staged branch :447-460 (derivation fix) — NOT the accept ladder | any extractor change → pack rebuild + NEW immutable release tag (docs/linux-release-bundle.md:136-166: existing releases never overwritten; admin isImmutable check) + codeql-openwrt SHA pin bump + R2.5 oracle/test review | accept rule: no change needed; derivation fix optional, scoped |
| (b) shebang OR content-probe (trial parse) | moderate: 58 no-shebang exec-dir candidates at pins, of which **49 non-ucode** (34 lua + 11 shell + 1 json + 1 placeholder + 2 luci theme markers) must be rejected by an ERROR-node threshold while 9 ucode (8 luci rpcd + mwan3) must pass; tree-sitter is error-tolerant, shell `foo=bar` lines parse as ucode assignments | unquantified false-drop risk: pinned grammar is a subset; genuine ucode using unsupported syntax could fail a strict trial parse (no trial parse run — lane forbids execution) | extractor.rs only: classify_installed already has `source` (:129, read :478); grammars loaded :371-375; parse path extract_syntax :605-627 — a trial parse is architecturally cheap (same grammar, bytes in memory) but adds a heuristic threshold + double parse or parse-reuse plumbing | same release churn as (a) + permanent heuristic maintenance + new fixture matrix | rejects 0 observed need: every no-shebang extensionless ucode at pins is under rpcd/ucode (already accepted) or has a shebang; 0 candidates outside those regimes |
| (c) keep rule + document convention + consumer census | 0 (no behavior change) | 5 staged drops persist ONLY in repo-layout staged runs; 0 drops with installed-layout stages (R2.5 contract) or non-staged luci checkout. Census obligation if repo-layout kept: 8 luci + 1 mwan3 = 9 backends | none | none | **recommended baseline**; convention = "stage installed paths; repo-layout staged roots bypass root/ mapping; census routing.json exclusions" |
| (d) allowlist/manifest from rpcd registration data | 0 if manifest authoritative | manifest absent: rpcd discovers plugins by directory scan; NO plugin-file manifest at either pin. luci acl.d = 119 package-keyed ubus ACL JSONs (object names ≈ basenames, but 2 ACL files for adblock-fast, unauthenticated variants, luci-base.json → object `luci`); packages acl.d = 0 | new tooling + extractor or consumer integration | new pin-custody surface + release churn if extractor-side | collapses into (c)+R2.5 oracle: the installed-stage oracle (ucode-installed-stage-v1, per-member expected route, docs/linux-release-bundle.md:64-72) IS the per-package allowlist and already exists |

### Effect on the nine blocked claims (all Blocked at 734555a9; ledger claims read-only)

At current main the historical blocker (literal-basename `file_globs` +
`getBaseName()="luci"`-only query) is GONE: routing is path-aware and
RequestArgsExec.ql:17-25 @9f486b40 admits basename `luci` OR 7 named application
installed relative paths. Caveat: in a repo-layout staged DB the source-archive
paths are repo-layout, so the query's installed-relative list ALSO misses —
installed-layout staging fixes routing and query identity together.

| Claim | Scope | Needs R4 accept-rule extension? | What actually unblocks it |
|---|---|---|---|
| 041 request.args→exec | luci-base `luci` + apps | NO | installed-layout staging (luci routes via rpcd_raw_mode); query identity via installed paths |
| 042 app request→popen | 7 application .uc | NO | .uc already routes by extension; staging fix for query identity |
| 043 fs.exec sink | apps | NO | routing (staging) + **fs.exec/exec_direct sink-model decision** (M4 sinks = NamedFsPopenCall/BuiltinSystemCall only) |
| 044 shellquote placement | apps | NO | same as 042 |
| 045 sprintf assembly | apps | NO | same as 042 |
| 047 request path→fs read/stat | apps | NO | routing + **fs.read/stat sink model** (category D) |
| 051 request path→write | apps | NO | routing + **fs.write/rename/mkdir sink model** |
| 057 request→uci.set | apps (travelmate anchor) | NO | routing + **uci.set/set_list sink model**; travelmate.uc absent at pin (see 061) |
| 061 commit→restart adjacency | travelmate.uc | NO | **pin re-scope**: at b2e0be4b luci-app-travelmate ships ONLY acl.d JSON, no ucode backend (verified via ls-tree); routing cannot fix pin absence |

Score: 0/9 claims require an accept-rule extension. 4/9 (041/042/044/045) are
unblocked extractor-side by the staging convention alone; 4/9 need sink-model work
independent of R4; 1/9 needs pin re-scoping.

## Task 4 — recommendation and falsifiers

**Call: option (c) — keep the accept rule, adopt the consumer-side installed-layout
staging convention + routing.json census; re-scope R4 from "accept-rule gap" to
"staged-mode path-derivation gap" and file the minimal derivation fix as a separate
optional producer issue (a2-minimal: apply installed_path_for_source in the staged
branch, scoped strictly to the installed rpcd prefix; 0 FA at pins). Reject (b)
and standalone (d).**

Rationale: the accept rule the issue asks about already exists and is
loader-semantics-authoritative (rpcd parses every plugin file as ucode regardless
of extension — extractor.rs:140-141 comment). The measured drops are fully
explained by stage layout, and the producer's own R2.5 contract already prescribes
the fix. An extractor change buys nothing for installed-layout consumers and costs
a full immutable-release cycle (linux-release-bundle.md:136-166) plus consumer pin
custody; a content-probe heuristic adds FA surface over 49 non-ucode no-shebang
files for zero observed gain.

Evidence that would change my mind:
1. A routing.json from a Phase-2-style re-run showing the 5 excluded for a reason
   OTHER than `no_ucode_route` (falsifies the static mechanism derivation).
2. Any pinned file under installed `usr/share/rpcd/ucode/` that is NOT ucode
   (falsifies "rpcd dir ⇒ ucode"; would favor (b)/(d) over unconditional accept).
3. A consumer pin with no-shebang extensionless ucode OUTSIDE rpcd dirs and outside
   the shebang set (would favor a targeted (b) probe; none found at these pins).
4. A hard consumer requirement to keep repo-layout staged roots (would promote the
   a2-minimal derivation fix from optional to required).

## Citation appendix

- Extractor code: `git show 9f486b40e5c54ad12d7de5c407858afaaf83a49f:extractor/src/extractor.rs`
  (snapshot: src-snapshot/extractor.rs; lines cited above). Tests: same file :672-727;
  src-snapshot/staged_root_tests.rs:6-77. Generator/parse path: src-snapshot/generator.rs:20-31,
  extractor.rs:583-638.
- Release contract: src-snapshot/linux-release-bundle.md:62-72 (installed-stage),
  :136-166 (immutable publication); src-snapshot/direct-rpc-release-gate.md:22-30.
- Query gate: src-snapshot/RequestArgsExec.ql:17-25 @9f486b40.
- R2.5 oracle precedent: tests/fixtures/r25-installed-stage/wifi-scripts-ucode-y-oracle.json @9f486b40.
- Probe: /root/workspace/work/phase2-20261130/evidence-corpus/extractor-accept-probe.{sh,out}
  (sh:3 overgeneralized header; sh:8-17 flat staging). NOTE: PHASE2_SUMMARY.md cites a
  ledger-relative path for the probe; actual artifacts live under the phase2 work dir
  (citation discrepancy recorded; source wins).
- Invocation: phase2-20261130/build_corpus_db.sh:13-26; phase2-20261130/extractor-pack/tools/index-files.sh:5-7.
- Mechanism corroboration: codeql-ucode evidence/receiver-direct-copy-20261122/README.md:10-15 @9f486b40.
- Pack provenance: security-extension-20261125/routing-remeasure/logs/build.log:2,111-112;
  phase1-20261128 + phase2-20261130 lane briefs (pack copy chain).
- Corpus: survey/luci-survey.json, survey/packages-survey.json, survey/summary-counts.json
  (per-file first lines + blob sha1; scripts survey/survey_luci.py, survey/survey_packages.py).
- Claims: /root/workspace/codeql-ucode-ledger/claims/{041,042,043,044,045,047,051,057,061}-*.md (read-only).
- Issue: #194 body saved at issue-194-body.txt (gh issue view, OPEN).