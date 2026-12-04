# Manual feed profile expansion

## adblock-fast and Snort3

[PR #292](https://github.com/lucas-albers-lz4/codeql-openwrt/pull/292)
merged at `8a1666b27df2ec60205d70ec478db1bbef016fb3`.
The [manual scan](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47144167222)
used the pinned packages feed `07e0d16305d2b5903b37ad7913e33e18795f81a4`,
immutable ucode release `v0.1.0-rc.1`, and CodeQL 2.27.4.

Artifact 15746206050 ZIP SHA-256
`b3fe6b97d7d30b08fb54cfd9673c0b0d0271cf10cb4bbcf8c951e7f8890cdbd5`
matched GitHub. An independent comparison to the pinned manifest matched
five extracted files, the three explicit test-mock exclusions, two plain
extension routes, and three markup-by-content routes. The markup files
extracted and retained model-inconclusive routes. There were zero extraction
errors and zero findings from the released default suite. Peak recorded
producer command RSS was 445816 KiB.

The source SHA-256 for `lib/adblock-fast/adblock-fast.uc` was
`19727b189472f380b9791b1fc37c4acdec60eea06650f7d845fea8fafbd49315`.
The same path in the retained version-rewritten IPK had SHA-256
`8bd395045ed87d7fe55db7760c623dcad51fc7c16052e83c3861da4f5d604c28`.
The scan used the original source hash. The IPK member and source-stage
results are separately scoped.
[IPK comparison run](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/45931097038)

## librespeed-common, uneighbord, and base regression

[PR #293](https://github.com/lucas-albers-lz4/codeql-openwrt/pull/293)
merged at `c6531bc974968e450c9fdfce4327db5fc78e448f`.
Its [manual scan](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47226276024)
matched three extracted files, including two shebang selections and
librespeed's rpcd raw-mode selection. The source-stage aggregator uses the
pinned Git bytes. The install recipe substitutes the package version.

The [base regression](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47238474017)
at the same consumer merge matched all 51 base paths and the single
exclusion. Both audits found zero extraction errors and zero released alerts.
The SARIF rule ID was `ucode/m4/direct-rpc-shell-word`. The three adblock
and Snort3 markup routes remain model-inconclusive.

| Run | Artifact | ZIP SHA-256 | Default-suite seconds | Peak producer command RSS (KiB) |
| --- | --- | --- | ---: | ---: |
| Adblock and Snort3 | 15746206050 | `b3fe6b97d7d30b08fb54cfd9673c0b0d0271cf10cb4bbcf8c951e7f8890cdbd5` | 11.099 | 445816 |
| Librespeed and uneighbord | 15783184682 | `c5aadc00c14fdbb5156d96fbfbd1ef48f9d301cb496853f77ad6bb8205864e01` | 10.518 | 454344 |
| Base regression | 15790085840 | `9f0c5d5ff0f3f4569d49161109edd4d27fb73c54d7f75d43fc84b37ed4e43260` | 8.067 | 518568 |
