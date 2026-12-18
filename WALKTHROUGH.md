# P6 · One observation, two explanations / 同一现象，两种解释

[Project brief · 项目说明](README.md)

## 1. Write a claim you can refute · 写下待反驳的命题

[starter.py · 28](starter.py#L28)

Consider the following claim. If three simultaneous patches raise a correct answer's probability by more than the sum of three separate gains, the patched paths must interact internally. Our job is to find one model that satisfies the observation while violating the conclusion. Write down the observation and the conclusion on separate lines before running anything.

考虑这个命题。若三处联合修复使正确答案概率增加的幅度大于三次单独增量之和，内部路径就一定有交互。任务是找到满足观察却违反结论的模型。运行前分两行写观察和结论。

## 2. Vary the starting odds · 只改变初始胜算

[solution.py · 11](solution.py#L11)

The generator creates eight contexts. In each, the starting odds of the correct answer against its competitor are one to a positive number. Take the context with odds one to seven. The corresponding probability is one eighth. The initial gap between the correct and incorrect logits equals the negative natural logarithm of seven. Keep both representations on your page.

生成器有八种上下文，正确答案相对竞争者的初始胜算为一比某正数。取一比七时，概率是八分之一，两个 logit 的初始差是七的自然对数取负。把两种表示都写下。

## 3. Encode three switches · 用三位表示干预

[solution.py · 15](solution.py#L15)

Number the patches zero, one and two. Use the three bits of an integer to indicate which patches are active. Mask zero leaves everything unchanged. Mask five switches on the first and third patches because five is one plus four. Draw all eight masks in order. We will need every paired condition to identify the separate interaction terms.

三个修复编号零、一、二，用整数的三个二进制位表示。掩码零全部关闭，五等于一加四，开启第一和第三个。按序列出八种掩码。识别各交互项需要全部配对条件。

## 4. Build the additive model · 建立可加模型

[solution.py · 17](solution.py#L17)

In the first model, each active bit adds the natural logarithm of two to the score gap. A single patch therefore doubles the odds irrespective of the other patches. Switching all three bits adds three times the same constant. There is no product between different bits anywhere in this gap calculation. That is our known negative control.

第一个模型中，每个开启位给分差加二的自然对数。任一修复都使胜算翻倍，与其他位无关。三处一起加三倍同一常数。计算分差时没有位之间的乘积，这是已知阴性对照。

## 5. Plant a known interaction · 植入已知交互

[solution.py · 18](solution.py#L18)

Build a second model by adding one term that depends on the product of the first two bits. Its size is the logarithm of one point five. This term vanishes when either bit is off. The single patch effects are identical in both models. A successful diagnostic should localize the additional effect specifically to that pair.

第二个模型增加前两位乘积乘一点五的自然对数。任一位关闭，该项消失。两个模型单独修复的效应完全相同。合格的诊断应把新增效应精确定位到这对位置。

## 6. Remove the common offset · 减去共同偏移

[solution.py · 20](solution.py#L20)

The two saved scores include a shared offset that changes with the mask. Subtract the competitor score from the correct score on every row. This removes the offset before any contrasts are formed. If you analyze only the first score, you will pick up changes that have no effect on the model's preference between these two answers.

每行两个分数共享随掩码变化的偏移。先用正确分数减竞争分数，再构造对照。若只看第一个分数，会混入对两答案相对偏好没有影响的变化。

## 7. Audit the eight rows · 先审计八行

[starter.py · 34](starter.py#L34)

Go to the analysis function before implementing the contrasts. Sort by the mask column. Require the sorted column to equal the integers zero through seven exactly. Then verify that every row shares a model and context identifier. Eight rows can still contain a duplicate, a missing condition or a measurement borrowed from another experiment.

先看分析函数。按掩码排序，要求排序结果恰好为零到七，再确认模型和上下文编号一致。即使有八行，也可能存在重复、缺失，或混入其他试验的记录。

## 8. Corrupt the input deliberately · 故意破坏输入

[test_project.py · 37](test_project.py#L37)

Delete the final row and run the missing condition test. Restore it, then change the model identifier of the first row. Both cases must fail before any effect is reported. Add a third test of your own by duplicating mask six in place of mask seven. That error preserves the total row count while removing the joint intervention.

删去末行测试缺失，再恢复并改首行的模型编号。两种情况都应在报告结果前报错。再自己加一项，把七号掩码改成重复的六号，行数不变却丢失了联合干预。

## 9. Compute three single gains · 计算三个单项

[starter.py · 28](starter.py#L28)

Return to task one. Assign the score of mask zero to the baseline. For each of masks one, two and four subtract that baseline exactly once. Sum those three differences. A frequent arithmetic error is to subtract the baseline once from the sum of the three raw values. Expanding the parentheses reveals two extra copies of the baseline.

回到第一题，掩码零作基线。一、二、四号掩码各减一次基线，再把三个差求和。常见错误是三个原值相加后只减一次基线。展开括号会发现多留下了两份基线。

## 10. Keep the excess and the ratio · 保留差与比

[solution.py · 31](solution.py#L31)

Subtract the same baseline from mask seven to get the joint gain. The excess is that joint gain minus the sum of the single gains. Also compute their ratio when the denominator is safely away from zero. A zero or nearly zero denominator leaves the excess interpretable while the ratio can be undefined or numerically unstable.

七号掩码减同一基线得到联合增益。联合增益减三次单项增益之和得到超额量。分母远离零时再算比例。分母接近零时差仍可解释，比例却可能无定义或数值不稳。

## 11. Recover pairwise terms · 还原二阶项

[solution.py · 32](solution.py#L32)

To isolate the first pair, take the score at mask three. Subtract mask one and mask two, then add the baseline back. Say the four signs aloud as you write them. Repeat the same pattern at masks five and six for the other two pairs. The third patch stays off when you calculate each pair involving only the other two.

第一对取三号掩码，减去一号和二号，再加回基线。写时读出四个符号。另两对在五号和六号重复同样的模式。每次计算一对时，剩下的那个修复保持关闭。

## 12. Isolate the three-way term · 从总量取出三阶项

[solution.py · 33](solution.py#L33)

The joint excess contains three pair contributions and one remaining three way contribution. Subtract all three pair contrasts from that excess. You have just performed a finite inclusion and exclusion calculation on a cube. Check the result on a table where every entry is zero except the last one. Only the three way contribution should survive.

联合超额量包含三项两两交互和一项三阶交互。减掉三项两两对照，就完成了立方体上的容斥。用只有末项非零的表核对，应该只留下三阶贡献。

## 13. Test a zero denominator · 测试零分母

[test_project.py · 19](test_project.py#L19)

The denominator test begins with eight zeros and then changes the joint score alone to zero point seven. The sum of single gains remains zero. Your result should mark the ratio as missing and retain a three way effect of zero point seven. Replacing the missing ratio with one would suggest additivity precisely where the strongest discrepancy occurs.

分母测试从八个零开始，只把联合分数改成零点七。单项和仍为零。比例应标缺失，三阶效应保留零点七。若把缺失比例填成一，反而会在差异最强处暗示可加。

## 14. Convert to probability safely · 稳定地转成概率

[solution.py · 48](solution.py#L48)

The gap becomes a probability through the logistic function. Evaluate it using a stable logarithmic sum of exponentials before exponentiating back. Test two large gaps of opposite signs. The probabilities should approach one and zero without overflow. Apply the exact same contrast function to the probabilities and the gaps. Only the measurement scale should change.

分差通过逻辑函数变成概率，使用稳定的对数指数求和再取指数。试一正一负两个大分差，概率应趋近一和零且不溢出。对概率和分差使用完全相同的对照函数，只改变测量尺度。

## 15. Compute one gain by hand · 手算单次增益

[reference.json · 18](reference.json#L18)

Return to the odds of one to seven. One patch doubles the odds to two to seven. The correct answer probability becomes two ninths. Subtract one eighth and get seven over seventy two. Three times this value is seven over twenty four. Write that fraction next to the field that stores the sum of the single gains.

回到一比七。单次修复使胜算变为二比七，正确概率为九分之二。减去八分之一得到七十二分之七。乘三得到二十四分之七。把分数标到单项增量和旁边。

## 16. Compute the joint gain · 再算联合增益

[reference.json · 24](reference.json#L24)

All three patches multiply the odds by eight, giving eight to seven. The probability is now eight fifteenths. Subtract the original one eighth. The gain is forty nine over one hundred and twenty. Divide by seven over twenty four. You obtain one point four, a substantial excess in a system whose gap was additive by construction.

三个修复使胜算乘八，得到八比七，概率为十五分之八。减去八分之一，增量是一百二十分之四十九。再除以二十四分之七得一点四，而生成时的分差严格可加。

## 17. Interpret floating point residue · 检查浮点残差

[reference.json · 8](reference.json#L8)

Scroll back to the gap contrasts. You may see a tiny nonzero value several decimal places beyond a billionth. The table was serialized with twelve significant digits and we are subtracting rounded quantities. Compare against the tolerance recorded in the summary function. Treating every nonzero bit as an interaction would reject our exact algebraic negative control.

回到分差对照。可能看到远小于十亿分之一的非零数。表格保存十二位有效数字，相减的是舍入后的量。应使用汇总函数声明的容差，把每个非零尾数当交互会误判代数上的阴性对照。

## 18. Define a positive result · 定义阳性标准

[starter.py · 39](starter.py#L39)

Before aggregating contexts, specify two decision rules. The probability rule fires if the ratio exceeds one by more than a small tolerance. The gap rule looks for any pair or triple contrast whose absolute magnitude exceeds the tolerance. Using the largest absolute contrast matters. Opposite signs could cancel if we used only the joint excess.

汇总之前先定两个判据。概率比例超过一并越过容差就触发第一条。任一二阶或三阶分差对照绝对值超过容差就触发第二条。要取最大绝对值，因为只看总超额量会被异号抵消。

## 19. Identify six false positives · 识别六个误报

[reference.json · 4](reference.json#L4)

The additive model gives six positive probability results across eight contexts. Its gap rule fires zero times. Examine the two exceptions. They have the largest starting probabilities in this sweep, so upward moves approach saturation more quickly. These eight contexts form a designed grid. The fraction six out of eight describes this grid without estimating a population frequency.

可加模型八种上下文中，概率判据触发六次，分差判据零次。另两种初始概率最大，上升较快靠近饱和。这八种条件是人为网格，八分之六只描述网格，不能估计总体发生率。

## 20. Derive the crossing point · 推导转折点

[solution.py · 57](solution.py#L57)

Call the denominator of the starting odds n. The probability after one patch is two divided by n plus two. After three it is eight divided by n plus eight. Subtract the baseline from both and simplify their gain ratio. It becomes seven times n plus two in parentheses, divided by three times n plus eight in parentheses.

初始胜算分母记为 n。单次概率为二除以括号 n 加二，三次为八除以括号 n 加八。两者各减基线，再求联合增量除以三倍单次增量。化简得七乘括号 n 加二，再除以三乘括号 n 加八。

## 21. Check the predicted boundary · 对照阈值预测

[solution.py · 58](solution.py#L58)

Set that expression equal to one. Seven n plus fourteen equals three n plus twenty four. Subtract three n and fourteen from the two sides. Four n equals ten, so the crossing occurs at two and a half. Among our eight denominators, exactly six are larger. The algebra has predicted every positive probability result in the negative control.

令表达式等于一，七倍 n 加十四等于三倍 n 加二十四。两边减去三倍 n 和十四，四倍 n 等于十，交点为二点五。八个分母恰有六个更大。代数预测了阴性对照中的全部概率阳性。

## 22. Recover the planted effect · 核对植入的效应

[test_project.py · 45](test_project.py#L45)

Move to the second model. The gap rule should now fire in all eight contexts. Inspect the pair indexed by masks one and two. Its contrast is approximately zero point four zero five, the logarithm of one point five. The other pairs and the triple are numerically zero. That localization is a stronger check than detecting some discrepancy anywhere.

第二个模型中分差判据应在八种条件全部触发。一号和二号构成的那对约为零点四零五，即一点五的自然对数。其他对和三阶项数值上为零。定位到具体位置比只发现某处异常更严格。

## 23. Build a cancellation example · 创造抵消反例

[solution.py · 32](solution.py#L32)

Try one more counterexample. Add a positive interaction of four tenths to the first pair and a negative interaction of four tenths to the second pair. Include both changes when all bits are active. The joint excess vanishes, even though the pairwise effects are substantial. This is why a full table can invalidate a conclusion drawn from the endpoints.

再造一个反例。第一对加零点四交互，第二对加负零点四。三位全开时两项都计入。联合超额量为零，但两项交互都很大。完整表格因此能推翻仅凭端点下的结论。

## 24. Limit the refutation · 准确限定反驳

[solution.py · 65](solution.py#L65)

Write the final conclusion in two parts. A probability gain ratio above one cannot by itself establish an internal interaction. A nonzero gap contrast establishes nonadditivity of this measured response under these specified patches. To localize a mechanism in a trained model, test candidate intermediates and paired controls directly. Our construction refutes an inference, without disputing anyone's reported measurements.

结论分两部分。概率增益比大于一，单独不足以证明内部交互。分差对照非零表明指定修复下的这项读数不可加。要定位训练模型内的机制，还需直接检验候选中间量和配对对照。本例反驳的是推断，不质疑他人报告的测量。
