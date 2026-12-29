# M3 probe evidence and port decision (2026-12-29)

Source: [Terminus-M3-Probe](https://github.com/EmilyUwU666/Terminus-M3-Probe), especially `docs/terminus-m3-jetsam-2026-12-28.md` and `docs/m3-memory-remediation-plan.md`.

## Verified device baseline
- iPad Air M3, machine `iPad15,4`, iPadOS 27.0.1 (build `24A446`), 16 KiB pages.
- A read-only 60-second diagnostic stayed near 29–31 MiB resident memory.
- A native Terminus START attempt reached initialization, kernelcache layout derivation and KASLR disclosure start, but **did not confirm KASLR or kernel read/write**.
- A JetsamEvent reported `vm-compressor-space-shortage` and ~6.24 GiB resident footprint. The termination mechanism is confirmed; the responsible allocation is not.
- The reported process memory allowance is not a guaranteed safe resident limit.

## Decision
**NO-GO for enabling Dopamine bootstrap or attempting M3 jailbreak installation.** There is no verified M3 kernel read/write chain, no verified M3 PPL bypass, and no validated end-to-end startup. An IPA build or metadata test passing is insufficient.

## Read-only next steps
1. Keep Terminus-M3-Probe as the isolated diagnostics project; do not merge its START path into Dopamine.
2. Correlate timestamps from one exported memory log and a matching JetsamEvent to identify the last completed stage.
3. Review kernelcache parsing and cleanup paths for malformed input without running exploit payloads.
4. Keep GitHub Actions checks limited to source/metadata validation and compilation. Never label the resulting IPA M3-compatible.
5. Revisit port feasibility only after independent evidence of stable kernel primitives and a suitable memory-protection bypass.

## Status legend
- **Observed:** process termination under memory pressure.
- **Not established:** cause of pressure, KASLR disclosure, kernel R/W, PPL bypass, Sileo or tweak injection.
