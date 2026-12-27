**See what your agent tried.** Record local tool calls. To block a write, [choose Edge Basic](https://clawhub.ai/mcphersonai/plugins/observa-edge-basic-openclaw).

**Setup and new purchases are paused** until [OpenClaw clearance](https://mcphersonai.com/observa/customer-tests#openclaw-notice). Do not pair Edge 1.9.0 with Lite 0.6.3.

## Follow a tool call from request to result

Your agent says it updated a report. Did the tool return a result? McPherson AI’s Observa Governance Connector records supported requests and their matching returns on your Mac. If a return is missing, check the file before retrying. A successful tool call alone cannot prove the file contains the right report.

**Control what your AI agents can do. Verify what they actually did.**

The Connector works independently on **OpenClaw 2026.10.9**. Observation starts off. Enabling it records supported activity in Shadow. It never switches Edge into Guard. The optional offline Edge installer is for a separate compatible host.

[![See how Observa handles an agent’s request](https://raw.githubusercontent.com/McphersonAI/Mcphersonai-Site/5a19b0667ca342f450339f513e29cffe01e1d02d/assets/video/flagship.png)](https://mcphersonai.com/observa#completed)

[Watch the 2-minute overview or read the transcript](https://mcphersonai.com/observa#completed). The example uses n8n.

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

The listed `observa_bound_write` tool is for synthetic checks only. It cannot authorize a customer write. Local status alone cannot confirm a running gateway or a successful hosted delivery.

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
f835d237a37a925b7f6fd257a757fa259f2f0b920687534acefdb6f631583648
```

Stop on a mismatch. On the separate Edge host, use Apple silicon macOS, Node 24.22.1, OpenClaw 2026.11.6, npm and Python 3. After setup clears, open the folder with the verified copy.

**Fresh installations only.** A global install can replace Edge, even from an empty folder. If Edge is present or you are unsure, stop and check the update guide. Never reset a profile to qualify.

```sh
npm install --global --offline --ignore-scripts ./mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz
observa-edge --version
observa-edge sample "$HOME/observa-demo"
```

Expect `observa-edge 1.9.0`. When the sample is ready, leave it running. In a second Terminal window, confirm the suggested Node and OpenClaw paths before continuing.

```sh
observa-edge setup --sample "$HOME/observa-demo" --name demo
observa-edge test --profile demo --json
```

Look for **PASS**, **SHADOW** and a protected write marked **DENY** with dispatch off. Type `quit` in the first window. See the [Edge guide](https://mcphersonai.com/observa/openclaw) for Guard and recovery.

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
