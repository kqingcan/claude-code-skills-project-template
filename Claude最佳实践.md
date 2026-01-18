1. 上下文配置黄金法则：CLAUDE.md 与 AGENT.md
配置文件的质量直接决定了 Claude 的表现。目前的行业最佳实践是采用“单一事实来源（Single Source of Truth）”策略，并结合分层上下文管理。

1.1 核心策略：AGENT.md + 符号链接 (Symlinks)
为了解决不同 AI 工具（Claude Code, Cursor, Windsurf, Copilot）配置文件格式不统一的问题，社区强烈推荐使用 AGENT.md 作为主配置文件，并通过符号链接兼容 Claude Code。

操作步骤：

在项目根目录创建 AGENT.md（或 AGENTS.md）。

运行以下命令创建指向该文件的符号链接，使 Claude Code 能够识别：

Bash
ln -s AGENT.md CLAUDE.md
注：这样做的好处是，当你更新项目规则时，所有 AI 助手都能同步获取最新上下文，避免维护多份文档 。

1.2 配置文件编写规范（The "Context Diet"）
不要将所有文档都塞进配置文件。Claude 的上下文窗口虽然大，但无论是从成本还是注意力集中的角度，保持精简都是关键。

长度限制：建议控制在 300 行以内 。

渐进式披露 (Progressive Disclosure)：使用 @ 引用详细文档，而不是直接粘贴内容。

差 (Bad): (粘贴了整个 API 接口定义的 JSON)

好 (Good): "Detailed API schemas are available in @docs/api-schema.md. Read only when implementing endpoints."

关键指令清单：

Build/Test Commands: 必须准确。例如 Build: npm run build, Test: npm test -- --watchAll=false。

Tech Stack: 明确版本。例如 "Python 3.11, Django 4.2, using Ninja templates."

Code Style: 简明扼要。例如 "Use TypeScript strict mode. Prefer functional components. No any.".

1.3 AGENT.md 通用模板
Project Identity
This is a [Framework] project using [Library A] and. Core business logic resides in src/core.

Operational Commands
Start Dev: npm run dev

Test: npm test (Run related tests BEFORE submitting changes)

Lint: npm run lint

Coding Standards
Style: StandardJS guidelines.

Error Handling: No silent failures. Wrap external calls in try/catch.

Comments: Explain WHY, not HOW.

Architecture Constraints
🛑 FORBIDDEN: Do not modify src/generated/.

🔒 SECURITY: Never commit API keys. Use .env.

📄 DOCS: See @docs/architecture.md for system design.

2. 高级工作流架构：架构师模式 (Architect Mode)
这是目前社区验证最高效的开发模式，旨在解决模型“边想边写”导致的代码质量下降问题。核心思想是将**思考（Planning）与编码（Coding）**分离。

2.1 双阶段工作流 (The Two-Pass Workflow)
阶段一：架构师 (The Architect)

模型：Claude 3.5 Sonnet / Opus / OpenAI o1

任务：分析需求，阅读现有代码，制定详细的实施计划（Implementation Plan）。绝对不写代码。

输出：一份包含步骤、涉及文件和验证方法的 Markdown 清单。

阶段二：编辑器 (The Editor)

模型：Claude 3.5 Sonnet / DeepSeek V3 / Haiku

任务：严格按照架构师的计划，通过 edit 或 sed 工具修改代码。

优势：这种分工让 Editor 模型只需关注语法正确性，从而大幅降低幻觉率 。

2.2 架构师模式 Prompt 模板
将此 Prompt 保存为 ~/.claude/prompts/architect.md 或作为系统提示词使用：

Role: Senior Software Architect
Objective
Your goal is to design a robust, scalable solution for the user's request. CONSTRAINT: DO NOT WRITE CODE. You must output a structured Implementation Plan.

Workflow
Context Analysis:

Identify core requirements.

List relevant files (@files).

Check for potential side effects or breaking changes.

Implementation Plan:

Break the task into numbered steps.

For each step, specify:

File: Path to the file.

Action: Description of the change (e.g., "Add validateInput function").

Reasoning: Why this change is necessary.

Verification: How to test this specific step.

Output Format
Wait for user approval before asking to proceed to the coding phase. **

3. 提示工程与交互技巧
3.1 XML 结构化提示词
Claude 对 XML 标签非常敏感。在复杂的指令中，使用 XML 隔离上下文和规则效果最好。

示例：Code Review Prompt

XML
<instruction>
    Review the following code changes for security vulnerabilities and performance bottlenecks.
</instruction>

<context>
    Project uses React 18 + Next.js.
    Strict TypeScript is enforced.
</context>

<output_rules>
    1. Group findings by file.
    2. Use 🔴 for Critical, 🟡 for Warning.
    3. Provide fixed code snippets in standard markdown blocks.
</output_rules>
3.2 TDD 循环 (Test-Driven Development Loop)
不要让 Claude 直接写功能代码。

Prompt: "为 [功能X] 编写一个测试用例，确保它覆盖了边界条件。不要写实现代码，只写测试。"

Action: 运行测试，确认失败（Red）。

Prompt: "现在编写实现代码以通过上述测试。"

Action: 运行测试，确认通过（Green）。 这种方法能防止 Claude 生成无法运行的“幻觉代码”.

3.3 有效的 Slash Commands
在 ~/.claude/commands/ 下创建自定义命令以自动化日常任务 。

/review (review.md):
description: Perform a security and style review on staged changes.
Run git diff --staged and analyze the output. Focus on:

SQL Injection risks.

Exposed secrets.

Naming conventions matches project style.

/plan (plan.md): 强制进入“架构师模式”，要求 Claude 先输出计划再行动。

4. 工具链与 MCP 集成
4.1 必备 MCP Servers
通过 MCP (Model Context Protocol) 扩展 Claude 的能力是当前最热趋势。

Sequential Thinking: 必装。允许 Claude 在复杂任务中显式地进行多步推理，类似“思维链” 。

Filesystem & Git: 基础组件，确保赋予适当的读写权限。

Brave Search / Fetch: 让 Claude 能够联网查找最新的文档或库版本，解决知识截止问题 。

4.2 常用快捷键与命令
/clear: 频繁使用！当完成一个任务后，立即清除上下文。过长的会话不仅消耗 Token，还会让模型注意力分散，导致性能下降。

/drop @file: 如果某个文件不再相关，将其从上下文中移除，保持轻量。

/compact: 如果不想丢失历史但 Token 太多，使用此命令让 Claude 总结之前的对话。

5. 总结：高效开发清单
初始化：项目根目录必须有 AGENT.md (软链至 CLAUDE.md)。

启动任务：

小任务 -> 直接 Prompt。

大任务 -> 使用 /plan 或 架构师模式 先生成计划。

编码中：

多用 TDD：先测后写。

由 Claude 运行 git diff 自查。

收尾：

让 Claude 生成 Commit Message。

运行 /clear 开始下一个任务。

遵循这套流程，您将能最大限度地发挥 Claude 3.5 Sonnet 的编码能力，同时将错误率降至最低。
