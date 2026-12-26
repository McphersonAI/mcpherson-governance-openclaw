# Observa for OpenClaw

**Control what your AI agents can do. Verify what they actually did.**

McPherson AI builds Observa for people who want to check an agent’s actions and set limits on what it can do. Choose the route that fits your OpenClaw installation.

**New setup, purchases and pairing remain paused.** Check the [OpenClaw notice](https://mcphersonai.com/observa/customer-tests#openclaw-notice) before starting. Keep existing paid, paired and Guard-active installations on their supported versions.

- **I want to prevent a write.** The [Edge Basic installer](release/connector-0.15.0/secondary/README.md) exports Edge Basic 1.9.0 for OpenClaw 2026.11.6. Start with the free local Shadow preview. Decide whether to turn on Guard after reviewing the entire plan.
- **I want to see a record of supported tool attempts and outcomes.** The [Governance Connector](release/connector-0.15.0/primary/README.md) provides opt-in observation on OpenClaw 2026.10.9. It also includes the same optional Edge archive for a separate installation on the supported Edge host.

You do not need both. Neither plugin replaces an installed Edge program automatically. Use the [release guide](release/connector-0.15.0/README.md) for checksums, supported updates and recovery. Download only the verified packages from [Releases](https://github.com/McphersonAI/mcpherson-governance-openclaw/releases). The repository contains historical components for reference, including the 0.8.1 CLI. Use the [v0.13.0 instructions](https://github.com/McphersonAI/mcpherson-governance-openclaw/tree/v0.13.0) only for those earlier versions.

[Explore Observa](https://mcphersonai.com/observa) · [See plans](https://mcphersonai.com/observa#plans) · [Get help](https://mcphersonai.com/observa/support#edge-basic-support)

## License

See `LICENSE`, `NOTICE` and `LICENSE-CLARIFICATION-v0.7.4.md` for the existing
plugin's Apache-2.0 grant and service/trademark boundaries. The exact 39-file V7
set in `plugins/openclaw-connector/v7/PROVENANCE.json` is covered by the explicit
Apache-2.0 grant in `LICENSE-V7-v0.8.0.md`. The grant does not extend to separately
distributed private Hosted services, commercial control-plane code or unreleased
SDK software.
