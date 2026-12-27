**Protect a file before your agent writes to it.** Start here for free local controls. **Setup and new purchases are paused** until [OpenClaw clearance](https://mcphersonai.com/observa/customer-tests#openclaw-notice). Keep working installations in place. Do not pair Edge 1.9.0 with Lite 0.6.3.

## Give OpenClaw a safe place to work

Imagine asking an agent to update a proposal. You want it to replace a draft and leave the signed copy alone.

With McPherson AI’s Observa Edge, **Shadow** previews both decisions without writing a file. Turn on **Guard** to allow eligible draft changes and refuse writes to the protected copy or outside the approved folder. Inspect signed records on your Mac.

**Control what your AI agents can do. Verify what they actually did.**

This plugin exports the free Edge Basic 1.9.0 program. You install it when you choose. It does not replace Edge automatically. You can use Edge without Lite or the [Governance Connector](https://clawhub.ai/mcphersonai/plugins/mcpherson-governance-connector).

[![See how Observa handles an agent’s request](https://raw.githubusercontent.com/McphersonAI/Mcphersonai-Site/5a19b0667ca342f450339f513e29cffe01e1d02d/assets/video/flagship.png)](https://mcphersonai.com/observa#completed)

[Watch the 2-minute overview or read the transcript](https://mcphersonai.com/observa#completed). The example uses n8n.

## Get the installer

Continue only if [your version is cleared](https://mcphersonai.com/observa/openclaw) for setup.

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
f835d237a37a925b7f6fd257a757fa259f2f0b920687534acefdb6f631583648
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

## Privacy and limits

- **Local use** — Basic needs no account. There is no per-action governance fee for covered local operations. Private keys, configuration and signed receipts belong on your computer. Paid enrollment and delivery require an authenticated connection.
- **Coverage** — Only the listed tools in the enrolled main-agent profile are covered. The write example replaces an existing eligible file of up to 4,096 bytes. Direct operating system access, other agents and alternate tools remain outside that scope. Messaging examples use local simulators. Keep real credentials out of the sample.
- **Evidence** — A local decision is different from independent verification of the outcome. Do not pair OpenClaw 1.9.0 with Lite 0.6.3. Keep a working pair on its supported versions.

## Manual updates and recovery

**Keep paid, paired, Guard-active and unrecognized installations on their working version.** A package manager can replace the program before the local checks run. Avoid unqualified updates through `latest`.

**Running 1.7.0 or 1.7.1?** A standalone test can report `TEST_PREFLIGHT_FAILED`. Keep Guard off. Do not reinstall, reset the profile or delete receipts to clear that message. Check the [maintenance notice](https://mcphersonai.com/observa/customer-tests#openclaw-notice).

Only a stopped, standalone Basic installation in Shadow on 1.7.0, 1.7.1 or 1.8.0 is a candidate for manual program replacement. Verify the package version in your package manager. The 1.7.0 launcher can display `1.6.0`. Stop if you cannot confirm the installation identity. Check [supported versions](https://mcphersonai.com/observa/compatibility) first. If cleared, save a private copy of the complete profile, settings, keys, signed receipts, workspace and original verified program. Stop if any operation is unresolved.

Replacing the program alone does not make a historical profile eligible for a new purchase. Use the original installation prefix and the exact approved package. Keep the original profile in place. Do not run setup again, `migrate-profile` or `rollback-profile`. Compare the installation identity and signed records, then run the standalone test in Shadow before resuming. If needed, restore only the verified previous program at its original location. Keep the latest customer state intact.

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

## Help and technical documentation

- [Getting started](https://mcphersonai.com/getting-started) · [OpenClaw guide](https://mcphersonai.com/observa/openclaw) · [Support](https://mcphersonai.com/observa/support)
- [Technical documentation](https://mcphersonai.com/docs) · [Compatibility](https://mcphersonai.com/observa/compatibility) · [Licensing](https://mcphersonai.com/observa/licensing)
- [Verified downloads and checksums](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases) · [Release history](https://mcphersonai.com/releases)
- [Explore Observa](https://mcphersonai.com/observa) · [McPherson AI](https://mcphersonai.com/)
