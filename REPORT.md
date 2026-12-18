# P6 · Reference report / 参考报告

[Brief · 任务](README.md) · [Saved measurements · 逐项结果](reference.json) · [Code · 代码](solution.py)

## One observation, two explanations

**In the additive model, six of eight conditions gave a probability ratio above one. Every logit-gap interaction was zero to numerical precision.**

| Model | Probability ratios above 1 | Nonzero gap interactions |
|---|---:|---:|
| 0 · additive | 6/8 | 0/8 |
| 1 · planted pair | 7/8 | 8/8 |

At odds 1 to 7 the summed single gains are 3(2/9 − 1/8) = 7/24. Joint gain is 8/15 − 1/8 = 49/120. The ratio is 1.4. For general n the formula is 7(n+2)/(3(n+8)), exceeding one for n above 2.5. The positive control recovers the planted pair contrast log(1.5) ≈ 0.4055.


### What could invalidate the interpretation?

A probability gain ratio above one cannot by itself establish internal interaction. Opposing pair terms can also cancel in the joint-minus-singles statistic. A measured interaction on the logit scale still leaves the circuit location unresolved.


### Transfer study

Freeze a target token, a competitor, three sites and a corruption before testing a trained decoder. Collect all eight masks on every prompt. Use matched prompt-level contrasts and resample entire prompt groups. Distinguish the probability normalized over these two tokens from the full vocabulary probability.


## 同一现象，两种解释

**在严格可加的构造模型中，8 个条件有 6 个出现概率增益比大于 1。换成 logit 差后，8 个条件的交互项都为零。**

可加模型在八组中有六组概率增益比超过一，分差交互全部在数值容差内为零。植入交互后，两项分别为七组和八组。胜算一比七时，三项增益和为 7/24，联合增益为 49/120，相除为 1.4。一般式是 7(n+2)/(3(n+8))，n 大于 2.5 就超过一。阳性对照恢复了约 0.4055 的植入两两交互。

### 什么会推翻解释？

仅凭概率增益比大于一不能断定存在内部交互。异号的两两项也能在总超额量中抵消。即便找到分差尺度的交互，仍需定位它出现在哪条回路。

### 迁移研究设计

在训练过的解码器上预先固定目标词、竞争词、三个位置和破坏方式。每条提示都采集八个掩码，配对计算后按提示组整体重抽。明确区分两个词间归一化概率和全词表概率。

The measurements above come from the packaged calculation. The transfer study is a proposed experiment. 上述测量取自本目录的实际计算。迁移研究为待执行的实验设计。
