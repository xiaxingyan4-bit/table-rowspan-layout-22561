# 试做来源与局限

2026-12-28，OpenAI Codex（GPT-6）同一工作会话内的自拟题试做。题面、起始工程、试做、参考解和测试在同一上下文制作。prompt.md 是整理后的任务输入与起始实现，未另发外部请求，无逐字聊天记录。output/engine.py 为这次实际生成并运行的试做代码，output/checks.py 为同会话逐题编写的断言，参考版的自测另由判定器生成。没有独立盲测或第三方审阅。

自动检查为 80/80。人工 F、G、H 共 20 分待审。分组结果见 reports/trial.json，起始版反例见 reports/starter.json。
