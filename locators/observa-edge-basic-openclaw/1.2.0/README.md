# Observa Edge Basic for OpenClaw 1.2.0

Edge Basic runs locally on a dedicated main-agent profile of stock OpenClaw 2026.11.6, using official Node 24.22.1 on Apple silicon macOS or Ubuntu 24.04 x64. Basic requires Python 3 (3.10 or later on Ubuntu), local owner access and a loopback model. Installation starts in Shadow. Guard requires owner consent and has no vendor account, grant, action quota or expiration.

## Install and take the first tour

Verify the archive with the SHA-256 in your release receipt. For a preinstalled stock runtime, put the pinned Node and OpenClaw launchers on PATH. Run the following with the npm archive filename supplied to you. Choose a user-owned prefix outside every governed workspace. The existing public connector can retain its own prefix, profile and public command names.

```sh
umask 077
prefix="$HOME/.local/observa-edge-1.2.0"
npm install --offline --ignore-scripts --no-audit --no-fund --global --prefix "$prefix" ./mcpherson-ai-observa-edge-basic-openclaw-1.2.0.tgz
export PATH="$prefix/bin:$PATH"
observa-edge --help
observa-edge sample "$HOME/edge-tour"
```

The sample prompts for your runtime paths and prepares disposable files and loopback receivers. Leave it running. In a second terminal with the same PATH, run the following. Enter a profile name and confirm your pinned executables when prompted.

```sh
observa-edge setup --sample "$HOME/edge-tour" --select
observa-edge status
observa-edge identity
observa-edge discover
observa-edge preview read "$HOME/edge-tour/workspace/area/protected"
observa-edge guard
```

Review the displayed physical profile, workspace, eight signing identities, paths, fixed printf permission and simulator destinations. Type GUARD only to authorize those exact bindings. Enter ordinary and protected in the sample terminal for a permitted read and refused protected read. Then run `observa-edge inspect`, `observa-edge disable`, and enter quit in the sample terminal. The profile retains the signed history.

For the ClawHub archive use a separate stock **installer profile**, then install the exported npm file with the command above. The locator has its own plugin ID and command. Verify the ClawHub archive digest first. Use an empty physical installer profile and the pinned stock launcher. Stock requires explicit acceptance for a reviewed local archive. The eight-route governed profile is created separately by setup.

```sh
(
  export OPENCLAW_STATE_DIR="$HOME/observa-installer-profile"
  export OPENCLAW_CONFIG_PATH="$OPENCLAW_STATE_DIR/openclaw.json"
  openclaw plugins install ./mcphersonai-observa-edge-basic-openclaw-1.2.0.tgz --force --accept-capabilities
  openclaw observa-edge-installer ./mcpherson-ai-observa-edge-basic-openclaw-1.2.0.tgz
)
```

## Commands

All commands support --help. Operational commands accept --profile NAME and --json. The CTL resolves an explicit --profile first, then OBSERVA_EDGE_PROFILE, then the name explicitly saved by select or setup --select. An unknown name or changed configuration stops the command. OBSERVA_EDGE_HOME selects the private registry directory. Its default is ~/.observa-edge. Use the same owner account, groups, and umask 077 for stock and CTL.

| Command after observa-edge | Result |
|---|---|
| --help / --version | Installed syntax and CTL version |
| sample DIRECTORY [--node NODE --stock ENTRY] | Start a disposable loopback tour |
| setup | Guided setup for a prepared sample or owner-supplied workspace, paths, local model, fixed printf and simulator bindings |
| setup --name NAME --sample DIRECTORY [--select] | Enroll prepared sample in Shadow |
| setup --name NAME --profile-dir DIRECTORY --owner-file FILE --node NODE --stock ENTRY [--select] | Enroll an owner-supplied installation without prompts |
| setup --existing --name NAME --profile-dir DIRECTORY [--select] | Register the physical path and config digest of an existing installation or stopped restricted beta |
| select NAME | Save the explicit default |
| status | Show each route's admission state and identity |
| identity [--json] | Read the installation descriptor, route contracts and verified Ed25519 public keys |
| discover | Read stock agent list and configured tools |
| test pair [--member LITE_ID] | Authenticate the enrolled Lite and test its configured file source without dispatch. With two members, select one explicitly. |
| test | Verify stock runtime and route bindings, eight signed histories, current mode and a dispatch-free protected write policy preview. Works without Lite. |
| preview read\|write\|edit\|patch-add\|patch-update PATH | Check the requested file path with zero dispatch |
| preview exec true\|false | Check a fixed printf request with or without elevation |
| preview telegram ACCOUNT CHAT THREAD | Check a simulated Telegram destination |
| preview slack TEAM ACCOUNT CHANNEL THREAD | Check a simulated Slack destination. Use none for an absent thread on either provider. |
| guard --show | Review authorization and obtain a current digest without opening admission |
| guard / guard --approve DIGEST | Type GUARD interactively or explicitly approve the displayed digest in automation |
| inspect [--json] | Verify and read retained histories on all eight routes. JSON includes the records, public keys and chain heads. |
| disable / shadow | Close new admission and return settled routes to Shadow |
| migrate-beta / rollback-beta --beta-kit DIRECTORY --confirm-stopped | Convert a stopped, settled installation in place |

For an owner-supplied installation, run setup and leave the prepared sample directory blank to enter your bindings. For automation, kit/SETUP.md defines the reviewed local binding inputs. The supplied sample generates the entire file. Set the model endpoint, enrollment roots, protected paths, fixed printf permission and both loopback targets to the intended values. Keep the file owner-only outside governed roots. Use setup once. Subsequent commands use the saved installation. For noninteractive sample or setup, supply both --node and --stock. Never approve a digest calculated from an unattended fresh preview without independent owner review.

