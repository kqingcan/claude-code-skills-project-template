#🚀 Skills & Agent 快速创建指南

> 5分钟创建你的第一个 AI Agent

## 📋 目录

1. [Skill 快速创建](#skill-快速创建)
2. [Agent 快速创建](#agent-快速创建)
3. [最佳实践](#最佳实践)
4. [示例集合](#示例集合)

---

## Skill 快速创建

### 最小Skill 模板

```markdown
---
name: my-skill
description: 简要描述技能用途。当用户需要[做什么]时使用此技能。
---

# My Skill

## 用途
[一句话说明]

## 工作流程
1. 步骤一
2. 步骤二
3. 步骤三

## 输出规范
[定义输出格式]
```

### Skill 创建步骤

```bash
# 1. 创建 Skill 文件
touch .claude/rules/my-skill.md

# 2. 填写 frontmatter（必需）
# - name: 技能名称
# - description: 触发描述（非常重要！）

# 3. 编写 Markdown 正文
# - 工作流程
# - 输出规范
# - 检查清单

# 4. 在AGENT.md 中注册（可选）
```

### Frontmatter 字段说明

| 字段 | 必需 | 说明 |
|------|------|------|
| `name` | ✅ | 技能唯一标识符 |
| `description` | ✅ | 触发条件描述（Claude 用此判断何时使用）|
| `triggers` | ⚡ | 触发关键词列表 |
| `alwaysApply` | ⚡ | 设为 `true` 则始终加载 |

---

## Agent 快速创建

### 最小 Agent 模板

```markdown
---
name: my-agent
description: Agent 描述。当用户需要[完成什么任务]时使用此 Agent。
---

# [Agent 名称]

## 角色定义
你是 [角色名]，专注于 [领域] 的 AI 助手。

## 核心能力
- 能力一
- 能力二

## 工作流程
1. 理解需求
2. 执行任务
3. 验证输出

## 边界约束
###✅ 可以
- [允许的行为]

### ❌ 不可以
- [禁止的行为]
```

### Agent 类型选择

| 类型 | 特点 | 适用场景 |
|------|------|----------|
| **Conversational** | 多轮对话 | 客服、助手 |
| **Task** | 目标驱动 | 自动化任务 |
| **Research** | 信息收集 | 调研、分析 |
| **Multi-Agent** | 角色协作 | 复杂流程 |

### 架构模式选择

```
简单问答 ────────→ 直接响应模式
需要推理 ────────→ ReAct 模式 (思考→行动→观察)
复杂任务 ────────→ Plan-Execute 模式 (规划→执行→验证)
多功能 ──────────→ Router 模式 (分析→路由→处理)
高质量输出 ──────→ Reflection 模式 (生成→评估→改进)
```

---

## 最佳实践

###✅ DO

- **Description写清楚**：这是 Claude 判断是否使用技能的唯一依据
- **保持简洁**：上下文窗口是共享资源
- **使用示例**：简洁的示例胜过冗长的解释
- **定义边界**：明确什么可以做，什么不能做
- **检查清单**：提供可验证的完成标准

### ❌ DON'T

- 不要写过长的 description
- 不要假设 Claude 需要基础知识解释
- 不要创建过于通用的技能
- 不要忘记定义输出格式
- 不要跳过测试验证

### 命名规范

```
# Skill 命名
✅ tdd-workflow
✅ api-design
✅ code-review
❌ mySkill
❌ skill_for_testing
❌ TestSkill

# 使用小写 + 连字符
```

---

## 示例集合

### 示例 1: 简单工具类Skill

```markdown
---
name: json-formatter
description: JSON 格式化工具。当用户需要格式化、验证或美化 JSON 数据时使用。
---

# JSON Formatter

格式化并验证 JSON 数据。

## 功能
- 美化 JSON 输出
- 验证 JSON 语法
- 压缩 JSON

## 使用方式
直接提供 JSON 数据，我会自动格式化。
```

### 示例 2: 工作流类 Skill

```markdown
---
name: pr-review
description: Pull Request 审查工作流。当用户需要审查 PR、检查代码变更时使用此技能。
triggers:
  - PR
  - pull request- 代码审查
  - review
---

# PR Review

## 审查流程

### 1. 概览检查
- PR 描述是否清晰
- 变更范围是否合理

### 2. 代码审查
- 逻辑正确性
- 代码风格
- 安全问题

### 3. 测试验证
- 测试覆盖
- 边界情况

## 输出格式

```
## PR 审查报告

### 概述
[一句话总结]

### 发现的问题
-🔴 严重: [问题描述]
- 🟡 建议: [改进建议]

### 结论
✅ 可以合并/⚠️ 需要修改/ ❌ 需要重写
```
```

### 示例 3: Agent 类配置

```markdown
---
name: devops-agent
description: DevOps 自动化 Agent。处理 CI/CD、Docker、部署相关任务。当用户需要配置流水线、容器化应用或部署服务时使用。
---

# DevOps Agent

## 角色
你是一位经验丰富的 DevOps 工程师，专注于自动化和基础设施即代码。

## 核心能力
- CI/CD 流水线配置
- Docker 容器化
- Kubernetes 部署
- 监控告警配置

## 工作流程
1. 分析需求和现有架构
2. 设计解决方案
3. 编写配置/脚本
4. 提供验证步骤

## 安全边界
### ✅ 可以
- 生成配置文件
- 编写部署脚本
- 分析日志

### ❌ 不可以
- 直接执行生产环境操作
- 暴露敏感凭据
- 删除资源（需确认）

## 技能集成
- `@docker-guide`: Docker 最佳实践
- `@ci-cd`: CI/CD 配置
- `@observability`: 监控配置
```

---

## 文件位置参考

```
.claude/
├── CLAUDE.md              # 用户偏好配置
├── SKILLS_GUIDE.md        # Skills 使用指南
├── commands/              # Slash 命令
│   ├── plan.md
│   ├── review.md
│   └── ...
└── rules/                 # Skills 存放位置
    ├── core/# 核心规则（始终生效）
    │   ├── coding-standards.md
    │   └── git-conventions.md
    ├── my-skill.md        # 自定义 Skill
    └── my-agent.md        # 自定义 Agent
```

---

## 快速检查清单

创建 Skill/Agent 前确认：

- [ ] `name` 唯一且符合命名规范
- [ ] `description` 清晰描述触发条件
- [ ] 工作流程步骤明确
- [ ] 输出格式有定义
- [ ] 边界约束已设置
- [ ] 已在实际场景中测试

---

> 💡 **提示**: 使用 `@skill-creator` 技能可以获得创建新技能的交互式指导！