# M3 Terminus READY observation

Date reported: 2026-12-29 (local screenshot shows 00:26).
Device: iPad Air M3 (`iPad15,4`), iPadOS 27.0.1 (`24A446`).

## User-observed evidence
The provided Terminus screenshot reports:
- Exact-build kernelcache loaded and layout derived.
- KASLR disclosure completed, reporting slide `0x41574000`.
- `KRW model templates verified`, `KRW ANE transport ready`, and `KRW carrier selected: socket`.
- `KRW ready` and `Kernel buffer read/write is active`.
- The user subsequently confirmed the app **stayed open**, rather than crashing.

This supersedes the earlier *observed outcome* of a Jetsam termination for this run, but does not establish that the earlier failure mode is permanently fixed.

## Source-level interpretation
`Application/Dopamine/Exploits/terminus/krw/krw_api.m` emits `KRW ready` only after `activatePrimitiveWithError:` succeeds and `gContext.primitiveActive` is set. This is stronger evidence than a version metadata match, but does not independently verify kernel read/write integrity.

## Remaining gates
- [ ] Independent, non-mutating validation of kernel read results.
- [ ] Stability across a controlled series of runs, with resource measurements.
- [ ] M3-compatible PPL/memory-protection bypass independently verified.
- [ ] Dopamine bootstrap, trustcache, Sileo, and ElleKit integration validated.

**Do not enable bootstrap or kernel writes based on this observation alone.** No on-device jailbreak completion is claimed.
