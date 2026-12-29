#!/usr/bin/env python3
"""Static source contract tests. Never calls a kernel primitive."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
API = (ROOT / "Application/Dopamine/Exploits/terminus/krw/krw_api.m").read_text()
WRAPPER = (ROOT / "Application/Dopamine/Exploits/terminus/terminus.m").read_text()

class ReadyContractTests(unittest.TestCase):
    def test_activation_precedes_ready_log(self):
        activation = API.find("activatePrimitiveWithError:")
        ready = API.find('@"KRW ready: slide=')
        self.assertGreaterEqual(activation, 0)
        self.assertGreater(ready, activation)

    def test_readiness_uses_primitive_active(self):
        self.assertIn("return gContext.primitiveActive;", API)

    def test_wrapper_registers_only_after_init_success(self):
        self.assertIn("if (r != 0)", WRAPPER)
        self.assertLess(WRAPPER.index("if (r != 0)"), WRAPPER.index("gPrimitives.kreadbuf = krw_kreadbuf;"))

    def test_cleanup_order_is_documented_in_source(self):
        self.assertLess(API.index("endBulkSessionIfActiveWithError:"),
                        API.index("quiesceTransportWithTimeout:"))
        self.assertLess(API.index("quiesceTransportWithTimeout:"),
                        API.index("teardownWithError:"))

if __name__ == "__main__":
    unittest.main()
