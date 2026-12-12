# McPherson Governance Connector for OpenClaw

## Before changing an installation

Use exact versions together. For this release pair Lite 0.4.3 with n8n Edge 1.7.0, Claude Edge 0.5.0 or OpenClaw Edge 1.5.0. Connector 0.11.0 embeds OpenClaw Edge 1.5.0. Read the npm package version with `npm ls --global --prefix "$OBSERVA_PREFIX" --depth=0`. The unchanged OpenClaw launcher reports its embedded build 1.5.0-rc.3. Do not mix tracks or rely on floating tags.

**Keep production Standard installations on their current exact versions.** Migration of active production-signed Standard state is unverified. Do not upgrade, downgrade, re-enroll or replace signing state to work around this limit. An active OpenClaw Standard entitlement blocks legacy rollback. An installed v2 envelope blocks both legacy transitions, even after expiry or revocation. If eligibility is unclear, leave the installation unchanged. Evaluate separately with new homes and synthetic data.

For an eligible Basic installation, stop dispatch, settle pending actions and return to Shadow. Preserve UNKNOWN for reconciliation. Never replay an uncertain action. Record the installed versions, identities, signed heads and memberships. Back up program prefixes, application lockfiles, physical state homes, keys, policies and evidence privately. Keep the same OS owner, paths and bindings. Use `umask 077` and owner-only program directories outside governed workspaces. Replace all participants together while stopped. Use the documented profile transition only for its exact supported predecessor. Never target an existing installation with a fresh setup command.

Before resuming, compare identities, evidence and membership, run the reciprocal pair checks including `observa-lite test pair` and inspect in Shadow. Guard requires local owner approval. If a check fails, keep dispatch stopped. Before any new effects, reverse any supported profile transition with the successor launcher, then restore the previous exact programs and lockfiles together. Preserve all signed history and recheck readiness. Never overwrite a newer ledger with a backup. If the old release cannot read the state, keep the original installation stopped for reconciliation.

The previous stable set uses Lite 0.4.1 with n8n Edge 1.5.1, Claude Edge 0.3.1 or OpenClaw Edge 1.4.1. The earlier messaging set uses Lite 0.4.2-rc.3 with n8n Edge 1.6.0-rc.5, Claude Edge 0.4.0-rc.3 or OpenClaw Edge 1.5.0-rc.3. Preserve exact versions for historical profiles. Claude 0.5.0-rc.4 and the Edge installer in connector 0.11.0-rc.4 require Lite 0.4.3-rc.9. Do not pair them with this stable release. For the observation connector use a fresh OpenClaw 2026.10.9 profile. Leave existing connectors intact. Keep the separate Edge profile on its qualified host.

Use the canonical connector to install the matching Observa Edge release for OpenClaw.

## Stable release 0.11.0

The outer connector loads on OpenClaw 2026.10.9. Its embedded Edge installer matches npm Edge 1.5.0 byte for byte. WhatsApp qualification applies to the explicit Edge tool on OpenClaw 2026.11.6, Node 24.22.1 and macOS ARM64. The stock WhatsApp channel has a separate execution path.

Pair only with Lite 0.4.3. Check npm ls for Edge 1.5.0. The embedded CLI build string remains 1.5.0-rc.3. The dedicated profile supports five bounded file operations, fixed non-elevated printf, and controlled Slack and Telegram tools. Invoice review is unavailable. No live delivery or human acknowledgment was verified.

The gateway tool ran with controlled provider responses. The canonical ClawHub connector and corresponding GitHub release use the same archive.

Begin in Shadow to preview an action without dispatch. The installation owner can enable Guard from a permitted preview. Guard refuses an unapproved destination before sending. Messaging in this release uses local Basic policy.

