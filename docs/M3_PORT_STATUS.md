# iPad Air M3 / iPadOS 27.0.1 research baseline

Status: **unsupported / unverified**. This branch is for compatibility research, not a working jailbreak.

## Confirmed from upstream README

- Terminus is registered as a kernel exploit for iOS 27.0–27.2.1, but the stated tested/targeted hardware is A12/A13.
- `momentarius` is identified as the A12/A13 PPL bypass; extending its version range does **not** establish M3 compatibility.
- The Dopamine rootless bootstrap and tweak infrastructure depend on working kernel primitives and platform-specific validation.
- The existing GitHub Actions workflow builds an IPA; build success is not proof of on-device exploit success.

## Port gates (not yet passed)

- [ ] Verify M3 ANE firmware and Terminus template compatibility without invoking exploit payloads.
- [ ] Confirm iPadOS 27.0.1 kernel build and device identifier from diagnostic logs.
- [ ] Establish safe, bounded diagnostic behavior and crash/termination logging.
- [ ] Validate an M3-compatible kernel access chain (currently unknown).
- [ ] Validate required memory protection / PPL bypass separately (currently unknown).
- [ ] Only after prerequisites, test Dopamine bootstrap, trust caches, launch hooks, Sileo, and ElleKit.

## Safety / interpretation

Do not treat matching iPadOS version numbers, an IPA build, or successful sideloading as jailbreak support. Avoid running unsupported kernel writes or bootstrap installation on a primary device. Preserve the `main` branch as an upstream baseline.

## Existing related project

[Terminus-M3-Probe](https://github.com/EmilyUwU666/Terminus-M3-Probe) can provide diagnostic observations, but its results must be validated independently before integration.
