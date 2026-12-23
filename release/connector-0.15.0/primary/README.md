# McPherson Governance Connector 0.15.0

Use this connector with OpenClaw 2026.10.9 to observe tool activity. Its default Shadow mode records observations after tool use. It does not block tool calls. Installing the connector leaves any existing Observa Edge program and its customer rights in place.

## Check the connector

Use the McPherson Governance Connector listing maintained by mcphersonai. Confirm the version and review the requested capabilities before you install. For a downloaded companion archive, obtain the matching checksum from the official release and verify it before installation.

    shasum -a 256 -c mcphersonai-mcpherson-governance-openclaw-0.15.0.tgz.sha256

Stop on any mismatch. If the connector is already present, use its supported update path. Do not force replacement. After installation, verify the plugin identity and your existing observation settings.

    openclaw plugins inspect mcpherson-governance-connector

## Optional offline Edge installer

Edge Basic is free and separate from the observation connector. The package includes a copy of Edge Basic 1.9.0 for a compatible OpenClaw 2026.11.6 environment. You can keep using the connector without installing Edge. If you only need the Edge installer, use the standalone listing when available. Choose one acquisition path.

Copy the file edge/installer.tgz from the installed connector package into an empty directory as mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz. Do not overwrite an existing installer.

## Check the Edge archive before use

Run the following from the directory containing the exported file. The plugin archive and the Edge archive have different checksums.

    printf '%s\n' 'a4daae67c70b0a055fa38e2c5aeafe679665a504ac492b099df38e89809e56fc  mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz' | shasum -a 256 -c -

Stop unless the file passes. Check [Observa availability and setup instructions](https://mcphersonai.com/observa) for your exact installation. Keep new setup paused while the availability notice is in effect. Exporting the file does not install Edge or enable purchases.

## Existing installations

Keep your current version if you use Standard, Design Pass, Guard or a paired Lite installation. Do not pair this release with Lite 0.6.3. There is no automatic customer migration.

For an eligible standalone Basic update, stop activity and preserve the original program, profile, workspace, owner keys and signed history. Use the approved program update procedure at the original location. Do not run setup again or use migrate-profile. If an operation is unfinished, identity differs or your previous version is unknown, stop and retain the full installation for recovery. Never delete a journal or purchase again to recover existing access.

An earlier 1.7.x installation may show a failed preview. Returning to that program can restore the same warning. Leave enforcement stopped until the installation passes its supported checks.
