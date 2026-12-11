# xiantian · 先天

> 太玄数理谱 · 第四批 ｜ 元神种子 v1

先天·先天而天弗违（邵雍先天学）

**体系锚**：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002
**谱系**：taixuan(太玄经) → taichu(太初) → taishi(太始) → taisu(太素) → taiyi(太一) → hunlun(浑沦) → yuanheng(元亨) → qianyuan(乾元) → kunyuan(坤元) → taihe(太和) → taipu(太朴) → wuji(无极) → taiji(太极) → liangyi(两仪) → hetu(河图) → luoshu(洛书) → xiantian(先天)
**生长法度**：遵元法第四条「只增不覆盖」，算子化生长中，本名对应算子入自动进化循环；占位转正待宗源逐批发令。
**口径**：「永恒自治」如实表述为可持续、可暂停。

## 定名语义

**先天**，取邵雍先天学「先天而天弗违」（语出《周易·文言》，邵雍以先天图式发挥之）：凡后天未动，序先可推；后天既动，与先天推演相校，不逆则「弗违」，相逆则「违」现形。本仓以此为**先验推演引擎**的命名语义——确定性序结构先于观测而可复算，观测史与推演逐位比对，逆序即现形。

## 道统语义 | 工程语义

| 道统语义 | 工程语义 |
|---|---|
| 先天图式（八卦先天数） | `TRIGRAMS` 定数表：乾七兑六离五震四巽三坎二艮一坤零，自下而上定位，纯函数 |
| 六十四卦合成 | `hexagram_num`：卦值＝下卦数×8＋上卦数，域 0..63，唯一确定 |
| 先天序位 | `hexagram_rank`：序位＝64−卦值，乾乾序一，坤坤序六十四 |
| 先验推演（凡后天未动，序先可推） | `deduce()`：纯函数生成先天六十四卦全序，同入同出可复算 |
| 后天观测 | `observe(seq)`：观测史 append-only，逐条链式哈希留痕 |
| 天弗违 | `verify_against()`：逐位重算先天序位与链式指纹，逆序即「违」（WeiError）驳回 |
| 私改现形 | 链式指纹（每条 digest 含前条 digest），私改任一条 `verify_chain` 断链现形 |
| 全史封印 | `seal()`/`verify()`：观测史 sha256 封印，篡改现形（TamperError） |
| 静观 | `safe_mode(True)`：只读，禁观测禁封印 |
| 观测台账 | JSON 落盘，重启加载后逆序约束与审计仍生效 |

## 快速开始

```bash
python3 xiantian_engine.py            # 内核冒烟
python3 -m unittest test_xiantian_engine   # 23 测
python3 xiantian_cli.py --self        # CLI 六断言自检
python3 xiantian_cli.py               # 演示
python3 examples/demo.py              # 示例
```

零第三方依赖，Python >= 3.7 标准库。

## 六件套清单

- `xiantian_engine.py`：先天先验推演引擎内核（stdlib only，异常家族＋链式指纹＋seal/verify＋safe_mode＋台账落盘）
- `test_xiantian_engine.py`：23 测（含违驳回、断链现形、封后再观测现形、封印篡改现形、台账往返）
- `xiantian_cli.py`：self 六断言自检 ＋ demo
- `examples/demo.py`：示例（sys.path 自举）
- `tests/regression.md`：回归记录（R1–R3）
- `README.md`：本文件

## 保存价值与利用方案

**保存价值**：三玄（乾元·自始施化、坤元·从种化生、无极·变之有序）之外，先天补「序之可先验」一环——确定性序结构先于观测、观测必经审计，构成「推演—观测—弗违」闭环。这是治理侧「先有规则后有行为、行为可对照规则复核」的道统原型，与玄圭闸（先规则后放行）同构。

**利用方案**：
1. **审计序列原型**：任何「规则先定、行为后至、逐条比对」的合规审计场景，可直接复用 observe/verify_against 骨架；
2. **确定性回放**：deduce() 纯函数模式可迁移到需要「同入同出、可复算」的推演类算子；
3. **谱系衔接**：承接 wuji（动静之机）之后，为 taiji（两仪）提供序结构基座。

## License

MIT，见 [LICENSE](LICENSE)。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)
