# Observa for OpenClaw

**Control what your AI agents can do. Verify what they actually did.**

Preview a change before an agent makes it. Choose local permission checks or a record of supported tool calls. McPherson AI develops both for OpenClaw.

**[Check OpenClaw availability](https://mcphersonai.com/observa/customer-tests#openclaw-notice).** New setup, purchases and pairing are paused. Keep existing installations on their supported versions.

## Overview video

[![See an agent request go through Observa](https://mcphersonai.com/assets/video/flagship.png)](https://mcphersonai.com/observa#completed)

[Watch the 2:07 overview or read the transcript](https://mcphersonai.com/observa#completed). The example uses n8n.

## What Observa protects

Suppose you ask an agent to revise a report. It picks the signed copy instead of the draft.

- **Shadow** lets you try both paths without changing either file.
- **Guard** lets the covered tool replace an eligible draft. It refuses the protected copy and files outside the approved folder.
- **Local history** lets you check the decision before trying again. Confirm the actual contents separately.

- **Control requests.** Use the [Edge Basic installer](https://clawhub.ai/mcphersonai/plugins/observa-edge-basic-openclaw) 1.11.0 on OpenClaw 2026.11.6. Choose it to prevent unintended changes.
- **Record activity.** Use the [Governance Connector](https://clawhub.ai/mcphersonai/plugins/mcpherson-governance-connector) 0.17.0 on OpenClaw 2026.10.9. Observation is opt-in. It records supported requests and returns without enabling Guard.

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

Use a new profile name such as `work`. Have a private workspace, an existing permitted folder and a protected path ready. The current eight-tool profile requires a local model endpoint and loopback Telegram and Slack simulators. Never enter live messaging credentials. Stop on any version mismatch or failed check.

For a new Edge setup, use the exact distribution below or choose one of the two plugin guides above. Install only once.

```sh
npm install --global --ignore-scripts @mcpherson-ai/observa-edge-basic-openclaw@1.11.0
observa-edge setup --name work --require-version 1.11.0
observa-edge guard --name work
```

Run each command separately. The installer leaves Guard off. In setup, review your workspace, folders, protected paths and fixed command choice. Type `YES` to create the Shadow profile. Look for **Shadow verified for main** and **Protected replacement DENY**. This verifies local bindings and the protected-path decision without sending messages or changing that file.

Run the third command only when you want enforcement. With OpenClaw stopped, review the tools, paths and exclusions. Type `GUARD` only if you accept them. Look for **Guard active for the listed tools only** and confirm the listed routes show **GUARD**. Start the main agent using the displayed OpenClaw state and configuration paths. Other profiles remain unchanged.

### Check your working profile

Use `observa-edge status --name work` to review current coverage and `observa-edge inspect --name work` to check signed activity. Stop the host before returning to preview with `observa-edge shadow --name work`.

### Optional Shadow example

For a separate preview, use `observa-edge setup --name demo --sample` followed by `observa-edge test --name demo`. Expect four ordinary file previews to show **ALLOW** and the protected replacement to show **DENY**. This example cannot activate Guard.

## Compatibility and requirements

Only supported tools in the enrolled main-agent profile are covered. Other agents, alternate tools and direct system access are outside Guard. Use a private local workspace. The file tools work on existing, eligible UTF-8 text. Basic handles files up to 4 KiB. Only an installed, approved folder design can allow files up to 256 KiB. Replacing a file still limits the new text to 4 KiB. An edit needs one exact match. Each piece of old or new text is limited to 4 KiB. A patch can include up to 16 non-overlapping changes in one file. Updates are manual.

Private keys and signed history stay local. An account and connection are required for eligible purchases, delivery and subscription changes. Local enforcement does not require a per-action network call. Do not pair this version with Lite 0.6.3.

The opt-in Connector uses OpenClaw **2026.10.9** on Apple silicon macOS with Node **24.22.1**. Its optional Edge archive requires a separate compatible host.

## Support and recovery

Run `observa-edge help` for commands. Use `observa-edge doctor --name reports` and `observa-edge logs --name reports` on your own installation. If you see **HOLD** or **UNKNOWN**, stop and [get support](https://mcphersonai.com/observa/support). Preserve pending work. Never repeat an uncertain action to clear a warning.

**Updating manually?** Confirm [compatibility](https://mcphersonai.com/observa/compatibility) first. Leave paid, paired, active, unrecognized or unsettled installations in place. On 1.7.x, keep Guard off if the test fails. Do not reset a profile or run a migration to qualify.

For an approved standalone update, stop the host in Shadow. Save the verified program, complete profile, settings, keys, workspace and receipts. Keep the original location. Verify the installation identity and signed history before resuming. To recover, use the matching verified program and preserve the latest customer state. Never overwrite newer records with a backup.

Use the [Dashboard](https://app.mcphersonai.com/account/signin) for an existing order or subscription. Resume interrupted delivery on the same installation. Never pay again for recovery. When Standard ends, review and select your original Pass design to use it again. Check the installation shown and confirm the selection. Restoring alone leaves the current selection in place. For a different saved design on this installation, use active Standard.

For a plugin update, stop activity, preserve the full profile and follow the matching plugin guide. Confirm the exact version before updating. Keep older components and records together. A plugin change never upgrades the installed Edge program for you.

## Engineering and technical references

### Verify a download

Find the [release assets](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases) for **v0.17.0**. Download the named archive, the matching `.sha256` file and `verification-v0.17.0.json`. The automatically generated source archives are for review. In an empty folder with your chosen files, check just that download.

For the Edge installer

```sh
shasum -a 256 -c mcphersonai-observa-edge-basic-openclaw-1.11.0.tgz.sha256
```

For the Governance Connector

```sh
shasum -a 256 -c mcphersonai-mcpherson-governance-openclaw-0.17.0.tgz.sha256
```

Look for `OK`. Compare the exact hashes with the verification file and this list. Stop on any difference.

```text
Edge installer
e79ccffbf4f004b543c2d49c2a63ffd90a41d84385324328cc4ff440edb845b2
Governance Connector
04222b836cc1d902ae9b2fba4c82bcf5c228998fc0c4890a91a101e70ff5b00d
Embedded Edge npm program
c4796fcd884825df7d87faf1a46af33dc42cdd3ae5e1d556c62a37e7ac35f03a
```

Either package contains the same Edge program. The Connector is optional. Neither follows future npm updates. Follow the relevant listing above for installation, permissions and rollback. Do not install an archive over an existing paid or paired profile.

### Eligible file permissions

**Wait for OpenClaw commercial clearance.** On a supported standalone profile, stop the host and return to Shadow. Use `observa-edge permissions --name reports` to review local folders. Choose up to eight folders, up to twelve extensions per folder and up to eight named exceptions. Allow subfolders only where needed. Use unique labels for folders and exceptions. Start with a letter and use up to 40 English letters, digits, spaces or hyphens. Capitalization alone does not distinguish two labels. Existing protected paths stay protected.

Run `observa-edge permissions --samples --name reports` to choose local tests for reading, replacing, editing and patching. Set the result you expect for **all four** samples. Run `observa-edge test --name reports` to compare them with the current local policy. Test your draft separately in the Manager. The design blocks any of these operations you leave out. Review the full Guard plan again. If a local change was interrupted, keep the host stopped and use `observa-edge permissions --resume --name reports` with the same program.

`observa-edge pass --name reports` checks the installation locally. It cannot authorize a purchase. Only after clearance, use `observa-edge upgrade --connect --name reports` on your eligible Guard profile. Keep the terminal open. Sign in as the owner in the browser and match the last eight request characters. Stop on any difference.

Connection shares identifiers, the local profile path, agent name, public keys, configuration fingerprints and signed scope. Check the workspace, installation and offer before proceeding. In Workflow Permissions Manager, preview, test and approve the whole design. Wait for installation confirmation before relying on it.

All four local results must match your expectations before approval. If a revision changes the expected results, close the connection, update them with `observa-edge permissions --samples --name reports` and reconnect. Preview and test again. A draft name lasts for the session only.

[Getting started](https://mcphersonai.com/getting-started) · [OpenClaw guide](https://mcphersonai.com/observa/openclaw) · [Documentation](https://mcphersonai.com/docs) · [Release history](https://mcphersonai.com/releases) · [Verified downloads](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases) · [McPherson AI](https://mcphersonai.com/)

## License

See `LICENSE`, `NOTICE` and `LICENSE-CLARIFICATION-v0.7.4.md` for the existing
plugin's Apache-2.0 grant and service/trademark boundaries. The exact 39-file V7
set in `plugins/openclaw-connector/v7/PROVENANCE.json` is covered by the explicit
Apache-2.0 grant in `LICENSE-V7-v0.8.0.md`. The grant does not extend to separately
distributed private Hosted services, commercial control-plane code or unreleased
SDK software.
