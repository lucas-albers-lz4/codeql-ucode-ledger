# R4 resolution: staging convention, not an accept-rule gap (2026-12-01)

Decision inputs: `DECISION-NOTE.md` (read-only lane, pinned-source) + principal
verification probe. Producer refs: `rpcd_raw_mode_full_path` (extractor/src/extractor.rs:142-147
at main `9f486b4`); non-staged-only `installed_path_for_source` (`:447-464`). Pins: luci
`b2e0be4b46ec0fd43394c081fa7c50657af14011`, packages `07e0d16305d2b5903b37ad7913e33e18795f81a4`.

## Verification probe (command vectors)

1. Staged 18 installed-path-shaped rpcd backends (17 luci + mwan3) from pinned blobs:
   `git ls-tree -r --name-only <pin> | grep 'usr/share/rpcd/ucode/' | while read f; do git show <pin>:"$f" > stage/usr/share/rpcd/ucode/$(basename "$f"); done`
2. Extraction via routing-remeasure producer pack: `codeql database init … --language=ucode
   --search-path=$PROD/extractor-pack`, `codeql database index-files --include='usr/share/rpcd/ucode/*'`
   with `CODEQL_UCODE_STAGED_ROOT`, finalize.
3. Census: `SuccessfullyExtractedFiles.ql` = 18 rows (`SuccessfullyExtractedFiles.csv`, header+18);
   `ExtractionErrors.ql` = 0 rows (`ExtractionErrors.csv`, header only); `init.log` full transcript.
4. Shebang control check: `luci`, `luci.upnp`, `luci.advanced-reboot`, `luci.lldpd`,
   `luci.adblock-fast`, `mwan3` are extensionless WITHOUT shebang — the exact class dropped
   under repo-layout staging (5 drops Phase-2); all extracted here.

## Outcomes

- Claim caveat "N files unextracted" is false under correct staging; struck at next re-gate
  census for claims 041–045, 047, 051, 057, 061.
- Producer defect (staged mode ignoring luci.mk root/ mapping, silent drops) filed as
  codeql-ucode#197 (`later`, not on the #195 critical path).
- Convention: all ledger corpus staging uses installed-path-shaped trees from now on.
