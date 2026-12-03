# Pinned base OpenWrt Linux CI pilot

The manually dispatched Ubuntu 24.04 scan passed on consumer
`bdd146ab937eb80ddaf6a2daacb21dabc1a2525b`. It used source commit
`1887aaf81978cca4972659635b80b5ce4c227eb5`, tree
`06d148f650b642b4620218906d6a87099139100c`, immutable producer
`v0.1.0-rc.1` at `131605a726b7a79eb926886d07bf44eb721fe450`,
and CodeQL 2.27.4.
[Implementation](https://github.com/lucas-albers-lz4/codeql-openwrt/pull/288) ·
[Manual run](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47016758170)

## Artifact verification

Artifact 15676726896 ZIP SHA-256 was
`fe65120ca596e42c9e62920755e1925eb01bbda1cbecf0479602895c078def83`,
matching the API digest. Its source manifest hash was
`2af75fe89d0584aa06128634d4022391f0c31b4160e040e2b6c45403b99ad8f2`.
The manifest rows retain the pinned Git identities and independently checked
source hashes from the audited mixed-corpus OpenWrt subset. The base job
reran the source fetch, blob and stage checks and extracted 51 exact staged
paths once each. An independent comparison matched the 51 manifest rows, the
one explicit excluded source, the verified stage receipt hashes, raw routing
tuples, and decoded successful-file identities with multiplicity. All routes
were plain, with 36 extension and 15 shebang routes. The extraction error
query returned no rows. Raw SARIF and its triage receipt matched SHA-256
`248cdfe5bb505730271ebb9f6310a63704c594b593dc0c309e1bfe9b412fb183`
and contained zero results for the one released security rule. Hosted
commands reported zero exit status throughout.

The hosted scan job took 73 seconds. The recorded producer call took
41.172 seconds, including database indexing (1.493 s), finalization
(3.716 s), and default-suite analysis (11.931 s). Peak recorded producer
subprocess RSS was 519396 KiB. Command times describe this run and stage.

The fresh PR [R3 regression](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47016145018)
passed on the same immutable release. Artifact 15677486274 ZIP SHA-256
`a1cadaa4b96121057d64b005842465342c64c3cb9412d177002fc3f26ce89810`
matched GitHub. The exact positive rule and location and fixed empty result
matched the prior audited oracle. Each control extracted one exact expected
file and reported no extraction errors.

This is source-staged evidence for the declared base profile and released
suite. The profile includes a Wi-Fi configuration assumption and has no
installed-package or runtime equivalence evidence. The manual scan and
its regression satisfy the initial CI milestone. Automatic upstream scans
remain separately deferred in [OpenWrt #272](https://github.com/lucas-albers-lz4/codeql-openwrt/issues/272).
