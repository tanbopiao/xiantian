#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
先天 · XianTian Engine V1.0
「先天而天弗违」的可执行化：先天图式先验推演内核。

定位（诚实声明，不装）：
  - 本模块把"先天·先天而天弗违"落为先验推演结构：
    先天图式：八卦先天数（乾七兑六离五震四巽三坎二艮一坤零，自下而上定位），
    六十四卦由下卦×上卦合成卦值，序位由卦值唯一确定——凡后天未动，序先可推；
    先验推演：deduce() 纯函数生成先天六十四卦全序，同入同出，可复算；
    天弗违：后天观测序列逐位与先天推演比对，逆序即"违"现形（WeiError）；
    每条观测留痕且链式哈希，私改任一条即断链现形；全史 sha256 封印；safe_mode 只读。
  - 先天学的神话叙事是文化表达；本模块实现的是确定性序结构与链式审计，
    不声称先天图式可预知现实。守理不执象，明道以化形。

依赖：Python >= 3.7 标准库，零第三方依赖
运行： python3 xiantian_engine.py
"""

import hashlib
import json
import os

__version__ = "1.0"


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False)


class XianTianError(Exception):
    """先天推演违规基类。"""


class WeiError(XianTianError):
    """违：后天序列与先天推演相逆（天弗违被破坏）。"""


class TamperError(XianTianError):
    """篡改现形：封印后观测史被私改，或封印后仍求观测。"""


# 先天八卦：名 -> 先天数（自下而上定位：初爻 4、二爻 2、三爻 1，阳爻计分）
TRIGRAMS = {
    "乾": 7, "兑": 6, "离": 5, "震": 4,
    "巽": 3, "坎": 2, "艮": 1, "坤": 0,
}
TRIGRAM_BY_NUM = {v: k for k, v in TRIGRAMS.items()}


def trigram_value(name: str) -> int:
    """八卦先天定数：纯函数，同入同出。"""
    if name not in TRIGRAMS:
        raise XianTianError("非八卦之名：%s" % name)
    return TRIGRAMS[name]


def hexagram_id(inner: str, outer: str) -> str:
    """六十四卦标识：下卦(inner)×上卦(outer)，记作「下上」连写。"""
    for t in (inner, outer):
        if t not in TRIGRAMS:
            raise XianTianError("非八卦之名：%s" % t)
    return "%s%s" % (inner, outer)


def hexagram_num(hid: str) -> int:
    """卦值 = 下卦数×8 + 上卦数，域 0..63，唯一确定。"""
    if len(hid) != 2:
        raise XianTianError("卦标识须为「下上」两卦连写：%s" % hid)
    inner, outer = hid[0], hid[1]
    if inner not in TRIGRAMS or outer not in TRIGRAMS:
        raise XianTianError("非八卦之名：%s" % hid)
    return TRIGRAMS[inner] * 8 + TRIGRAMS[outer]


def hexagram_rank(hid: str) -> int:
    """先天序位 = 64 - 卦值：乾乾序一，坤坤序六十四。"""
    return 64 - hexagram_num(hid)


def deduce() -> list:
    """先天六十四卦全序：纯函数先验推演，同入同出，凡后天未动序先可推。"""
    all_ids = ["%s%s" % (TRIGRAM_BY_NUM[i], TRIGRAM_BY_NUM[j])
               for i in range(8) for j in range(8)]
    return sorted(all_ids, key=hexagram_num, reverse=True)


class XianTianEngine:
    """先天先验推演引擎：先天图式 → 先验推演 → 后天观测 → 天弗违验证。"""

    def __init__(self, ledger_path: str = None):
        self._order = deduce()      # 先天全序（推演缓存，纯函数可复算）
        self._observed = []         # 后天观测史 append-only，链式哈希
        self._seal = None
        self._safe = False
        self._ledger_path = ledger_path
        if ledger_path and os.path.exists(ledger_path):
            with open(ledger_path, "r", encoding="utf-8") as f:
                state = json.load(f)
            self._observed = state.get("observed", [])
            self._seal = state.get("seal")
            self._safe = state.get("safe", False)

    def _flush(self):
        if not self._ledger_path:
            return
        state = {"observed": self._observed, "seal": self._seal,
                 "safe": self._safe}
        with open(self._ledger_path, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=1)

    def _check_mutable(self):
        if self._seal is not None:
            raise TamperError("封印之后不得再观测（先天已定，弗违乃验）")
        if self._safe:
            raise XianTianError("safe_mode 只读，禁止变更")

    # ---------- 先验推演（只读，纯函数） ----------
    def order(self) -> list:
        """先天六十四卦全序。"""
        return list(self._order)

    def rank(self, hid: str) -> int:
        """推演某卦先天序位。"""
        return hexagram_rank(hid)

    # ---------- 后天观测 ----------
    def observe(self, seq) -> list:
        """登记后天观测序列：逐条链式留痕，逆先天序即「违」驳回。"""
        self._check_mutable()
        digests = []
        for hid in seq:
            if hid not in self._order:
                raise XianTianError("非六十四卦之识：%s" % hid)
            if self._observed and hexagram_rank(hid) <= self._observed[-1]["rank"]:
                raise WeiError("违：后天 %s 序位不先于前观测，先天而天弗违被逆" % hid)
            prev = self._observed[-1]["digest"] if self._observed else "Ω₀"
            digest = _sha(_canon({"prev": prev, "hid": hid,
                                  "rank": hexagram_rank(hid)}))
            self._observed.append({"hid": hid, "rank": hexagram_rank(hid),
                                   "prev": prev, "digest": digest})
            digests.append(digest)
        self._flush()
        return digests

    # ---------- 天弗违验证 ----------
    def verify_against(self) -> dict:
        """天弗违：逐条重算先天序位与链式指纹，逆序或断链即现形。"""
        prev = "Ω₀"
        for i, o in enumerate(self._observed):
            if o["hid"] not in self._order:
                return {"ok": False, "reason": "第 %d 观测非六十四卦之识" % (i + 1)}
            expect = _sha(_canon({"prev": prev, "hid": o["hid"],
                                  "rank": o["rank"]}))
            if o["prev"] != prev or o["digest"] != expect:
                return {"ok": False, "reason": "第 %d 观测断链" % (i + 1)}
            if o["rank"] != hexagram_rank(o["hid"]):
                return {"ok": False, "reason": "第 %d 观测序位与先天推演不符" % (i + 1)}
            prev = o["digest"]
        return {"ok": True, "reason": None}

    # ---------- 只读视图 ----------
    def observed(self) -> list:
        return list(self._observed)

    def verify_chain(self) -> dict:
        """链式自检：逐条重算指纹，断链即现形。"""
        prev = "Ω₀"
        for i, o in enumerate(self._observed):
            expect = _sha(_canon({"prev": prev, "hid": o["hid"],
                                  "rank": o["rank"]}))
            if o["prev"] != prev or o["digest"] != expect:
                return {"ok": False, "reason": "第 %d 观测断链" % (i + 1)}
            prev = o["digest"]
        return {"ok": True, "reason": None}

    # ---------- 封印验签 ----------
    def _fingerprint(self) -> str:
        return _sha(_canon({"observed": self._observed}))

    def seal(self) -> str:
        if self._safe:
            raise XianTianError("safe_mode 只读，禁止封印")
        self._seal = self._fingerprint()
        self._flush()
        return self._seal

    def verify(self) -> dict:
        if self._seal is None:
            return {"ok": False, "reason": "未封印"}
        ok = self._fingerprint() == self._seal
        return {"ok": ok, "reason": None if ok else "观测史已破，篡改现形"}

    def safe_mode(self, on: bool) -> bool:
        self._safe = bool(on)
        self._flush()
        return self._safe

    def is_safe(self) -> bool:
        return self._safe


if __name__ == "__main__":
    xt = XianTianEngine()
    order = xt.order()
    print("先天全序长度：", len(order))
    print("序一：", order[0], "｜序六十四：", order[-1])
    xt.observe(["乾乾", "兑乾", "离乾"])
    print("后天观测：", [o["hid"] for o in xt.observed()])
    print("弗违验证：", xt.verify_against())
    print("链检：", xt.verify_chain())
    print("封印：", xt.seal()[:16], "…")
    print("验签：", xt.verify())
