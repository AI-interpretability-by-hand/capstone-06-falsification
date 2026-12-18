# P6 · One observation, two explanations

**Does a joint probability gain larger than the sum of three separate gains prove that the paths interact?**

[中文任务](#zh) · [Worked tutorial](WALKTHROUGH.md) · [Reference report](REPORT.md)

## Set up

Use Python 3.10–3.13 with NumPy. The included files run on a CPU, without API keys, model downloads or external data. Run commands in this folder. On Windows, use `py` in place of `python` if needed.

```sh
python -m pip install -r requirements.txt
python test_student.py
```

The first run should fail at each unfinished task. Edit the three marked blocks in [starter.py](starter.py). Preserve the function signatures. Rerun the tests after each block. Record your prediction before looking at [solution.py](solution.py).

### Optional PyTorch run

With a matching [PyTorch installation](https://pytorch.org/get-started/locally/), run `python gpu.py --device auto --check` for the companion implementation and the NumPy comparison. Use `--device cuda` to require CUDA, or `--device cpu` to run PyTorch on the CPU. Record the actual device when reporting timings. The core starter and tests need only NumPy.

## Data and measurement

The CSV holds 128 rows. Eight initial odds, two models and eight three-bit masks form a complete factorial design. For odds 1 to n the initial logit gap is −log(n). Each active bit adds log(2). Model 1 additionally contributes log(1.5) when bits 0 and 1 both fire. Both scores include a common offset. This project challenges a logical inference from a measurement, independent of the background paper’s empirical findings.


Write f(m) for the score at mask m. The first pair effect is f(3) − f(1) − f(2) + f(0). Subtract the three pair terms and three single gains from f(7) − f(0) to get the remaining three-way interaction. Repeat on the logit gap and the logistic transform of that gap.


## Assignment

1. Return single and joint gains, excess, interaction terms and a ratio. Mark ratios missing when the denominator magnitude is below 10⁻¹⁰.
2. Verify context and model IDs, reject missing or duplicated masks, and test invariance to score offsets.
3. Compare a probability ratio above one with any absolute logit interaction above zero. Give each decision a tolerance of 10⁻⁹ for rounding. State the logical counterexample without generalizing its frequency.


**Independent study.** Add +0.4 to the first pair interaction and −0.4 to the second. Apply both effects at mask seven. Show whether joint excess can hide interactions. Derive the starting odds at which the purely additive model’s probability gain ratio equals one.


Submit all eight conditions for both models, one counterexample and a falsifiable replacement claim. Include your completed code, hypotheses, row counts, a labeled figure, and a one-page report. Explain one result that would make you revise your interpretation.

## Check your work

```sh
python test_student.py
python starter.py
python -m unittest -v
python solution.py
```

The first two commands run your code. The last two run the reference tests and solution. The [saved run](reference.json) is an audit trail. Compare the scientific quantities with tolerances. Minor numerical differences are possible across platforms. The checks include independent inputs and invariants. Passing them covers implementation only.

## Rubric · 100 points

| Points | Evidence |
|---:|---|
| 10 | A prediction with the expected sign or failure case, recorded before the run |
| 30 | Ten points per tested function, `metrics`, `analyze`, `summarize` |
| 15 | Exact data split or pairing, input provenance, recorded environment and repeatable command |
| 15 | Complete result table, annotated visual and a calculation checked by hand |
| 20 | Independent study with a controlled change, predicted outcome and executed check |
| 10 | A defensible limit on the claim and a concrete disconfirming observation |

<a id="zh"></a>

## 同一现象，两种解释

**三处同时修复的概率增益超过三次单独增益之和，能证明内部路径有交互吗？**

在本目录运行页首命令。使用 Python 3.10 至 3.13 和 NumPy，普通 CPU 即可，无需额外权重和数据。Windows 如需使用 Python 启动器，可将命令里的 `python` 换成 `py`。第一次运行 `python test_student.py`，未完成的任务会报错。在 [starter.py](starter.py) 中按标记完成三处函数，保留函数签名。先写下预测，逐步运行测试，最后再对照参考实现。

### 可选的 PyTorch 对照

安装与平台匹配的 [PyTorch](https://pytorch.org/get-started/locally/) 后，运行 `python gpu.py --device auto --check`，并对照 NumPy 结果。指定 `--device cuda` 强制使用 CUDA，或 `--device cpu` 在 CPU 上运行。记录耗时时注明实际设备。核心练习和测试只需要 NumPy。

### 数据与测量

表中有 128 行。八种初始胜算、两个模型、八种三位掩码构成全因子设计。初始胜算一比 n 时，分差为 −log(n)。每位激活加 log(2)。模型 1 在第零和第一位同时开启时另加 log(1.5)。两项分数包含共同偏移。本项目质疑从测量到解释的逻辑推断，不涉及推翻背景论文的实测结果。

以 f(m) 表示掩码 m 的读数。第一对效应为 f(3) − f(1) − f(2) + f(0)。从 f(7) − f(0) 减去三项单次增益与三项两两交互，得到剩余三阶交互。对 logit 差和逻辑变换后的概率分别计算。

### 实验任务

1. 返回单项增益和、联合增益、超额量、交互和比例。分母绝对值低于 10⁻¹⁰ 时将比例标为缺失。
2. 检查上下文和模型编号，拒绝重复或缺失掩码，检验共同分数偏移不变性。
3. 比较概率比例大于一和任一分差交互绝对值大于零。两种判据均设 10⁻⁹ 的舍入容差。给出逻辑反例，避免把频率推广到其他分布。

**独立研究。** 给第一对交互加 0.4，第二对减 0.4，七号掩码同时计入两项。检验总超额量能否掩盖交互。推导纯可加模型的概率增益比等于一时的初始胜算。

提交两套模型的完整八格对照、一个反例和可被反驳的修订命题。附上完整代码、预先写下的假说、数据行数、带标注的图和一页报告。说明什么结果会让你改变解释。

运行上方核对区的四条命令。前两条检查并运行你的代码，后两条检查并运行参考实现。与 [参考输出](reference.json) 比较时允许浮点误差。测试通过只占实现部分的分数。[逐步讲解](WALKTHROUGH.md) 按视频顺序定位到文件与代码行。[参考报告](REPORT.md) 给出基线结果和进一步检验。

### 评分标准 · 100 分

| 分数 | 依据 |
|---:|---|
| 10 | 运行前写明预期方向或失败情形 |
| 30 | 三个函数各 10 分，要求实现正确并通过测试 |
| 15 | 划分或配对正确，注明数据来源、运行环境和复现命令 |
| 15 | 完整表格、有标注的图、至少一项手算核对 |
| 20 | 独立研究包含受控改变、可检验预测和实测结果 |
| 10 | 说明结论适用范围，并给出具体的反驳条件 |

## Reproduction record · 复现记录

[Background paper · 对读文献](https://arxiv.org/abs/2309.16042) · Zhang and Nanda · Towards Best Practices of Activation Patching in Language Models

[Related chapters · 对读章节](https://ai-interpretability-by-hand.chris02.chatgpt.site/#17) · 17 · 19 · 22 · A4

The original teaching dataset in [data.csv](data.csv) comes from `generate()` in this folder. The first test regenerates it in memory and compares every row. Run used Python 3.12 and NumPy 2.3.5. 教学数据由本目录的 `generate()` 产生。第一项测试会在内存中重新生成并逐行核对。参考运行使用 Python 3.12 和 NumPy 2.3.5。

SHA-256 · `8884eb085d436624066ec90722468b6e181ede016ac2af05aa5cc4132c961f97`
