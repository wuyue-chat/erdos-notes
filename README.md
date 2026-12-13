# Erdős problems · Exploratory number theory notes

**AI-generated drafts for discussion · 13 December 2026**

A recreational experiment with six problems from [Thomas Bloom’s Erdős Problems collection](https://www.erdosproblems.com/). The person sharing these files asked OpenAI Codex to explore some problems. Codex selected the questions, drafted the arguments, wrote the code and ran the checks. The person sharing the files has not independently verified the mathematics. No complete solution or priority claim is made.

**Start with [Problem 1073 in English](1073-en.md)**. It asks how often a composite number divides some factorial plus one. The draft groups divisors by their number of prime factors, with multiplicity. Can you spot a gap in the uniform estimate in Step 3, or point to an earlier treatment? Specific corrections and references are welcome in Issues.

## 中文目录

这是一次出于好奇的数学探索。分享者提出了尝试开放题的想法，OpenAI Codex 负责选题、推导、写作、编程和运行检查。**分享者没有独立核验这些推导。六道原题均未在这里解决，也没有确认这些思路是否已有文献。**

| 笔记 | 值得检查的步骤 | 距离原题还差什么 |
|---|---|---|
| [1073 · 阶乘加一的合数因子](1073.md) · [English](1073-en.md) | 按素因子总数分组，尝试得到 $O(x/\log x)$ | 仍要处理多个素因子对应同一个阶乘下标的限制 |
| [1055 · 素数链](1055.md) | 利用长段之间的间隔给最小素数加上下界 | 依赖底数 2 的 Artin 原根密度假设，不能确定所问极限 |
| [1203 · 最佳偏移量](1203.md) | 从固定偏移量推广到所有偏移量，估计 15 没有独占最优时的比例 | 密度为零的例外集仍可能是无限集 |
| [430、463、680 · 左右两侧的合数](430-463-680.md) | 用截断容斥比较独立模型与整数区间的高阶矩 | 仍有例外，只涉及 680 的第一问 |

如果发现问题，欢迎在 Issues 写下题号、具体步骤，以及你认为缺失的条件、反例或文献链接。中文或英文都可以。

## Reproducing the finite checks · 复核有限计算

Run `python check.py` from this folder with Python 3.13 and assertions enabled. This uses the standard library and the included [table](A1000000000.csv). See [sample output](checks.txt). For the optional OEIS comparison, download [A256519’s b-file](https://oeis.org/A256519/b256519.txt) separately and run `python check.py b256519.txt`. Without this file the OEIS comparison line is omitted.

To regenerate the CSV in a fresh copy of this folder, install the [tested dependencies](requirements.txt) in a virtual environment with `python -m pip install -r requirements.txt` and run `python solve1073.py 1000000000`. This replaces the CSV in that copy.

检查脚本可以逐项验证表中的合数及最小阶乘下标，也会检查若干有限例子和数值常数。两份程序均由同一个 AI 编写。运行成功无法证明一般性结论。第 1073 题的表由本次程序计算，和已有 [OEIS A256519](https://oeis.org/A256519) 的相应部分一致。
