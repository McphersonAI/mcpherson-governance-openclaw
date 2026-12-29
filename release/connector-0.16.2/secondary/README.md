# Observa Edge Basic Installer for OpenClaw

**Control what your AI agents can do. Verify what they actually did.**

Start here for **local protection**. Export the free Edge installer, try a safe example and decide when to turn on Guard. The plugin checks the copy before saving it. You install Edge yourself.

**[Check OpenClaw availability](https://mcphersonai.com/observa/customer-tests#openclaw-notice).** New setup, purchases and pairing are paused. Keep existing installations on their supported versions.

## Overview video

[![See an agent request go through Observa](https://mcphersonai.com/assets/video/flagship.png)](https://mcphersonai.com/observa#completed)

[Watch the 2:07 overview or read the transcript](https://mcphersonai.com/observa#completed). The example uses n8n.

## What Observa protects

Suppose you ask an agent to revise a report. It picks the signed copy instead of the draft.

- **Shadow** lets you try both paths without changing either file.
- **Guard** lets the covered tool replace an eligible draft. It refuses the protected copy and files outside the approved folder.
- **Local history** lets you check the decision before trying again. Confirm the actual contents separately.

You can run Edge without Lite or the [Governance Connector](https://clawhub.ai/mcphersonai/plugins/mcpherson-governance-connector). Choose the Connector for a separate record of supported tool activity on its own compatible host.

## Choose your protection

AI governance shouldn't require an enterprise budget.

[Compare plans](https://mcphersonai.com/pricing#edge). Prices are in USD per eligible Edge installation. Local governance has no per-action fee. **New OpenClaw purchases are closed.** These are the plan options for eligible installations.

- **Basic — Free.** Preview and enforce preset permissions locally.
- **Design Pass — $9.99 once.** Test and revise a draft, then approve one complete eligible design per credit. Keep using it indefinitely on this installation. Restore that same design without spending another credit.
- **Standard — $14.99/month.** Edit and save the same eligible controls while subscribed. Start from Basic or a Pass. You keep any separately purchased Pass design.
- **Broker — Coming soon · $19.99/month.** Planned credential isolation, individual agent authorization and one included customization.
- **Pro — Coming soon · $29.99/month.** Planned Standard and Broker features, conditional controls and human approvals.

For example, a single eligible design could let the agent read approved documents, replace reports in subfolders and edit or patch working notes. Restrict each operation by folder and file type. Keep protected files off limits. Previewing and testing spend no credits. Check the [current limits](https://mcphersonai.com/observa/customer-tests#openclaw-notice) before choosing. Broker and Pro have no confirmed OpenClaw support.

## The 23-second permissions demonstration

[![Preview the Workflow Permissions Manager](https://mcphersonai.com/assets/video/permissions.jpg)](https://mcphersonai.com/observa#permissions-demo)

[Watch the 23-second Standard demo or read the transcript](https://mcphersonai.com/observa#permissions-demo). The controls shown depend on your installation.

## Quick installation

**Wait for [setup clearance](https://mcphersonai.com/observa/customer-tests#openclaw-notice).** Use Apple silicon macOS, stock OpenClaw **2026.11.6**, Node **24.22.1**, npm and Python 3. Keep Lite 0.6.3 and existing paired installations on their supported versions.

**New installations only.** A global install can replace an existing program. If you already have Edge or are unsure, skip the commands and see [Support and recovery](#support-and-recovery).

Use an unused example name. Setup checks the installed version before creating the example. **Stop on any error or mismatch.** The sample stays in Shadow and cannot activate enforcement or purchase a plan.

For a new installation, confirm the publisher **@mcphersonai** and review the plugin permissions before accepting.

```sh
openclaw plugins install clawhub:@mcphersonai/observa-edge-basic-openclaw@1.10.2
openclaw plugins inspect observa-edge-basic-openclaw --json
```

Check for the plugin ID `observa-edge-basic-openclaw`, version `1.10.2` and status `loaded`. Use an empty folder and export the bundled archive.

```sh
openclaw observa-edge-installer ./mcpherson-ai-observa-edge-basic-openclaw-1.10.2.tgz
```

The exporter verifies the archive and refuses to overwrite a file. Confirm the reported SHA-256 before installing Edge. The listing archive has its own, different checksum.

```sh
shasum -a 256 mcpherson-ai-observa-edge-basic-openclaw-1.10.2.tgz
```

Expected Edge SHA-256

```text
03363649aabecd682e7675c19def143889adedf4605555efe2d2173e547d17e2
```

Stop on any difference. For a new installation, run the following in the same folder.

```sh
npm install --global --offline --ignore-scripts ./mcpherson-ai-observa-edge-basic-openclaw-1.10.2.tgz
```

```sh
observa-edge setup --name demo --sample --require-version 1.10.2
observa-edge test --name demo
```

Look for **PASS** and **SHADOW**. Expect **ALLOW** for reading, replacing, editing and patching the ordinary sample. Replacing the protected sample should show **DENY** because it is on the protected list. Shadow leaves both files unchanged. This checks local readiness only. It does not test a messaging account or activate Guard. No account or purchase is needed for the sample.

Optional diagnostics

```sh
observa-edge preview --name demo --action replace --path area/ordinary
observa-edge preview --name demo --action replace --path area/protected
```

Expect **ALLOW** for the ordinary file and **DENY** for the protected file. Neither preview writes a file.

### Use your own workspace

After clearance, run `observa-edge setup`. Choose a new name such as `reports`. Leave the sample field empty. Follow the prompts for a private workspace, folders, protected paths and supported local services. Use only local simulators for messaging. Never supply live messaging credentials.

With OpenClaw stopped, use the name you chose. Review all eight tools, paths and exceptions before enabling Guard.

```sh
observa-edge test --name reports
observa-edge guard --show --name reports
```

Only after a successful test and a correct review, run `observa-edge guard --name reports` and type `GUARD` to consent. Check `observa-edge status --name reports`. To return to preview, stop the host and run `observa-edge shadow --name reports`.

## Compatibility and requirements

Only supported tools in the enrolled main-agent profile are covered. Other agents, alternate tools and direct system access are outside Guard. Use a private local workspace. The file tools work on existing, eligible UTF-8 text. Basic handles files up to 4 KiB. Only an installed, approved folder design can allow files up to 256 KiB. Replacing a file still limits the new text to 4 KiB. An edit needs one exact match. Each piece of old or new text is limited to 4 KiB. A patch can include up to 16 non-overlapping changes in one file. Updates are manual.

Private keys and signed history stay local. An account and connection are required for eligible purchases, delivery and subscription changes. Local enforcement does not require a per-action network call. Do not pair this version with Lite 0.6.3.

## Support and recovery

Run `observa-edge help` for commands. Use `observa-edge doctor --name reports` and `observa-edge logs --name reports` on your own installation. If you see **HOLD** or **UNKNOWN**, stop and [get support](https://mcphersonai.com/observa/support). Preserve pending work. Never repeat an uncertain action to clear a warning.

**Updating manually?** Confirm [compatibility](https://mcphersonai.com/observa/compatibility) first. Leave paid, paired, active, unrecognized or unsettled installations in place. On 1.7.x, keep Guard off if the test fails. Do not reset a profile or run a migration to qualify.

For an approved standalone update, stop the host in Shadow. Save the verified program, complete profile, settings, keys, workspace and receipts. Keep the original location. Verify the installation identity and signed history before resuming. To recover, use the matching verified program and preserve the latest customer state. Never overwrite newer records with a backup.

Use the [Dashboard](https://app.mcphersonai.com/account/signin) for an existing order or subscription. Resume interrupted delivery on the same installation. Never pay again for recovery. When Standard ends, review and select your original Pass design to use it again. Check the installation shown and confirm the selection. Restoring alone leaves the current selection in place. For a different saved design on this installation, use active Standard.

### Updating the ClawHub installer

The manual installer update from **1.9.0** affects the plugin. An existing Edge program, paired installation or paid policy stays in place. Stop activity and save a complete restorable copy of your OpenClaw profile, plugin and settings. Resolve any pending work before updating. After clearance, check the proposed change.

```sh
openclaw plugins inspect observa-edge-basic-openclaw --json
openclaw plugins update observa-edge-basic-openclaw --dry-run
```

A version-pinned install can stay on the original version. If the plan shows no change or a different release, stop and keep your current copy. Do not force an overwrite. Continue only if the plan names the same listing and **1.10.2** for your host. Review the permissions and verify the result.

```sh
openclaw plugins update observa-edge-basic-openclaw
openclaw plugins inspect observa-edge-basic-openclaw --json
```

If the plugin fails before new activity, stop the host and restore the verified complete snapshot at the original location. If anything changed after the snapshot, preserve both states and get help before restoring.

## Engineering and technical references

### Eligible file permissions

**Wait for OpenClaw commercial clearance.** On a supported standalone profile, stop the host and return to Shadow. Use `observa-edge permissions --name reports` to review local folders. Choose up to eight folders, up to twelve extensions per folder and up to eight named exceptions. Allow subfolders only where needed. Use unique labels for folders and exceptions. Start with a letter and use up to 40 English letters, digits, spaces or hyphens. Capitalization alone does not distinguish two labels. Existing protected paths stay protected.

Run `observa-edge permissions --samples --name reports` to choose local tests for reading, replacing, editing and patching. Set the result you expect for **all four** samples. Run `observa-edge test --name reports` to compare them with the current local policy. Test your draft separately in the Manager. The design blocks any of these operations you leave out. Review the full Guard plan again. If a local change was interrupted, keep the host stopped and use `observa-edge permissions --resume --name reports` with the same program.

`observa-edge pass --name reports` checks the installation locally. It cannot authorize a purchase. Only after clearance, use `observa-edge upgrade --connect --name reports` on your eligible Guard profile. Keep the terminal open. Sign in as the owner in the browser and match the last eight request characters. Stop on any difference.

Connection shares identifiers, the local profile path, agent name, public keys, configuration fingerprints and signed scope. Check the workspace, installation and offer before proceeding. In Workflow Permissions Manager, preview, test and approve the whole design. Wait for installation confirmation before relying on it.

All four local results must match your expectations before approval. If a revision changes the expected results, close the connection, update them with `observa-edge permissions --samples --name reports` and reconnect. Preview and test again. A draft name lasts for the session only.

[Getting started](https://mcphersonai.com/getting-started) · [OpenClaw guide](https://mcphersonai.com/observa/openclaw) · [Documentation](https://mcphersonai.com/docs) · [Release history](https://mcphersonai.com/releases) · [Verified downloads](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases) · [McPherson AI](https://mcphersonai.com/)
