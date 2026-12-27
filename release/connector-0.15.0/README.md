# Observa for OpenClaw · v0.15.0

**Control what your AI agents can do. Verify what they actually did.**

Use Edge Basic to preview how an agent’s write would be handled before you turn on Guard. Choose the Governance Connector if you want a signed local history of supported tool activity. The Connector can observe actions without Edge. Installing one package does not require the other.

**Check [OpenClaw availability](https://mcphersonai.com/observa/openclaw) before installing.** Wait for clearance before setup. Only paid plans require Dashboard eligibility. Existing paid, paired or Guard-active users should keep their working versions. This release does not enable OpenClaw and Lite 0.6.3 pairing.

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
| Installer | `fbf37efa4cc370a2a0ff6d6af1bb638c18c206175296e31a02f1b727464aea76` |
| Connector | `965982fbd0e98434341b4dfc9f0c2cfeccab8aa1d9348cd78847dc1de49d8ab4` |
| Edge program inside both packages | `f835d237a37a925b7f6fd257a757fa259f2f0b920687534acefdb6f631583648` |

## Install one verified download

For a **fresh** host only, stop if the notice still pauses installation. Use the directory with the verified download. Review the permissions OpenClaw requests. If it refuses the package, keep your current installation and [get help](https://mcphersonai.com/observa/support).

### Install the Edge exporter on OpenClaw 2026.11.6

```sh
openclaw plugins install ./mcphersonai-observa-edge-basic-openclaw-1.9.0.tgz
openclaw plugins inspect observa-edge-basic-openclaw --json
openclaw observa-edge-installer ./mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz
shasum -a 256 mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz
```

Expect the installer plugin to show `loaded` and `1.9.0`. Compare the exported file to **Edge program inside both packages**. If it matches, continue with the local npm command in the [installer guide](https://github.com/McphersonAI/mcpherson-governance-openclaw/blob/v0.15.0/release/connector-0.15.0/secondary/README.md). Export alone never installs the program.

### Install the observation Connector on OpenClaw 2026.10.9

```sh
openclaw plugins install ./mcphersonai-mcpherson-governance-openclaw-0.15.0.tgz
openclaw plugins inspect mcpherson-governance-connector --json
```

Expect `loaded` and `0.15.0`. Open the verified plugin folder and run `node ./observa.mjs status --json`. Observation starts disabled. See the [Connector guide](https://github.com/McphersonAI/mcpherson-governance-openclaw/blob/v0.15.0/release/connector-0.15.0/primary/README.md) for opt-in, local checks and optional offline Edge setup. Never install both plugins just to get a second copy of Edge.

## Updating or recovering

For a manual plugin update, the supported starting points are Connector 0.13.0 and standalone installer 1.7.0 on their respective hosts. Stop activity, resolve pending work and keep the old verified archive. Save a complete private copy of the stopped host, including plugins, registry, settings, credentials, workspace and signed history.

Check the proposed update first. Do not force an overwrite. Verify the plugin identity, settings, signed history and embedded program before resuming. If a check fails, keep the host stopped and preserve the failed state separately. Restore the verified full snapshot at the original location only if no newer activity would be lost. Verify the previous version, identity and records. Never replay uncertain actions or overwrite newer receipts. [Get help](https://mcphersonai.com/observa/support#edge-basic-support) if anything is unclear.

## Choose how much to customize

**New OpenClaw purchases are closed until the [OpenClaw notice](https://mcphersonai.com/observa/customer-tests#openclaw-notice) and your Dashboard confirm eligibility.** Basic runs locally without an Observa account.

All prices are in USD per eligible Edge installation. Local governance has no per-action fee. [Compare plans](https://mcphersonai.com/observa#plans).

- **Basic · Free** — Start with preset permissions. Preview decisions locally and decide when to enforce them.
- **Design Pass · $9.99 once** — Test changes, then approve one configuration for this installation. Keep using that design indefinitely. No Standard subscription is required.
- **Standard · $14.99/month** — Keep editing the same supported permissions while subscribed. If you also own a Pass, you keep the original design when Standard ends.
- **Broker · $19.99/month · Coming soon** — Planned credential isolation, authorization for individual agents, controlled execution and one included customization.
- **Pro · $29.99/month · Coming soon** — Planned Standard and Broker features plus granular conditions and human approvals.

Broker and Pro are unavailable for purchase. OpenClaw support for them has yet to be qualified.

### What can I change on OpenClaw?

Only the primary write tool is in scope. Keep the existing rule for ordinary writes or block them across the configured folders. Protected files stay protected. Other tools and a two-file configuration are outside this offer.

[<img src="https://raw.githubusercontent.com/McphersonAI/Mcphersonai-Site/5a19b0667ca342f450339f513e29cffe01e1d02d/assets/video/permissions.jpg" width="150" alt="Workflow Permissions Manager preview">](https://mcphersonai.com/observa#permissions-demo)

[Watch the 23-second permissions demo](https://mcphersonai.com/observa#permissions-demo). It illustrates the Standard editor. Your available controls depend on your installation.

### Connect your existing Guard

**First check [OpenClaw availability](https://mcphersonai.com/observa/customer-tests#openclaw-notice).** Keep using your current settings if setup or sales are paused. Existing Standard customers should use their original installation and account.

After clearance, use your own eligible Guard profile. Replace `MY_PROFILE` with its saved name. Keep the sample out of your account.

1. Run `observa-edge upgrade --check --profile MY_PROFILE` for a local check. This cannot confirm purchase eligibility. Stop if the check fails.
2. To connect, run `observa-edge upgrade --connect --profile MY_PROFILE`. This sends your installation identity, local profile path, agent name, public keys, configuration fingerprint and signed scope to McPherson AI. The command does not buy a plan or install software.
3. Keep the terminal open. Sign in as the owner only in the browser window opened by the command. Compare the last eight characters of the request in the browser and terminal. If either code is missing or they differ, stop.
4. Check the workspace, installation and primary write permission. Choose Design Pass or Standard. Review the price before checkout. Use the Workflow Permissions Manager to test the rule before approving it. A Pass gives you one approved save. Standard lets you revise it.

If you lose the connection, check the order in your [Dashboard](https://app.mcphersonai.com/account/signin). If payment is pending or you’re unsure, stop and contact support. Never pay again to recover a design. For a confirmed order, let the earlier connection expire (up to five minutes), then reconnect the same profile and reopen the original order.

Check the installation status before relying on a new rule. When Standard ends, review and select your saved Pass to use it again. Restoring an order alone keeps your active rule unchanged.

## Help and technical documentation

- [Getting started](https://mcphersonai.com/getting-started) · [OpenClaw guide](https://mcphersonai.com/observa/openclaw) · [Support](https://mcphersonai.com/observa/support)
- [Technical documentation](https://mcphersonai.com/docs) · [Compatibility](https://mcphersonai.com/observa/compatibility) · [Licensing](https://mcphersonai.com/observa/licensing)
- [Verified downloads and checksums](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases) · [Release history](https://mcphersonai.com/releases)
- [Explore Observa](https://mcphersonai.com/observa) · [McPherson AI](https://mcphersonai.com/)

## Technical reference for maintainers

From `release/connector-0.15.0` in this tag, place the two verified [v0.13.0 release archives](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases/tag/v0.13.0) and matching npm archive in the working directory. Use Python 3 and a new output directory.

```sh
python3 -IB release.py mcphersonai-mcpherson-governance-openclaw-0.13.0.tgz mcphersonai-observa-edge-basic-openclaw-1.7.0.tgz mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz output
```

The script checks the input archives, file inventories and output hashes. Install only complete, verified packages. Each includes its own license, notices and distribution terms.
