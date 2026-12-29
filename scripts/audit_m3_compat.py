#!/usr/bin/env python3
"""Read-only static compatibility audit; does not execute jailbreak code."""
import pathlib
import plistlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXPLOITS = ROOT / "Application/Dopamine/Exploits"

def load(name):
    with (EXPLOITS / name / "Info.plist").open("rb") as f:
        return plistlib.load(f)

def flavors(plist):
    return list(plist.get("DPExploitFlavors", {}).values())

def main():
    terminus = load("terminus")
    momentarius = load("momentarius")
    assert terminus["DPExploitType"] == "Kernel"
    assert momentarius["DPExploitType"] == "PPL"
    print("M3 / iPadOS 27.0.1 static audit (no device operations)")
    for name, info in (("terminus", terminus), ("momentarius", momentarius)):
        for flavor in flavors(info):
            print(f"{name}: supported ranges={flavor.get('DPSupportedRanges', [])}; "
                  f"device allowlist={flavor.get('DPSupportedDevices', 'not specified')}; "
                  f"build restrictions={flavor.get('DPSupportInclude', [])}")
    ppl_devices = [d for f in flavors(momentarius) for d in f.get("DPSupportedDevices", [])]
    if "M3" not in ppl_devices:
        print("BLOCKED: momentarius does not declare M3 support.")
    wrapper = (EXPLOITS / "terminus" / "terminus.m").read_text()
    if "gPrimitives.kwritebuf = krw_kwritebuf" in wrapper:
        print("REVIEW: Terminus wrapper installs kernel-write primitive after krw_init.")
    print("RESULT: M3 jailbreak support is NOT established. No exploit executed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
