## Governance Connector 0.13.0 and Edge Basic installer 1.7.0

Both [ClawHub connector](https://clawhub.ai/mcphersonai/plugins/mcpherson-governance-openclaw) and [secondary installer](https://clawhub.ai/mcphersonai/plugins/observa-edge-basic-openclaw) deliver the same OpenClaw Edge Basic 1.7.0 archive as npm. Choose one route. Use the [release assets](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases/tag/v0.13.0) and matching SHA-256 files. The repository root preserves the historical CLI.

Use a fresh OpenClaw 2026.10.9 profile for the observation connector. Copy `edge/installer.tgz` from the installed connector into the separate Edge environment. Alternatively, use a fresh OpenClaw 2026.11.6 profile for the secondary plugin and run `openclaw observa-edge-installer ./mcpherson-ai-observa-edge-basic-openclaw-1.7.0.tgz` to export to a new file. Review capabilities before installing plugins. Both releases include instructions in README.md.

Use Node 24.22.1 and OpenClaw 2026.11.6 for Edge. Verify Edge with `npm ls --global --depth=0` using the installation prefix. The 1.7.0 launcher still prints 1.6.0 with `--version`. The embedded Edge archive SHA-256 is `8d91734ee064af242f73c57f716d770fbc0a48f53e08be17648fa515c83c1f17`.

Keep existing production Standard installations pinned. Preserve identities, keys, evidence and profiles. Only the supported exact-file write route pairs with Lite 0.6.0 for file-digest verification. Directory controls require an unpaired profile. A messaging response cannot prove delivery.

### Rebuild

Run `python3 release.py connector-0.12.0.tgz installer-1.2.2.tgz edge-1.7.0.tgz output` with the two original ClawHub package archives and the npm OpenClaw Edge Basic tarball, in that order. The script checks input digests and writes a new directory. Compare primary.json and secondary.json to the inventories here. Retain the previous profile and exact previous installers separately before upgrading.