## Coverage and evidence

Five requested-path operations cover bounded read, write, exact edit, one original-hash-bound patch update, and exclusive patch add. Applicable regular file operations have a 4,096-byte bound. Exec covers fixed owner-enabled printf and the qualified direct refusals. Telegram and Slack record simulator acceptance for a bound account, destination and optional thread. The boundary is the plugin-owned main-agent route. Native or indirect tools, shells, other agents, alternate plugins, direct OS access, concurrent substitution, WhatsApp and live delivery are outside it.

Inspect HOLD or UNKNOWN before further action. A pending admission can already have produced its effect and blocks the route. Disable closes admission first. Restart preserves custody. Ordinary settled replay protection covers 24 verified awake hours. Ordinary evidence becomes eligible for cleanup after more than 72 verified hours. Offline time can extend both calendar periods. Unresolved evidence persists. Linux fixed-command owner recovery and physical-host power loss remain outside qualification. kit/GUIDE.md gives the original owner recovery procedure for qualified macOS fixed printf.

A standalone test signs a fresh, dispatch-free policy evaluation and verifies all eight existing route histories. A paired test returns a separate readiness receipt for the selected member. Exit 0 means ready, 2 means unpaired or on hold, and 3 means evidence is unavailable. Readiness applies to the enrolled `q51_file_write` and `file-sha256/1` relationship. Actual effects require the owner-authorized isolated qualification fixture.

## Pair Lite with the file-write route

Use a separate Lite home for each observer. Enroll one existing regular, single-link file of at most 4096 bytes in an owner-approved workspace root. Select Lite's installed executable and this Edge profile. In these examples FILE, LITE_HOME and LITE_CTL are absolute paths and NAME is your saved Edge profile.

```sh
"$LITE_CTL" connect-source "$LITE_HOME" file-sha256/1 "$FILE"
observa-edge pair lite "$LITE_HOME" --profile "$NAME" --lite-ctl "$LITE_CTL"
observa-edge members --profile "$NAME"
observa-edge member status "$LITE_ID" --profile "$NAME"
```

The preview names the Edge installation, write-route signer, Lite member, physical file, tenant, target and operation. Review it before typing PAIR. In automation pass the displayed confirmation with `--confirm DIGEST` within five minutes. Use the Lite ID from the result. A second Lite home uses the same commands. To initiate on Lite, run `observa-lite pair edge HOME --edge-ctl ABSOLUTE_EDGE_CTL -- --profile NAME --lite-ctl ABSOLUTE_LITE_CTL`.

After a stock write, choose its terminal row in `observa-edge inspect --profile NAME --json`. Its action reference is the native digest of that complete row. Supply an owner-only JSON witness with `action`, the exact absolute `path`, `text` and `requestId` from the original request. Run `observa-edge member verify LITE_ID --profile NAME --witness FILE`. For a protected refusal, enroll the protected file explicitly, take `observa-lite loop snapshot HOME` with `{}` on standard input immediately before the request, then add its `facts` object as `expected` to the witness. Keep witness contents local. Lite independently hashes its enrolled file and signs MATCH, MISMATCH or UNKNOWN. The Edge verifies the original receipt. The observation establishes file state. Causation stays UNKNOWN.

A membership is local to its signer, target and enrollment epoch. Status reports a live authenticated peer or UNKNOWN and labels previously authenticated results as historical. Use `observa-edge unpair lite LITE_ID --profile NAME` to preview and confirm removal. An unavailable peer leaves removal pending after local closure. Repeat the operation after the peer returns, reviewing a fresh confirmation if the prior one expired. Re-enrollment uses a new epoch. Each side retains evidence and replay history. The stock runtime can operate with zero Lite homes or while a peer is offline.

## Upgrade, rollback and uninstall

For a 1.0.0 installation, use a separate 1.2.0 program prefix and the same saved physical profile. To roll back operationally, stop the stock process, check custody, and switch the CTL path to the preserved 1.0.0 prefix. The old CTL operates the standalone installation. Keep the local membership directory, both Lite homes and signed histories in place. Return to the 1.2.0 prefix to resume membership operations.


Keep the restricted beta archive, extracted kit, notices, and the new installer. Stop the stock process and allow outstanding operations to settle. Disable Guard using the currently installed edition. Inspect history and back up the stopped physical profile to owner-controlled storage. Keep unresolved UNKNOWN in its original installation. Restoring a stale backup for dispatch can repeat a settled effect.

Register the existing profile with setup --existing. Run migrate-beta with the original extracted kit directory, then status, identity and inspect. Compare all eight prior public keys and history. The same profile starts in Shadow. Review fresh coverage before a new activation. If interrupted, leave stock stopped and repeat the same transition. For rollback, stop stock, disable the successor, inspect and run rollback-beta. Resume using the original beta in Shadow under its original grant rules. Rollback requires a migrated profile. Duplicate retained occurrences may require ordinary cleanup before rollback.

For a grantless PR #16 installation, register the existing profile with setup --existing and compare identities in Shadow. The engine is byte-identical, so reversing the CLI-only installation uses the original extracted grantless kit against the same stopped profile. For clean installs there is no historical beta to restore.

To uninstall, disable, stop stock, and inspect and retain the profile, including keys, signed evidence and pending admissions under the owner's control. Run `npm uninstall --global --prefix "$prefix" @mcpherson-ai/observa-edge-basic-openclaw`. Remove the separate locator with `openclaw plugins uninstall observa-edge-basic-openclaw` in its installer profile. Keep or archive the private selection registry for later reinstallation.
