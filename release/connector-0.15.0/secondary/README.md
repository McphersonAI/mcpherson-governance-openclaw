**Want to set limits before your agent writes a file? Start here.** [New setup is paused](https://mcphersonai.com/observa/customer-tests#openclaw-notice). This plugin gives you the free Observa Edge installer. No Connector required.

## Try a decision before you enforce it

Observa is McPherson AI’s local control and verification toolkit. This plugin exports Edge Basic 1.9.0 for OpenClaw. You decide when to install it. Exporting a file leaves your current Edge program and permissions alone.

Imagine an agent that edits client reports. You give it a drafts folder and protect the approved report. In **Shadow**, preview the rule without changing either file. In **Guard**, a supported write can replace an eligible draft. A write to the protected report or outside the folder is refused. Inspect the signed local record to see the decision.

**Control what your AI agents can do. Verify what they actually did.**

[![Watch the Observa overview](https://raw.githubusercontent.com/McphersonAI/Mcphersonai-Site/5a19b0667ca342f450339f513e29cffe01e1d02d/assets/video/flagship.png)](https://mcphersonai.com/observa#demo)

[Watch the 2-minute overview](https://mcphersonai.com/observa#demo) · The example uses n8n. [Need observation on OpenClaw 2026.10.9? Choose the Connector.](https://clawhub.ai/mcphersonai/plugins/mcpherson-governance-connector)

## Get the installer

**New setup and pairing are paused.** Check [OpenClaw availability](https://mcphersonai.com/observa/openclaw) for clearance of your exact version. Keep working installations pinned. The steps below are for a fresh installation after clearance.

Use Apple silicon macOS, OpenClaw **2026.11.6**, Node **24.22.1**, npm and Python 3. Use a private account on the computer, with a new workspace and no real customer files. **Already using Edge or the installer?** Skip these install commands. Check your version in the update section below. Keep a supported installation in place.

For a new installation, confirm the publisher **@mcphersonai** and review the plugin permissions before accepting.

```sh
openclaw plugins install clawhub:@mcphersonai/observa-edge-basic-openclaw@1.9.0
openclaw plugins inspect observa-edge-basic-openclaw --json
```

Check for the plugin ID `observa-edge-basic-openclaw`, version `1.9.0` and status `loaded`. Use an empty folder and export the bundled archive.

```sh
openclaw observa-edge-installer ./mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz
```

The exporter verifies the archive and refuses to overwrite a file. Confirm the reported SHA-256 before installing Edge. The listing archive has its own, different checksum.

```sh
shasum -a 256 mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz
```

Expected Edge SHA-256

```text
933773de040535f45a4e4a84103dcdd116b6b7710bb1cabfdad256cf1b49a37a
```

Stop on any difference. For a new installation, run the following in the same folder.

```sh
npm install --global --offline --ignore-scripts ./mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz
observa-edge --version
```

Expect `observa-edge 1.9.0`.

## Your first check in Shadow

Use an unused sample folder and profile name. Keep the first Terminal window open. The sample runs entirely on this computer. In both windows, check that the prompts point to Node 24.22.1 and OpenClaw 2026.11.6. Press Return to accept each correct path.

```sh
observa-edge sample "$HOME/observa-demo"
```

When you see **Sample is ready**, open a second Terminal window and run

```sh
observa-edge setup --sample "$HOME/observa-demo" --name demo
observa-edge test --profile demo --json
```

Look for **PASS** and **SHADOW**. The protected write should show **DENY** with dispatch off. Compare the two sample files yourself.

```sh
observa-edge preview write "$HOME/observa-demo/workspace/area/ordinary" --profile demo
observa-edge preview write "$HOME/observa-demo/workspace/area/protected" --profile demo
```

The ordinary file can show **ALLOW** with **HOLD** while Shadow is active. Neither preview writes a file. This preview **HOLD** is expected. A **HOLD** from the standalone test means stop.

### Turn on Guard only after review

```sh
observa-edge guard --show --profile demo
observa-edge guard --profile demo
```

Check the profile, folders, protected paths and **all eight tools**. Type `GUARD` only if the entire plan is right. This opens enforcement for that profile. To check status, review signed records and return to Shadow, run

```sh
observa-edge status --profile demo
observa-edge inspect --profile demo
observa-edge shadow --profile demo
```

Look for **dispatch closed** after the last command. Type `quit` in the first window. Keep the sample separate from your own workspace. For your own setup, follow the [OpenClaw guide](https://mcphersonai.com/observa/openclaw) when your version is cleared.

## Plans for an eligible Edge installation

**At release preparation, OpenClaw is excluded from Design Pass. New setup and purchases are paused.** Check your version before you start. Existing Standard customers should stay on their supported version. These are Observa’s prices in USD per eligible installation. Check the [current plans](https://mcphersonai.com/observa#plans) and your [Dashboard](https://app.mcphersonai.com/account/signin) for availability.

- **Basic · Free** — Start with a local preset. Preview your choices and activate Guard yourself.
- **Design Pass · $9.99 once** — Test before committing. Approve one custom configuration for the original installation. Keep using that approved design indefinitely.
- **Standard · $14.99 monthly** — Use the same eligible controls and keep revising them while subscribed. A separate Pass stays yours if Standard ends.
- **Broker · $19.99 monthly · Coming Soon** — Planned credential isolation, individual agent management, controlled execution and one included customization.
- **Pro · $29.99 monthly · Coming Soon** — Planned Standard and Broker capabilities with advanced permissions and conditional human approval.

Broker and Pro are planned products. Neither is available for purchase or qualified for OpenClaw.

### What could I customize?

For an eligible OpenClaw setup, the Workflow Permissions Manager can keep the existing rule for ordinary writes or block them. The choice covers the configured write tool across its approved folders. It cannot open a protected path, select two files or change other tools. Guard still needs your separate approval on this computer.

[<img src="https://raw.githubusercontent.com/McphersonAI/Mcphersonai-Site/5a19b0667ca342f450339f513e29cffe01e1d02d/assets/video/permissions.jpg" width="150" alt="Open the Workflow Permissions Manager demo">](https://mcphersonai.com/observa/edge#permissions-demo)

[Watch the 23-second Workflow Permissions Manager demonstration](https://mcphersonai.com/observa/edge#permissions-demo) · The demonstration shows an example Standard setup. Available choices depend on the runtime. Paid setup requires a signed-in account. A Design Pass does not require Standard.

## What stays under your control

- **Local use** — Basic needs no account. There is no per-action governance fee for covered local operations. Private keys, configuration and signed receipts belong on your computer. Paid enrollment and delivery require an authenticated connection.
- **Coverage** — Only the listed tools in the enrolled main-agent profile are covered. The write example replaces an existing eligible file of up to 4,096 bytes. Direct operating system access, other agents and alternate tools remain outside that scope. Messaging examples use local simulators. Keep real credentials out of the sample.
- **Evidence** — A local decision is different from independent verification of the outcome. Do not pair OpenClaw 1.9.0 with Lite 0.6.3. Keep a working pair on its supported versions.

## Manual updates and recovery

**Keep paid, paired, Guard-active and unrecognized installations on their working version.** A package manager can replace the program before the local checks run. Avoid unqualified updates through `latest`.

Only a stopped, standalone Basic installation in Shadow on 1.7.0, 1.7.1 or 1.8.0 is a candidate for manual program replacement. Verify the package version in your package manager. The 1.7.0 launcher can display `1.6.0`. Stop if you cannot confirm the installation identity. Check [supported versions](https://mcphersonai.com/observa/compatibility) first. If cleared, save a private copy of the complete profile, settings, keys, signed receipts, workspace and original verified program. Stop if any operation is unresolved.

Use the original installation prefix and the exact approved package. Keep the original profile in place. Do not run setup again, `migrate-profile` or `rollback-profile`. Compare the installation identity and signed records, then run the standalone test in Shadow before resuming. If needed, restore only the verified previous program at its original location. Keep the latest customer state intact.

If a test reports **HOLD** or **UNKNOWN**, stop. Do not retry the action, erase a profile, move credentials or purchase again. Keep the last verified compatible program and the original state. A return to 1.7.x can bring back the preview problem. [Get recovery help](https://mcphersonai.com/observa/troubleshooting#edge-basic-troubleshooting).

## Updating the ClawHub installer

The manual installer update from **1.7.0** affects the plugin. An existing Edge program, paired installation or paid policy stays in place. Stop activity and save a complete restorable copy of your OpenClaw profile, plugin and settings. Resolve any pending work before updating. After clearance, check the proposed change.

```sh
openclaw plugins inspect observa-edge-basic-openclaw --json
openclaw plugins update observa-edge-basic-openclaw --dry-run
```

A version-pinned install can stay on the original version. If the plan shows no change or a different release, stop and keep your current copy. Do not force an overwrite. Continue only if the plan names the same listing and **1.9.0** for your host. Review the permissions and verify the result.

```sh
openclaw plugins update observa-edge-basic-openclaw
openclaw plugins inspect observa-edge-basic-openclaw --json
```

If the plugin fails before new activity, stop the host and restore the verified complete snapshot at the original location. If anything changed after the snapshot, preserve both states and get help before restoring.

## Learn more

[McPherson AI](https://mcphersonai.com/) · [Observa](https://mcphersonai.com/observa) · [Getting started](https://mcphersonai.com/getting-started) · [Technical documentation](https://mcphersonai.com/docs)

[Support](https://mcphersonai.com/observa/support#edge-basic-support) · [Product releases](https://mcphersonai.com/releases) · [Archives and checksums](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases) · [Licensing](https://mcphersonai.com/observa/licensing)
