# Observa for OpenClaw

**Control what your AI agents can do. Verify what they actually did.**

McPherson AI builds Observa for people who want to check an agent’s actions and set limits on what it can do. Choose the route that fits your OpenClaw installation.

**Setup and new purchases are paused** until [OpenClaw clearance](https://mcphersonai.com/observa/customer-tests#openclaw-notice). Keep working installations in place. Do not pair Edge 1.9.0 with Lite 0.6.3. Keep existing paid, paired and Guard-active installations on their supported versions.

For example, protect a signed agreement while letting an agent replace a draft. Preview both decisions in Shadow. Enable Guard only after reviewing the folders and tools.

[![See how Observa handles an agent’s request](https://raw.githubusercontent.com/McphersonAI/Mcphersonai-Site/5a19b0667ca342f450339f513e29cffe01e1d02d/assets/video/flagship.png)](https://mcphersonai.com/observa#completed)

[Watch the 2-minute overview or read the transcript](https://mcphersonai.com/observa#completed). The example uses n8n.

- **I want to prevent a write.** The [Edge Basic installer](release/connector-0.15.0/secondary/README.md) exports Edge Basic 1.9.0 for OpenClaw 2026.11.6. Start with the free local Shadow preview. Decide whether to turn on Guard after reviewing the entire plan.
- **I want to see a record of supported tool attempts and outcomes.** The [Governance Connector](release/connector-0.15.0/primary/README.md) provides opt-in observation on OpenClaw 2026.10.9. It also includes the same optional Edge archive for a separate installation on the supported Edge host.

You do not need both. Neither plugin replaces an installed Edge program automatically. Use the [release guide](release/connector-0.15.0/README.md) for checksums, supported updates and recovery. Download only the verified packages from [Releases](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases). The repository contains historical components for reference, including the 0.8.1 CLI. Use the [v0.13.0 instructions](https://github.com/McphersonAI/mcpherson-governance-openclaw/tree/v0.13.0) only for those earlier versions.

## First successful check

Follow the guide for **one** download. The standalone installer exports a program you install yourself. Run its sample in a private workspace and look for **PASS** and **SHADOW**. The Connector has a separate opt-in journal. Check its local status before enabling observation. A local receipt alone cannot establish an independent downstream result.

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

## Help and technical documentation

- [Getting started](https://mcphersonai.com/getting-started) · [OpenClaw guide](https://mcphersonai.com/observa/openclaw) · [Support](https://mcphersonai.com/observa/support)
- [Technical documentation](https://mcphersonai.com/docs) · [Compatibility](https://mcphersonai.com/observa/compatibility) · [Licensing](https://mcphersonai.com/observa/licensing)
- [Verified downloads and checksums](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases) · [Release history](https://mcphersonai.com/releases)
- [Explore Observa](https://mcphersonai.com/observa) · [McPherson AI](https://mcphersonai.com/)

## License

See `LICENSE`, `NOTICE` and `LICENSE-CLARIFICATION-v0.7.4.md` for the existing
plugin's Apache-2.0 grant and service/trademark boundaries. The exact 39-file V7
set in `plugins/openclaw-connector/v7/PROVENANCE.json` is covered by the explicit
Apache-2.0 grant in `LICENSE-V7-v0.8.0.md`. The grant does not extend to separately
distributed private Hosted services, commercial control-plane code or unreleased
SDK software.
