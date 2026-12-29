#!/usr/bin/env python3
"""Unit tests for static M3 compatibility claims. No device or exploit calls."""
import pathlib
import plistlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXPLOITS = ROOT / "Application" / "Dopamine" / "Exploits"

def read(name):
    with (EXPLOITS / name / "Info.plist").open("rb") as file:
        return plistlib.load(file)

class CompatibilityMetadataTests(unittest.TestCase):
    def test_exploit_types(self):
        self.assertEqual(read("terminus")["DPExploitType"], "Kernel")
        self.assertEqual(read("momentarius")["DPExploitType"], "PPL")

    def test_momentarius_not_m3(self):
        flavors = read("momentarius")["DPExploitFlavors"].values()
        allowlisted = [device for flavor in flavors for device in flavor.get("DPSupportedDevices", [])]
        self.assertNotIn("M3", allowlisted, "M3 support requires independent validation, not just a plist edit")

    def test_terminus_version_is_not_hardware_proof(self):
        flavors = read("terminus")["DPExploitFlavors"].values()
        self.assertTrue(any(flavor.get("DPSupportedRanges") for flavor in flavors))
        # A version-range entry is not evidence of working M3 kernel primitives.

if __name__ == "__main__":
    unittest.main()
