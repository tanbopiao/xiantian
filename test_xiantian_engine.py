#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""xiantian_engine 单元测试（16 测）。"""

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from xiantian_engine import (
    XianTianEngine, XianTianError, WeiError, TamperError,
    trigram_value, hexagram_num, hexagram_rank, deduce,
)


class TestPureDeduce(unittest.TestCase):
    """先天图式与先验推演：纯函数，同入同出。"""

    def test_a01_deduce_length_64(self):
        self.assertEqual(len(deduce()), 64)

    def test_a02_deduce_deterministic(self):
        self.assertEqual(deduce(), deduce())

    def test_a03_first_qianqian_last_kunkun(self):
        order = deduce()
        self.assertEqual(order[0], "乾乾")
        self.assertEqual(order[-1], "坤坤")

    def test_a04_trigram_values_monotonic(self):
        names = ["乾", "兑", "离", "震", "巽", "坎", "艮", "坤"]
        vals = [trigram_value(n) for n in names]
        self.assertEqual(vals, [7, 6, 5, 4, 3, 2, 1, 0])

    def test_a05_rank_extremes(self):
        self.assertEqual(hexagram_rank("乾乾"), 1)
        self.assertEqual(hexagram_rank("坤坤"), 64)

    def test_a06_order_ascending_by_rank(self):
        order = deduce()
        ranks = [hexagram_rank(h) for h in order]
        self.assertEqual(ranks, list(range(1, 65)))

    def test_a07_bad_trigram_rejected(self):
        with self.assertRaises(XianTianError):
            trigram_value("火")

    def test_a08_bad_hexagram_num_rejected(self):
        with self.assertRaises(XianTianError):
            hexagram_num("乾坤离")


class TestObserveAndVerify(unittest.TestCase):
    """后天观测与天弗违验证。"""

    def setUp(self):
        self.xt = XianTianEngine()

    def test_b01_observe_valid_ascending(self):
        digests = self.xt.observe(["乾乾", "兑乾", "离乾"])
        self.assertEqual(len(digests), 3)
        self.assertEqual([o["hid"] for o in self.xt.observed()],
                         ["乾乾", "兑乾", "离乾"])

    def test_b02_observe_out_of_order_wei(self):
        self.xt.observe(["兑乾"])
        with self.assertRaises(WeiError):
            self.xt.observe(["乾乾"])

    def test_b03_observe_same_rank_wei(self):
        self.xt.observe(["乾乾"])
        with self.assertRaises(WeiError):
            self.xt.observe(["乾乾"])

    def test_b04_observe_unknown_id_rejected(self):
        with self.assertRaises(XianTianError):
            self.xt.observe(["火天"])

    def test_b05_verify_against_ok(self):
        self.xt.observe(["乾乾", "兑乾", "离乾"])
        report = self.xt.verify_against()
        self.assertTrue(report["ok"])

    def test_b06_verify_chain_ok(self):
        self.xt.observe(["乾乾", "兑乾"])
        self.assertTrue(self.xt.verify_chain()["ok"])

    def test_b07_empty_verify_ok(self):
        self.assertTrue(self.xt.verify_against()["ok"])
        self.assertTrue(self.xt.verify_chain()["ok"])


class TestTamperSealSafe(unittest.TestCase):
    """链式审计、封印与只读。"""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.path = os.path.join(self.dir, "ledger.json")

    def tearDown(self):
        for name in os.listdir(self.dir):
            os.remove(os.path.join(self.dir, name))
        os.rmdir(self.dir)

    def test_c01_chain_tamper_detected(self):
        xt = XianTianEngine(self.path)
        xt.observe(["乾乾", "兑乾"])
        with open(self.path, "r", encoding="utf-8") as f:
            state = json.load(f)
        state["observed"][0]["hid"] = "坤坤"
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False)
        xt2 = XianTianEngine(self.path)
        self.assertFalse(xt2.verify_chain()["ok"])

    def test_c02_seal_then_observe_tamper_error(self):
        xt = XianTianEngine()
        xt.observe(["乾乾"])
        xt.seal()
        with self.assertRaises(TamperError):
            xt.observe(["兑乾"])

    def test_c03_seal_verify_ok(self):
        xt = XianTianEngine()
        xt.observe(["乾乾", "兑乾"])
        xt.seal()
        self.assertTrue(xt.verify()["ok"])

    def test_c04_seal_tamper_detected(self):
        xt = XianTianEngine(self.path)
        xt.observe(["乾乾"])
        xt.seal()
        with open(self.path, "r", encoding="utf-8") as f:
            state = json.load(f)
        state["observed"].append({"hid": "兑乾", "rank": 2,
                                  "prev": "x", "digest": "y"})
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False)
        xt2 = XianTianEngine(self.path)
        self.assertFalse(xt2.verify()["ok"])

    def test_c05_safe_mode_blocks_observe(self):
        xt = XianTianEngine()
        xt.safe_mode(True)
        with self.assertRaises(XianTianError):
            xt.observe(["乾乾"])
        self.assertTrue(xt.is_safe())

    def test_c06_safe_mode_blocks_seal(self):
        xt = XianTianEngine()
        xt.safe_mode(True)
        with self.assertRaises(XianTianError):
            xt.seal()

    def test_c07_ledger_roundtrip_constraint_holds(self):
        xt = XianTianEngine(self.path)
        xt.observe(["乾乾", "兑乾"])
        xt2 = XianTianEngine(self.path)
        self.assertEqual([o["hid"] for o in xt2.observed()],
                         ["乾乾", "兑乾"])
        with self.assertRaises(WeiError):
            xt2.observe(["乾乾"])

    def test_c08_verify_before_seal_reports_unsealed(self):
        xt = XianTianEngine()
        report = xt.verify()
        self.assertFalse(report["ok"])
        self.assertEqual(report["reason"], "未封印")


if __name__ == "__main__":
    unittest.main()
