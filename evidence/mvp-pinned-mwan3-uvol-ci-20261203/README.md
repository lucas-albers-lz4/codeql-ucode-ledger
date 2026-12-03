# Pinned mwan3 and uvol Linux CI profile

[PR #290](https://github.com/lucas-albers-lz4/codeql-openwrt/pull/290)
merged at `771c7634091e3c6d1ee0a3df8a805e1414351d44`.
[Manual package scan](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47056779078)
passed on that commit in 57 seconds. It used released producer
`v0.1.0-rc.1` at `131605a726b7a79eb926886d07bf44eb721fe450` and
CodeQL 2.27.4. The packages feed was pinned to
`07e0d16305d2b5903b37ad7913e33e18795f81a4`, tree
`a6b0fc0935cbfeedb810e6e991b6940f71548ea7`.

Source paths, blob IDs, source SHA-256 and projected destinations were
verified from pinned Git objects before the run. The `mwan3` and `uvol`
recipes install the paths in the pinned manifest. The five `uvol` staged
destinations and source digests also match the retained `uvol` IPK member
listing from the earlier independently audited package byte build. That
earlier IPK used the same packages feed pin and remains separate evidence.
The current workflow fetches Git source only.
[Manifest](https://github.com/lucas-albers-lz4/codeql-openwrt/blob/771c7634091e3c6d1ee0a3df8a805e1414351d44/docs/openwrt-mwan3-uvol-source-manifest.json) ·
[Earlier IPK run](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/45931097038)

Artifact 15695167833 ZIP SHA-256
`338c241b6f8c42a871364632aaed12e5a9d15ee896bd624d7a0a3d15da912f78`
matched the GitHub API digest. The audit compared manifest and oracle
hashes, stage hashes, exactly six successful paths with multiplicity, raw
routing and diagnostic files, and the SARIF and triage receipts. One
`mwan3` rpcd raw route, one `uvol` shebang route and four extension routes
matched. The source manifest selected exactly these paths. SARIF SHA-256
was `682beee8bb0be902575a89fb377c98920c6e62fcd5f78757e2171c7da7e22263`.
There were zero extraction errors and zero findings from the released
suite. The peak reported command RSS was 426816 KiB. Database indexing
took 0.661 s, finalization 1.967 s, and suite analysis 6.899 s.

The subsequent [manual base regression](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47056998651)
passed on the same merge in 64 seconds. Artifact 15695299612 ZIP SHA-256
`906f822804a13134ca3d4f21ee2f2f185de517729cf7952279c2f906b56efdd9`
matched GitHub. Independent comparison to the unchanged base manifest
confirmed all 51 exact successful file identities, one exclusion, 15
shebang routes, 36 extension routes, zero extraction errors and zero
SARIF findings. Suite analysis took 8.291 s and peak reported command
RSS was 529472 KiB.

[Next reviewed pair](../mvp-packages-next-pair-20261203/README.md) has
five selected source paths and three mock exclusions prepared locally.
Its routes are pre-run expectations. The scheduled upstream scan remains
a separate decision.
