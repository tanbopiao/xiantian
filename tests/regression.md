# 回归测试记录（xiantian）

## R1（2026-12-01，V1.0 首次回归）
- 范围：`python3 -m unittest test_xiantian_engine`（23 测）。
- 结果：全绿。覆盖先天图式定数、先验推演复算、后天观测链式留痕、
  逆序「违」驳回（WeiError）、断链现形、封后观测现形（TamperError）、
  封印验签篡改现形、safe_mode 只读、台账往返后交替约束仍生效。
- 回归结论：本轮改动后重跑 unittest discover，全部通过，无回归。

## R2（2026-12-01，CLI 自检回归）
- 范围：`python3 xiantian_cli.py --self`（6 断言）。
- 结果：6/6 通过。覆盖全序六十四、推演复算、违驳回、断链现形、
  封后观测现形、验签。
- 回归结论：通过，无回归。

## R3（2026-12-01，示例与内核冒烟回归）
- 范围：`python3 xiantian_engine.py`、`python3 xiantian_cli.py`、
  `python3 examples/demo.py`。
- 结果：三者均正常输出，弗违验证 ok、断链核验现形「第 2 观测断链」。
- 回归结论：通过，无回归。
