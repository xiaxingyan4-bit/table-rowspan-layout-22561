# 来源和许可

任务 #22561。除下列标注外，本题程序、材料与数据由 AI 辅助新编，公共测试框架按需复用。合成输入不含个人信息、客户数据或有效凭证。未分发 Python 运行时、第三方仓库或镜像。本清单及 SHA256SUMS.json 由本地脚本生成。

在有权授权范围内，代码按 MIT（见 LICENSE.txt），题面、原创说明、合成样本、运行报告和评分表按 CC0 1.0（https://creativecommons.org/publicdomain/zero/1.0/legalcode）提供，允许模型训练、评测与改写加工。AI 生成部分不保证独占性。标准许可证按原条款使用。

| 文件 | 来源 |
|---|---|
| environment/checks.py | 同会话 AI 自编 |
| environment/Dockerfile | 自编，引用 Python 官方基础镜像，未随附镜像 |
| environment/engine.py | 同会话 AI 自编 |
| environment/fixtures.json | 自编合成输入，固定种子生成 |
| example.py | 同会话 AI 自编 |
| instruction.md | 同会话 AI 自编 |
| LICENSE.txt | MIT 标准许可文本 https://opensource.org/license/mit |
| README.md | 同会话 AI 自编 |
| reports/example.txt | 本机执行生成 |
| reports/reference.json | 本机执行生成 |
| reports/starter.json | 本机执行生成 |
| reports/trial.json | 本机执行生成 |
| REVIEW.md | 同会话 AI 自编 |
| rubric.md | 同会话 AI 自编 |
| run_all.py | 同会话 AI 自编 |
| scorecard.py | 同会话 AI 自编 |
| solution/checks.py | 本题公开边界值与判定结果自动生成 |
| solution/engine.py | 同会话 AI 自编 |
| solution/notes.md | 同会话 AI 自编 |
| tests/cases.py | 同会话 AI 自编 |
| tests/verify.py | 同会话 AI 自编 |
| trial/output/checks.py | 同会话 AI 自编 |
| trial/output/engine.py | 同会话 AI 自编 |
| trial/prompt.md | 同会话 AI 自编 |
| trial/provenance.md | 同会话 AI 自编 |

## 交付前复查

2026-12-29 补充 audit.py 和验收指引，均由 AI 辅助自编，采用合成输入。reports/replay.txt 记录本机实测命令与标准输出。.gitattributes 统一文本换行。参考解自测去掉未使用的导入。补充等效索引说明，保留试做输入存档、试做源码与原始判分逻辑。新增内容沿用本题权利声明。
