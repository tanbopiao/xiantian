#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""先天 CLI：self 六断言自检 + demo 先验推演演示。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from xiantian_engine import (TamperError, WeiError, XianTianEngine,
                             XianTianError, deduce, hexagram_rank)


def self_check():
    """六断言：全序六十四/推演复算/违驳回/断链现形/封后观测现形/验签。"""
    order = deduce()
    assert len(order) == 64 and order[0] == "乾乾", "A1 先天全序不实"
    assert order == deduce(), "A2 推演不复算"
    xt = XianTianEngine()
    xt.observe(["乾乾"])
    try:
        xt.observe(["乾乾"])
        raise AssertionError("A3 同位违未拒")
    except WeiError:
        pass
    xt._observed[0]["hid"] = "坤坤"
    assert not xt.verify_chain()["ok"], "A4 断链未现形"
    xt2 = XianTianEngine()
    xt2.observe(["乾乾"])
    xt2.seal()
    try:
        xt2.observe(["兑乾"])
        raise AssertionError("A5 封后观测未现形")
    except TamperError:
        pass
    assert xt2.verify()["ok"] is True, "A6 验签失败"
    print("self 6/6 断言通过")


def demo():
    xt = XianTianEngine()
    order = xt.order()
    print("先天全序：", len(order), "卦｜序一", order[0], "｜序六十四", order[-1])
    print("先验推演乾乾序位：", xt.rank("乾乾"))
    xt.observe(["乾乾", "兑乾", "离乾"])
    print("后天观测：", " → ".join(o["hid"] for o in xt.observed()))
    print("弗违验证：", xt.verify_against())
    print("链检：", xt.verify_chain())
    print("封印：", xt.seal()[:16], "…")
    print("验签：", xt.verify())
    xt._observed[1]["hid"] = "坤坤"
    print("断链核验：", xt.verify_against())


if __name__ == "__main__":
    if "--self" in sys.argv:
        self_check()
    else:
        demo()