Check release availability and the tested host before installing. [Release record](https://mcphersonai.com/releases) · [Runtime compatibility](https://mcphersonai.com/observa/compatibility)

Free, accountless local governance for your AI agents.

AI agent governance means deciding which actions an agent may take and keeping evidence of what happened. Use Observa Edge Basic to try those decisions on a dedicated main-agent profile before trusting it with a workspace. You choose the workspace, protected paths and allowed destinations. Basic runs locally without a subscription, vendor grant or mandatory cloud connection.

**Start in Shadow.** Preview what a rule would do without dispatching the previewed action. When you are ready, review the local bindings and explicitly activate Guard. On the qualified routes below, Guard can refuse a request before it reaches the file, executable or simulator. Installing or updating the connector does not activate Guard.

| Agent request through the Edge plugin | What Guard can do | Limit |
|---|---|---|
| Read or write a file, make an exact edit, add a file by patch, or update one by patch | Permit an enrolled ordinary path or refuse a protected requested path. Patch add requires a new file and patch update checks the original hash. | Bounded regular-file operations, up to 4,096 bytes where applicable. No continuous protection against concurrent path substitution. |
| Run a command | Permit the fixed owner-enabled printf operation. Refuse elevation and out-of-policy requests, including destructive commands submitted to this restricted route. | Fixed command route only. Native exec, shells and indirect execution are outside coverage. |
| Simulate a Telegram or Slack send | Check the bound account, destination and optional thread before accepting or refusing a simulator request. | Loopback simulators only. No live message delivery or WhatsApp coverage. |

Other agents, native tools, alternate plugins and direct OS access sit outside these eight routes. The product provides no OS sandbox.

Edge signs action records locally. Use `observa-edge inspect` to check the signatures and read the history. On Basic, ordinary settled evidence becomes eligible for cleanup **after more than 72 verified hours**. Offline time can extend those three days on the calendar. Unresolved evidence persists. Optionally pair Observa Lite to independently check an enrolled file after a write and sign a MATCH, MISMATCH or UNKNOWN result.

## Install and try Basic

Use the McPherson Governance Connector listing for current OpenClaw installs and updates. This distribution includes the observation connector for OpenClaw 2026.10.9 and an offline installer for Edge 1.5.0. Use stock OpenClaw 2026.11.6 and Node 24.22.1 for the separate Edge profile on Apple silicon macOS or Ubuntu 24.04 x64. Supply Python 3 and a loopback model.

The bundled connector README contains an unversioned ClawHub command that resolves the current default release. For this release, use a fresh OpenClaw 2026.10.9 profile, review the declared capabilities, and install the verified 0.11.0 archive.

```sh
shasum -a 256 -c mcphersonai-mcpherson-governance-openclaw-0.11.0.tgz.sha256 &&
  openclaw plugins install './mcphersonai-mcpherson-governance-openclaw-0.11.0.tgz' --force --accept-capabilities
openclaw plugins inspect mcpherson-governance-connector
```

Use a fresh profile for this installation check. The local-archive install flag also permits replacement when a plugin already exists.

Find `edge/installer.tgz` under the installed package root. Copy it to the Edge environment as `mcpherson-ai-observa-edge-basic-openclaw-1.5.0.tgz`. Verify SHA-256 `7fbf8460e087317fc50b52cf5d7608f08bd46f7f351557905d736af7ca881aab`. With the pinned Edge runtime on PATH, install in a user-owned prefix outside the workspace.

```sh
umask 077
prefix="$HOME/.local/observa-edge-1.5.0"
npm install --offline --ignore-scripts --no-audit --no-fund --global --prefix "$prefix" ./mcpherson-ai-observa-edge-basic-openclaw-1.5.0.tgz
export PATH="$prefix/bin:$PATH"
observa-edge sample "$HOME/edge-tour"
```

Leave the sample running. In a second terminal with the same PATH, run the following.

```sh
observa-edge setup --sample "$HOME/edge-tour" --select
observa-edge status
observa-edge discover
observa-edge test
observa-edge preview read "$HOME/edge-tour/workspace/area/protected"
observa-edge guard --show
```

To enforce the displayed bindings, run `observa-edge guard`, review the paths, signing identities and destinations, and type GUARD. In the sample terminal enter `ordinary`, then `protected`. Inspect both results with `observa-edge inspect`. Run `observa-edge disable` to close admission. The embedded installer README covers optional Lite pairing and recovery.

## Enroll an existing Edge profile in Standard

For an existing Basic installation, follow the verified migration in the Edge release notes before replacing its program files. After installing the bundled Edge package, run `observa-edge upgrade` in the initialized profile. Check the confirmation code in the canonical Dashboard opened by the command on port 9446, review Edge Standard at $9.99 per month for this installation, then approve the custom runtime policy in Design. Keep the terminal open until it reports **Installation acknowledged**. Standard retains seven days of ordinary history. The owner controls Guard activation locally. Lite has its own subscription. At expiry, the Edge installation returns to Basic.

## Connector compatibility

The connector keeps its configuration key, observation controls and CLI aliases. Edge uses its own owner-selected profile and the command `observa-edge`. Existing connector credentials and signed records stay with their original installation. Upgrading the listing delivers the installer file. Setting up or upgrading an Edge profile is a separate local owner action.

## Historical connector guide

# Observa local CLI — 0.8.1

Observa connects supported OpenClaw runtime events to local evidence and Hosted
Observa. Version 0.8.1 (a security patch of 0.8.0) is qualified for **OpenClaw 2026.10.9** within the runtime,
evidence and enforcement limits below.

## Start here

After installing the connector and starting your OpenClaw gateway:

```sh
observa access
observa access status
observa pair
observa doctor
```

`access` guides you through your name, email, workspace/organization, intended
use, confirmation and email verification. It saves a private request receipt so
`access status` can check the same request. Approval, account sign-in and pairing
are separate steps: an access request alone does not pair an installation.
`pair` accepts your pairing code through hidden terminal input; do not put codes
or credentials in command arguments.

You do not normally supply a Hosted server address. The CLI resolves a saved
request's origin, a private trusted access binding, the selected profile's Hosted
configuration, or the verified public onboarding origin recorded in
`cli/trusted-hosted.json`. Explicit `--api-url` remains available for advanced
operators. Saved requests cannot silently change origin. Redirects are refused.
The currently verified beta origin requires connectivity to the Hosted service;
this release does not claim an internet-public ingress independent of that service.

```sh
observa status       # actual local configuration and retained evidence
observa doctor       # local diagnostics and paired Hosted health
observa stop         # safely stop observation and delivery
observa enable       # resume observation; restart gateway if instructed
observa --help
```

`status` is offline. Configured/enabled does not prove that a gateway is running.
`doctor` checks the supported runtime evidence, local proof integrity, delivery
backlog and authenticated Hosted binding; it reports incomplete setup rather
than inventing a healthy installation. `stop` preserves configuration,
credentials, evidence and pending delivery. Other OpenClaw tools continue to
operate. If the isolated synthetic bound tool was explicitly configured, it
refuses new effects while observation controls are stopped.

## Security changes in 0.8.1

0.8.1 remediates the two findings of the ClawHub scan of 0.8.0:

- **Command secrets.** Hosted SHADOW evaluation no longer receives command text.
  Leading `NAME=value` assignments are skipped only when literal-safe and are
  never sent. Executable names travel only as a reviewed canonical name (for
  example `ls`, `curl`, `touch`) or as the class `observa:unlisted-executable`.
  The argument digest is an HMAC under a per-installation key that stays on
  this machine (`shadow-argument-digest.key`, mode 0600).
- **Stop.** After `observa stop` (or `enabled: false`, or an unreadable or invalid
  stop/disable control file), no new activity is recorded locally and nothing is
  sent to Hosted, including for calls already in progress. Kill switch and system
  lock keep their documented behaviour (no Hosted contact, local records
  retained); an unreadable kill-switch or lock file is treated as active and
  behaves the same way.

Known limitations:

- Shadow evaluation classifies only the first command word: `touch x; rm y` is
  evaluated as `touch`, and wrappers such as `env` or `sh` are evaluated as the wrapper.
- Commands whose leading `NAME=value` assignments or command word Observa cannot
  safely parse (quoting, expansion, redirection, Unicode or control characters, a
  carriage return in the command word) are recorded locally as `NOT_EVALUATED`.
  Arguments after the command word are never parsed or sent. `observa status` reports them as a coverage
  limitation; they are not covered, verified or approved. The OpenClaw command
  itself always runs normally.
- A Hosted request already sent when stop lands cannot be recalled; its delivery
  acknowledgement may still be recorded locally.
- If the argument-digest key file is unreadable or invalid when Observa first
  needs it, Observa sends no evaluations (reported as
  `argument_digest_key_unavailable`) until the file is valid again or an operator
  removes it so a new key is created; an invalid file is never silently replaced.

## Installation and CLI collisions

The existing OpenClaw distribution channel is ClawHub's **code-plugin** package
`@mcphersonai/mcpherson-governance-openclaw`. The established install command is:

```sh
shasum -a 256 -c mcphersonai-mcpherson-governance-openclaw-0.11.0.tgz.sha256 &&
  openclaw plugins install './mcphersonai-mcpherson-governance-openclaw-0.11.0.tgz' --force --accept-capabilities
```

Use the release's verified version and artifact identity when performing an
upgrade. Restart the selected gateway to register the plugin and
refresh its CLI launchers. Do not reset OpenClaw memory, agents or state.

The stable plugin configuration key is `mcpherson-governance-connector`; it
intentionally differs from the package name. Existing configuration remains
under this key.

When Observa Local Node owns `observa`, use the namespaced OpenClaw command:

```sh
observa-openclaw access
observa-openclaw access status
observa-openclaw pair
observa-openclaw status
observa-openclaw doctor
observa-openclaw stop
```

The connector never overwrites Local Node, unknown commands or package-manager
links. It creates `observa-openclaw` alongside the verified OpenClaw launcher when
that name is available. If either name is occupied or the launcher directory is
unwritable, gateway diagnostics provide the verified installed CLI's direct
`node …/observa.mjs` fallback. Namespace failures are recorded, not hidden.

## Runtime and evidence boundaries

The tested target is the official OpenClaw `v2026.10.9` source commit
`8b18b5578f66eab1501cba4cef2310d88bfb9a41`. Its Node engine requirement is
`>=24.22.1 <25 || >=26.12.1`; qualification uses Node 24.22.1 on macOS arm64.
A declared Node range is not a test claim for every Node version, platform or
OpenClaw release. Plugin APIs remain version-pinned and subject to upstream change.

The exact upstream installation is not free of dependency advisories. The
October 30 audit reports six affected package entries (four high, two moderate),
including OpenClaw's pinned undici 8.11.2 and zod 4.6.5. This connector adds no npm
runtime dependencies and does not patch or certify the host. Compatibility tests
do not establish that untrusted host networking or other OpenClaw features are safe.

The adapter registers supported tool, session and model lifecycle hooks. It does
not read OpenClaw's private agent/session database or infer execution from the
configured agent roster. The connector owns a separate `native-v1/evidence.sqlite`
inside its existing state directory. Signed, chained records and delivery intent
commit together with full SQLite synchronization. Replay indexes and acceptance
indexes are verified against signed evidence in one consistent database snapshot.

Before/after tool evidence uses deployment, agent, run, tool-call and tool
identity. Optional session identities are correlated when present. Missing or
contradictory identity remains unresolved. A missing, asynchronous or unrecognized
result is `UNKNOWN`; a tool return does not prove a business outcome. No prompt,
argument body, result body or raw exception text is stored in the native journal.
Session identifiers and local run/call references are hashes. The existing closed
Hosted v2 envelope retains its bounded, screened native run/tool-call identifiers
for exact execution linkage; those identifiers are part of durable delivery intent.

Supported completed, failed or timed-out observations use the existing Hosted
`/v1/observations` v2 contract. UNKNOWN outcomes, lifecycle metadata and bound-policy
evidence remain local. Current Hosted native-v3 is specific to another adapter;
it does not accept OpenClaw. This connector does not relabel OpenClaw events to
fit it. Existing receipts and their schemas remain intact.

Delivery completes only after authenticated HTTPS acceptance with the exact
request hash and a durable local acceptance record. Requests remain bound to the
capture-time credential, origin and deployment. Re-pairing or credential rotation
does not silently redirect old evidence. Network failures retain pending evidence
for retry/restart. The current Hosted route has a five-minute freshness window
and refuses consumed-nonce/correlation replay: a lost acknowledgement or expired
request remains unresolved, even if a server row might exist. A 409 is never
reported as acceptance. These limits prevent a universal eventual-delivery claim.

## First bound operation

**Customer enforcement is disabled by default.** The optional binding currently
permits isolated synthetic qualification only. It registers one connector-owned
tool, `observa_bound_write`, for exclusive creation of a bounded synthetic text
file beneath the connector's `bound-synthetic` directory.

The actual OpenClaw `before_tool_call` hook invokes the unchanged V7 deterministic
evaluator. The adapter consumes its decision; it does not decide policy itself.
The vocabulary is ALLOW, DENY, REQUIRE_APPROVAL, ABSTAIN, INDETERMINATE and ERROR.
Only a valid permit proceeds. A supported interactive host approval is bound to
the exact request and re-evaluated by V7. `allow-always` is not offered. The tool
also checks the exact parameter digest and unchanged policy at execution, and
persists a single-use claim before creating a file. Uncertain crash-after-effect
claims remain consumed after restart.

Ordinary shell `exec`, file `write`/`edit`/`apply_patch`, other plugin tools, MCP
routes, native harness tools, subagent tools, gateway commands and external
processes are **not governed by this policy binding**. A subagent cannot invoke
this bound tool under an unapproved agent identity, but that does not govern its
other tools. OpenClaw may expose routes that do not run these hooks; direct access
to this bound executor still requires its exact unconsumed permit. Neither this
hook nor its synthetic tests establish comprehensive enforcement or independent
certification.

Production activation requires separate Control Gate C qualification, explicit
customer authorization and a separately accepted activation path. This release
has no production-enforcement switch. V7 evaluator records retain their own
SIMULATION/NONE posture; the synthetic host binding and actual downstream outcome
are recorded separately.

## Advanced compatibility

`request-access` remains an alias for `access`; `request-status` remains an alias
for `access status`. Existing advanced commands remain available: `agents`,
`agent`, `activity`, `decisions`, `hosted-health`, `identify`, `enable`, `disable`,
`killswitch`, `lock`, `credential rotate`, `credential recover`, `unpair` and
`uninstall`. Existing flags and `observa-pair` / `observa-openclaw-ctl` entrypoints
are retained. Use `<command> --help` for exact options.

`activity` and `decisions` retain their existing receipt/counterfactual views;
they are not a complete projection of the new native journal. `status` reports
native evidence integrity and delivery backlog separately. Profile selection and
state-path safety checks apply to all commands.

Preserve the original 0.7.4 artifact, state directory and any configuration
backups before an upgrade. Rolling package code back does not require deleting
native evidence; an older connector simply does not consume the new journal.
Remove a newly configured synthetic binding from the active configuration before
using code whose configuration schema predates that field. Do not delete proof,
credentials, memories, backups or worktrees to repair an installation.

## License

See `LICENSE`, `NOTICE` and `LICENSE-CLARIFICATION-v0.7.4.md` for the existing
plugin's Apache-2.0 grant and service/trademark boundaries. The exact 39-file V7
set in `plugins/openclaw-connector/v7/PROVENANCE.json` is covered by the explicit
Apache-2.0 grant in `LICENSE-V7-v0.8.0.md`. The grant does not extend to separately
distributed private Hosted services, commercial control-plane code or unreleased
SDK software.

## Isolated WhatsApp tool

Use `observa-edge-whatsapp extension-path` to locate the separate OpenClaw tool. Configure a fresh private profile with `observa-edge-whatsapp configure PARENT OPENCLAW_STATE BINDING_JSON` using sender, destination and graphVersion. Keep the bearer token in OBSERVA_WHATSAPP_TOKEN. Configure the optional plugin and allow its tool as described in whatsapp/openclaw/README.md. Start in Shadow. The existing eight Edge routes, connector observation plane and this optional tool have independent scope. Qualification covers synthetic inputs and controlled sends on macOS ARM64, stock OpenClaw 2026.11.6 and Node 24.22.1. Provider-account tests require separate authorization. Update all participating clients to the same cohort for guided pairing.
