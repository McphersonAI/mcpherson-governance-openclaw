**Want to see what happened after a tool ran?** This Connector observes supported OpenClaw activity. For limits before a write, [choose Edge Basic](https://clawhub.ai/mcphersonai/plugins/observa-edge-basic-openclaw). [New setup and pairing are paused.](https://mcphersonai.com/observa/customer-tests#openclaw-notice)

## Follow a tool call from request to result

Observa is McPherson AI’s toolkit for agent controls and verification. Use the Governance Connector on **OpenClaw 2026.10.9** to keep a local, signed record of supported tool activity when observation is enabled. You can use the Connector without Edge.

Suppose an agent reports that it updated a client report. The Connector can match a supported tool request with its return. A missing result leaves the attempt unresolved. A return that cannot be matched does not prove this attempt succeeded. Check the file before retrying. A tool’s return alone cannot prove the file contains the right report.

**Control what your AI agents can do. Verify what they actually did.**

[![Watch the Observa overview](https://raw.githubusercontent.com/McphersonAI/Mcphersonai-Site/5a19b0667ca342f450339f513e29cffe01e1d02d/assets/video/flagship.png)](https://mcphersonai.com/observa#demo)

[Watch the 2-minute overview](https://mcphersonai.com/observa#demo) · This example uses n8n. The Connector’s Shadow observations do not block tool calls.

## Check the Connector

Check [current OpenClaw eligibility](https://mcphersonai.com/observa/openclaw) before installing. Keep existing profiles and versions in place during the pause. These steps apply after clearance on **Apple silicon macOS**, **Node 24.22.1**, **OpenClaw 2026.10.9**. Use a separate test profile.

Check the publisher **@mcphersonai** and review the requested capabilities. Skip the install command if the Connector is already present.

```sh
openclaw plugins install clawhub:@mcphersonai/mcpherson-governance-openclaw@0.15.0
openclaw plugins inspect mcpherson-governance-connector --json
```

Look for `mcpherson-governance-connector`, version `0.15.0` and status `loaded`. The installed plugin ID differs from the marketplace name. Loading the plugin does not turn on observation.

### Try a local observation

Use the plugin’s **rootDir** from the inspection. Open Terminal in that verified folder. Use the same OpenClaw profile throughout. For a named profile, add `--profile NAME` to each Connector command.

```sh
node ./observa.mjs status --json
```

Check `enabled` and `native_evidence`. On a fresh profile, observation starts off and the journal can say `NOT_STARTED`. The CLI, plugin runtime and lifecycle records use component version `0.8.1`. Use **plugins inspect** to check the distribution version.

If you want local observation, review the settings first. To opt in, run

```sh
node ./observa.mjs enable
node ./observa.mjs status --json
```

Reload the gateway if requested. Try one harmless supported tool call using a test file. Run the status command again. Look for `VERIFIED_LOCAL_SIGNATURES` and a higher record count. This checks the local journal. It cannot confirm the contents of the file or a Hosted delivery. An unpaired installation can show a pending delivery. Do not repeat a tool call to clear it. If the result is unclear, keep your records and [get help](https://mcphersonai.com/observa/support#edge-basic-support) before retrying.

To stop observing without erasing history, run

```sh
node ./observa.mjs stop
node ./observa.mjs status --json
```

### What stays local

Observation is opt-in. The native journal records identifiers, fingerprints and outcomes. It omits raw prompts, arguments and results. Treat the journal and configuration as private. If you separately connect an eligible Hosted destination, supported observation metadata can travel over authenticated HTTPS. A local record alone does not confirm delivery. Preserve pending records through restarts.

## Want to prevent a write instead?

Use **Edge Basic** on its own compatible **OpenClaw 2026.11.6** installation. Its local Shadow preview shows what the rule would do. In Guard, an eligible draft can be replaced while protected files and writes outside the approved folder are refused. Only covered tools are controlled. Edge Basic needs no account and has no per-action governance charge.

**Choose one installer.** New Edge users should start with the [standalone Edge installer](https://clawhub.ai/mcphersonai/plugins/observa-edge-basic-openclaw) after clearance. If you already have this Connector, its optional `edge/installer.tgz` contains the identical Edge Basic 1.9.0 program. It never follows npm updates.

For an offline copy, use the verified Connector package directory. Copy `edge/installer.tgz` to an empty directory on the Edge host as `mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz`. Do not overwrite a file. Check it before use.

```sh
shasum -a 256 mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz
```

Expected Edge SHA-256

```text
933773de040535f45a4e4a84103dcdd116b6b7710bb1cabfdad256cf1b49a37a
```

Stop on a mismatch. Follow the [Edge installation and first Shadow check](https://clawhub.ai/mcphersonai/plugins/observa-edge-basic-openclaw) from the local archive step. You do not need the other plugin. Review the entire plan before approving Guard locally.

## Update and recovery

Update manually only from Connector **0.13.0** on its supported host. Stop activity first. If any delivery or operation is pending, preserve the records and get help before changing versions. Keep a private copy of the complete stopped OpenClaw profile, plugin, settings, credentials and signed journal. After clearance, preview the update.

```sh
openclaw plugins update mcpherson-governance-connector --dry-run
```

A version-pinned install can stay on the original version. If the plan shows no change or a different release, stop and keep your current copy. Do not force an overwrite. Proceed only if the plan names the same listing and **0.15.0**. Review the requested capabilities. Then verify the version, observation settings and signed records.

```sh
openclaw plugins update mcpherson-governance-connector
openclaw plugins inspect mcpherson-governance-connector --json
```

If the update fails before new activity, stop the host and restore the original verified snapshot at the same location. Never overwrite newer receipts, reset a journal or replay an uncertain action. Updating the Connector leaves your separate Edge program in place.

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

## Learn more

[McPherson AI](https://mcphersonai.com/) · [Observa](https://mcphersonai.com/observa) · [Getting started](https://mcphersonai.com/getting-started) · [Technical documentation](https://mcphersonai.com/docs)

[Support](https://mcphersonai.com/observa/support#edge-basic-support) · [Product releases](https://mcphersonai.com/releases) · [Archives and checksums](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases) · [Licensing](https://mcphersonai.com/observa/licensing)
