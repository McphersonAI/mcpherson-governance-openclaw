# Observa Edge Basic installer 1.9.0

Use this plugin on OpenClaw 2026.11.6 with Node 24.22.1 to export a verified local copy of the free Edge Basic installer. You do not need the Governance Connector. Exporting the archive leaves your current Edge installation and customer rights in place.

## Verify and export

Use the Observa Edge Basic installer listing maintained by mcphersonai. Confirm the version and review the requested capabilities before installation. If you downloaded the plugin from the GitHub companion release, verify it with its matching checksum before installing.

    shasum -a 256 -c mcphersonai-observa-edge-basic-openclaw-1.9.0.tgz.sha256

After installing the plugin, use a new, empty directory for the export.

    openclaw observa-edge-installer ./mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz

The export checks the bundled contents and refuses to overwrite an existing file. If the destination exists, choose another empty directory. If verification fails, stop and obtain a verified copy from the official listing.

## Check the Edge archive before use

Run the following from the directory containing the exported file. The plugin archive and the Edge archive have different checksums.

    printf '%s\n' 'a4daae67c70b0a055fa38e2c5aeafe679665a504ac492b099df38e89809e56fc  mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz' | shasum -a 256 -c -

Stop unless the file passes. Check [Observa availability and setup instructions](https://mcphersonai.com/observa) for your exact installation. Keep new setup paused while the availability notice is in effect. Exporting the file does not install Edge or enable purchases.

## Existing installations

Keep your current version if you use Standard, Design Pass, Guard or a paired Lite installation. Do not pair this release with Lite 0.6.3. There is no automatic customer migration.

For an eligible standalone Basic update, stop activity and preserve the original program, profile, workspace, owner keys and signed history. Use the approved program update procedure at the original location. Do not run setup again or use migrate-profile. If an operation is unfinished, identity differs or your previous version is unknown, stop and retain the full installation for recovery. Never delete a journal or purchase again to recover existing access.

An earlier 1.7.x installation may show a failed preview. Returning to that program can restore the same warning. Leave enforcement stopped until the installation passes its supported checks.
