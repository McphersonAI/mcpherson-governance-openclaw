# McPherson Governance Connector for OpenClaw

**Control what your AI agents can do. Verify what they actually did.**

**Keep a signed local history of supported tool activity.** McPherson AI’s Connector helps you see which requests your agent made and whether the tool replied. Observation is off until you enable it.

**[Check OpenClaw availability](https://mcphersonai.com/observa/customer-tests#openclaw-notice).** New setup, purchases and pairing are paused. Keep existing installations on their supported versions.

## Overview video

[Watch the 2:07 overview or read the transcript](https://mcphersonai.com/observa#completed). The example uses n8n.

## What Observa protects

The agent says it updated a report. Before retrying, check for a matching tool response. A missing response is a reason to inspect the file. Even a successful return cannot confirm the contents.

The Connector records activity in Shadow. It does not block actions or enable Guard. Its optional Edge copy is for a separate, compatible installation.

**To stop a write**, use the [Edge Basic installer](https://clawhub.ai/mcphersonai/plugins/observa-edge-basic-openclaw) on OpenClaw 2026.11.6. For example, Guard can refuse a change to a protected report while allowing an eligible change to a draft. You can run either product on its own.

## Choose your protection

Observation is optional. These plans apply only to a separate Edge installation.

AI governance shouldn't require an enterprise budget.

[Compare plans](https://mcphersonai.com/pricing#edge). Prices are in USD per eligible Edge installation. Local governance has no per-action fee. **New OpenClaw purchases are closed.** These are the plan options for eligible installations.

- **Basic — Free.** Preview and enforce preset permissions locally.
- **Design Pass — $9.99 once.** Test and revise a draft, then approve one complete eligible design per credit. Keep using it indefinitely on this installation. Restore that same design without spending another credit.
- **Standard — $14.99/month.** Edit and save the same eligible controls while subscribed. Start from Basic or a Pass. You keep any separately purchased Pass design.
- **Broker — Coming soon · $19.99/month.** Planned credential isolation, individual agent authorization and one included customization.
- **Pro — Coming soon · $29.99/month.** Planned Standard and Broker features, conditional controls and human approvals.

For example, a single eligible design could let the agent read approved documents, replace reports in subfolders and edit or patch working notes. Restrict each operation by folder and file type. Keep protected files off limits. Previewing and testing spend no credits. Check the [current limits](https://mcphersonai.com/observa/customer-tests#openclaw-notice) before choosing. Broker and Pro have no confirmed OpenClaw support.

## The 23-second permissions demonstration

[Watch the 23-second Standard demo or read the transcript](https://mcphersonai.com/observa#permissions-demo). The controls shown depend on your installation.

## Quick installation

**Wait for [setup clearance](https://mcphersonai.com/observa/customer-tests#openclaw-notice).** For observation use OpenClaw **2026.10.9**, Apple silicon macOS and Node **24.22.1**. Do not change a working profile to follow this example.

Check the publisher **@mcphersonai** and review the requested capabilities. Skip the install command if the Connector is already present.

```sh
openclaw plugins install clawhub:@mcphersonai/mcpherson-governance-openclaw@0.17.0
openclaw plugins inspect mcpherson-governance-connector --json
```

Look for `mcpherson-governance-connector`, version `0.17.0` and status `loaded`. The installed plugin ID differs from the marketplace name. Loading the plugin does not turn on observation.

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

## Compatibility and requirements

Use the Connector on OpenClaw **2026.10.9** with Node **24.22.1** on Apple silicon macOS. The bundled Edge copy requires **2026.11.6** on a separate compatible host. Observation is opt-in. The native journal records identifiers, fingerprints and outcomes. It omits raw prompts, arguments and results. Treat the journal and configuration as private. If you separately connect an eligible Hosted destination, supported observation metadata can travel over authenticated HTTPS. A local record alone does not confirm delivery. Preserve pending records through restarts.

## Support and recovery

Keep the original profile, keys and signed history. If delivery stops, reopen the existing order in your [Dashboard](https://app.mcphersonai.com/account/signin). Never pay again for recovery. [Get support](https://mcphersonai.com/observa/support) before retrying an uncertain action.

Update manually only from Connector **0.16.2** on its supported host. Stop activity first. If any delivery or operation is pending, preserve the records and get help before changing versions. Keep a private copy of the complete stopped OpenClaw profile, plugin, settings, credentials and signed journal. After clearance, preview the update.

```sh
openclaw plugins update mcpherson-governance-connector --dry-run
```

A version-pinned install can stay on the original version. If the plan shows no change or a different release, stop and keep your current copy. Do not force an overwrite. Proceed only if the plan names the same listing and **0.17.0**. Review the requested capabilities. Then verify the version, observation settings and signed records.

```sh
openclaw plugins update mcpherson-governance-connector
openclaw plugins inspect mcpherson-governance-connector --json
```

If the update fails before new activity, stop the host and restore the original verified snapshot at the same location. Never overwrite newer receipts, reset a journal or replay an uncertain action. Updating the Connector leaves your separate Edge program in place.

## Engineering and technical references

### Optional Edge export for a separate host

**Choose one installer.** New Edge users should start with the [standalone Edge installer](https://clawhub.ai/mcphersonai/plugins/observa-edge-basic-openclaw) after clearance. If you already have this Connector, its optional `edge/installer.tgz` contains the identical Edge Basic 1.11.0 program. It never follows npm updates.

For an offline copy, use the verified Connector package directory. Copy `edge/installer.tgz` to an empty directory on the Edge host as `mcpherson-ai-observa-edge-basic-openclaw-1.11.0.tgz`. Do not overwrite a file. Check it before use.

```sh
shasum -a 256 mcpherson-ai-observa-edge-basic-openclaw-1.11.0.tgz
```

Expected Edge SHA-256

```text
c4796fcd884825df7d87faf1a46af33dc42cdd3ae5e1d556c62a37e7ac35f03a
```

Stop on a mismatch. On the separate Edge host, use Apple silicon macOS, Node 24.22.1, OpenClaw 2026.11.6, npm and Python 3. After setup clears, open the folder with the verified copy.

**Fresh installations only.** A global install can replace Edge, even from an empty folder. If Edge is present or you are unsure, stop and check the update guide. Never reset a profile to qualify.

```sh
npm install --global --offline --ignore-scripts ./mcpherson-ai-observa-edge-basic-openclaw-1.11.0.tgz
```

Use a new profile name such as `work`. Have a private workspace, an existing permitted folder and a protected path ready. The current eight-tool profile requires a local model endpoint and loopback Telegram and Slack simulators. Never enter live messaging credentials. Stop on any version mismatch or failed check.

```sh
observa-edge setup --name work --require-version 1.11.0
observa-edge guard --name work
```

Run each command separately. The installer leaves Guard off. In setup, review your workspace, folders, protected paths and fixed command choice. Type `YES` to create the Shadow profile. Look for **Shadow verified for main** and **Protected replacement DENY**. This verifies local bindings and the protected-path decision without sending messages or changing that file.

Run the third command only when you want enforcement. With OpenClaw stopped, review the tools, paths and exclusions. Type `GUARD` only if you accept them. Look for **Guard active for the listed tools only** and confirm the listed routes show **GUARD**. Start the main agent using the displayed OpenClaw state and configuration paths. Other profiles remain unchanged.

Use the [Edge guide](https://mcphersonai.com/observa/openclaw) for working profiles. Keep existing paid and paired installations on their supported versions. The listed `observa_bound_write` tool is for synthetic checks only.

[Getting started](https://mcphersonai.com/getting-started) · [OpenClaw guide](https://mcphersonai.com/observa/openclaw) · [Documentation](https://mcphersonai.com/docs) · [Release history](https://mcphersonai.com/releases) · [Verified downloads](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases) · [McPherson AI](https://mcphersonai.com/)
