#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""先天引擎示例：先验推演 + 后天观测 + 天弗违验证 + 封印验签。"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from xiantian_engine import XianTianEngine, WeiError


def main():
    xt = XianTianEngine()
    order = xt.order()
    print("先天六十四卦全序推演：", len(order), "卦（纯函数，同入同出）")
    print("序一：", order[0], "序二：", order[1], "…… 序六十四：", order[-1])

    xt.observe(["乾乾", "兑乾", "离乾"])
    print("\n后天观测（递先天序）：", " → ".join(o["hid"] for o in xt.observed()))
    print("天弗违验证：", xt.verify_against())

    try:
        xt.observe(["乾乾"])
    except WeiError as e:
        print("\n逆序观测驳回：", e)

    print("链检：", xt.verify_chain())
    print("封印：", xt.seal()[:16], "…")
    print("验签：", xt.verify())


if __name__ == "__main__":
    main()
