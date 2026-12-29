# 跨行单元格占位丢失与整段落位冲突

离线教学任务，仅用 Python 标准库。在 CPython 3.8.15 新的可写目录执行 python -I -B run_all.py。三个独立进程分别运行本地起始版、同会话试做版和参考版，重建 reports/ 下的报告。单独运行试做版可执行 python -I -B tests/verify.py trial。勿用 -O 关闭断言。起始版预期退出 1，其余两版退出 0，全部符合预期时总入口退出 0。

交给答题者 instruction.md、rubric.md 和 environment/，其余供评测方保留。本地评测已审查的候选代码时，复制整个目录到临时目录，只替换 trial/output/ 下两个文件，单跑 trial。子进程没有安全隔离能力，勿直接运行未知外来代码。environment/Dockerfile 仅用于描述起始环境，未构建或实测 Docker、Harbor CLI。主要入口使用标准 Python。

自动得分上限 80，人工项尚未判定。试做和出题来自同一会话，详见 trial/provenance.md。


首例的独立手算可执行 python -I -B example.py，对照 reports/example.txt。此例只验证关键数值，不代替全套测试。


复核评分时请对照 rubric.md 的人工记录表。仅需可写目录和本地 Python 子进程权限，所有脚本使用标准库。scorecard.py 在完成自动评分后展示供人工检查的信息。

## 在可写目录复测

初始题、试做与参考答案分别在独立进程中运行。运行下列命令，逐条核对 reports/replay.txt 的真实输出，保留完整目录结构。测试不依赖网络或外部服务。

~~~text
python --version
python -I -B run_all.py
python -I -B tests/verify.py trial
python -I -B example.py
python -I -B audit.py
~~~

最后一条命令仅补充交叉验证，不另计分。运行记录来自 Windows CPython 3.8.15。请保留 LF 换行，以便核对清单。更换解释器可能影响行事件计数。
