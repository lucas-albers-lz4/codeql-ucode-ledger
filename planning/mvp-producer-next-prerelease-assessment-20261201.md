# Producer changes versus the pinned CI prerelease

Assessment at 2026-12-01: the released consumer still pins
`codeql-ucode` `v0.1.0-rc.1` at
`131605a726b7a79eb926886d07bf44eb721fe450` with CodeQL 2.27.4.
Producer main was `9f486b40e5c54ad12d7de5c407858afaaf83a49f` when checked.
The existing OpenWrt/LuCI CI pilot should finish validation on the pinned
release; a later producer prerelease needs its own clean Linux release gate
and downstream pin update.

## Candidate delta

- Merged source-declared models for `fs.mkdir`, literal read-mode `fs.open`,
  and UCI cursor `commit` expand testable language/model vocabulary. Their
  specific concept predicates and controls are candidates for the next
  prerelease, but do not by themselves prove a default security alert.
- The merged WOL local map/join candidate remains testing-only. It should
  not enter the default suite without a fresh actual producer query result,
  historical positive/fix pair and eligible near miss at the release bytes.
- Merged markup association, template-argument foundation, and #182 Phase 1
  render-scope/substitution bridge are bounded foundations. The m4 markup
  queries are tagged `testing`, explicitly label model-dependent
  interpolation, and do not assert `path_found`. They should remain out of
  the default security suite for this prerelease.
- The merged analysis-kind inventory and smoke timing/concurrency work
  improve visibility and test cost. The inventory explicitly leaves many
  named kinds `unknown`; it is not a generic flow-completeness guarantee.
- Open [producer PR #196](https://github.com/lucas-albers-lz4/codeql-ucode/pull/196)
  adds real-path/dispatch and rpcd method-identity shapes. Its reported
  corpus counts are useful but its hosted pilot checks were still running at
  assessment. Treat it as a separate candidate after review and merge, not
  as part of current main or `v0.1.0-rc.1`.

The current default suite includes security-tagged problems and diagnostics,
then excludes `experimental` and `testing`. The first successful scheduled
LuCI scan resolved one security rule
(`ucode/m4/direct-rpc-shell-word`) and two extraction diagnostics. It
reported zero alerts across 132 selected source-staged files. That result
does not validate the newer candidate rules or prove the current corpus safe.

## Next release gate

1. Choose a concrete producer commit after open PR review and verify the
   extractor pack/dbscheme and query library are compatible without manually
   rewriting a consumer's database or pack. The #182 PR discussion recorded
   a pack-versus-library dbscheme mismatch in its local smoke; investigate it
   explicitly before promoting this bridge.
2. Build one pinned Linux bundle from that exact commit, run the default
   suite and any proposed new rule over an independently selected positive,
   fixed control and eligible near miss, and verify exact BQRS/SARIF tuples.
   Keep testing-only diagnostics out of the default suite unless a separate
   promotion decision is supported.
3. Publish a versioned prerelease only after the release gate passes; update
   `codeql-openwrt`'s lock in a separate PR and re-run the same source-first
   CI path. Compare extracted identities, results and cost with the
   `v0.1.0-rc.1` baseline.

This assessment makes no release or default-suite promotion decision.
