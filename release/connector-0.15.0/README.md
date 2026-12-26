# Observa for OpenClaw · v0.15.0

**Control what your AI agents can do. Verify what they actually did.**

Use Edge Basic to preview how an agent’s write would be handled before you turn on Guard. Choose the Governance Connector if you want a signed local history of supported tool activity. The Connector can observe actions without Edge. Installing one package does not require the other.

**Check [OpenClaw availability](https://mcphersonai.com/observa/openclaw) before installing.** New setup, new purchases and pairing remain paused. Existing paid, paired or Guard-active users should keep their working versions. This release does not enable OpenClaw and Lite 0.6.3 pairing.

## Choose one download

| Download | What it does | Supported OpenClaw |
| --- | --- | --- |
| [Edge Basic installer 1.9.0](https://github.com/McphersonAI/mcpherson-governance-openclaw/blob/v0.15.0/release/connector-0.15.0/secondary/README.md) | Exports a verified copy of Edge for a separate, manual installation. Choose this for local protection. | 2026.11.6 |
| [Governance Connector 0.15.0](https://github.com/McphersonAI/mcpherson-governance-openclaw/blob/v0.15.0/release/connector-0.15.0/primary/README.md) | Adds opt-in Shadow observation. Includes the same Edge program for optional offline use on a compatible Edge host. | 2026.10.9 |

Use Apple silicon macOS and Node 24.22.1. Edge also uses npm and Python 3. Choose the named release asset and matching checksum below. The automatically generated GitHub source archives are for source review only. Neither package follows npm updates automatically.

## What changed

- Both downloads now carry Edge Basic 1.9.0. See the installer instructions for a first Shadow check, explicit owner approval and recovery.
- Connector observation remains opt-in. Use the plugin inspection command to check version 0.15.0. The embedded CLI, plugin runtime and lifecycle records keep their component version 0.8.1.
- A supported active Standard term retains seven days of ordinary local history. Basic and standalone Design Pass retain three days. No existing customer needs to make a purchase to keep their rights.

## Check the files

Download the matching `.sha256` sidecar with each archive and run the corresponding command in the download directory.

```sh
shasum -a 256 -c mcphersonai-observa-edge-basic-openclaw-1.9.0.tgz.sha256
shasum -a 256 -c mcphersonai-mcpherson-governance-openclaw-0.15.0.tgz.sha256
```

Expect `OK` for each file you checked. Stop on any difference. Compare these SHA-256 values with `verification-v0.15.0.json`.

| File | SHA-256 |
| --- | --- |
| Installer | `ce04ed3d624a1d35de5e5544f69480c6f9c2f5a3eff24474fd70d84c0ad7b696` |
| Connector | `5f803afe9bd34f671281c0b62bf4fca443eff03265c7ea0be9c63d3bf0251484` |
| Edge program inside both packages | `933773de040535f45a4e4a84103dcdd116b6b7710bb1cabfdad256cf1b49a37a` |

After clearance, install the selected verified plugin archive with the OpenClaw plugin installer. Review requested capabilities and check the ID, version and loaded status in the corresponding guide. Exporting a file does not change an installed program.

## Updating or recovering

For a manual plugin update, the supported starting points are Connector 0.13.0 and standalone installer 1.7.0 on their respective hosts. Stop activity, resolve pending work and keep the old verified archive. Save a complete private copy of the stopped host, including plugins, registry, settings, credentials, workspace and signed history.

Check the proposed update first. Do not force an overwrite. Verify the plugin identity, settings, signed history and embedded program before resuming. If a check fails, keep the host stopped and preserve the failed state separately. Restore the verified full snapshot at the original location only if no newer activity would be lost. Verify the previous version, identity and records. Never replay uncertain actions or overwrite newer receipts. [Get help](https://mcphersonai.com/observa/support#edge-basic-support) if anything is unclear.

## Reproduce the five files

From `release/connector-0.15.0` in this tag, place the two verified [v0.13.0 release archives](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases/tag/v0.13.0) and matching npm archive in the working directory. Use Python 3 and a new output directory.

```sh
python3 -IB release.py mcphersonai-mcpherson-governance-openclaw-0.13.0.tgz mcphersonai-observa-edge-basic-openclaw-1.7.0.tgz mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz output
```

The script checks the input archives, file inventories and output hashes. Install only complete, verified packages. Each includes its own license, notices and distribution terms.
