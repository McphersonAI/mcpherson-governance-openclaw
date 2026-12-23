# Release v0.15.0

The Governance Connector 0.15.0 for OpenClaw 2026.10.9 updates the optional offline installer and keeps Shadow observation independent. The standalone installer 1.9.0 for OpenClaw 2026.11.6 exports the same free Edge Basic 1.9.0 program without the connector. Use Node 24.22.1. Choose one listing and check its availability before updating.

- [Connector instructions](primary/README.md)
- [Standalone installer instructions](secondary/README.md)

Use the official mcphersonai listing with the exact version and review capabilities before confirming. For offline use, download both the archive and matching .sha256 file from this release, then follow the linked checksum instructions before selecting the verified local archive in the plugin installer. Verify the plugin name and version after installation. Keep new Edge setup paused while the availability notice applies. No paid or pairing change is included.

## Updating and recovering

Update manually only from Connector 0.13.0 or standalone installer 1.7.0 on the corresponding host above. Stop activity first. Keep a complete restorable snapshot of the stopped host, including the plugin, registry, settings, workspace and signed history, and keep the original verified archive. Stop on pending work, changed identity or unknown history. Use the supported plugin update route when available. Do not force an overwrite. Compare the plugin identity, settings, retained records and exported digest before resuming. If any check fails, keep the host stopped, preserve the failed state separately and restore the full original snapshot at the original location. Verify the previous plugin version and retained records before resuming. Do not overwrite newer customer work or replay pending actions.

## Rebuild the five release files

Use the exact previous GitHub v0.13.0 archives and the matching Edge Basic 1.9.0 npm archive. Run from this directory with a new output directory and Python 3. The script checks all input hashes and file inventories, then verifies the output archive hashes. Use the release files only if all checks succeed.

    python3 -IB release.py mcphersonai-mcpherson-governance-openclaw-0.13.0.tgz mcphersonai-observa-edge-basic-openclaw-1.7.0.tgz mcpherson-ai-observa-edge-basic-openclaw-1.9.0.tgz output

See the LICENSE, NOTICE and distribution terms in the applicable packages. The source fragments here are rebuild inputs. Install only the complete verified packages.
