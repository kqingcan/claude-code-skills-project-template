# AI Agent 技能 (AI Agent)

>🤖 AI Agent 开发、编排和优化相关技能

## 概述

本目录包含构建和管理 AI Agent 系统所需的全部技能，从单个 Agent 创建到多Agent 协作编排。

## 技能列表

### 🔄 多Agent协作

| 技能 | 文件 | 用途 |
|------|------|------|
| 多Agent编排 | `multi-agent-orchestration.md` | 设计多Agent协作工作流 |
| 子代理开发 | `subagent-development.md` | 任务分解和子代理调度 |
| Agent创建 | `agent-creator.md` | 创建自定义AI Agent |

### 🧠 上下文与Prompt

| 技能 | 文件 | 用途 |
|------|------|------|
| 上下文工程 | `context-engineering.md` | 上下文优化和Token管理 |
| 上下文初始化 | `context-prime.md` | 快速建立项目上下文 |
| Prompt工程 | `prompt-engineer.md` | 提示词设计和优化 |

### 🔧 工具集成

| 技能 | 文件 | 用途 |
|------|------|------|
| MCP开发 | `mcp-builder.md` | 创建MCP服务器 |
| MCP管理 | `mcp-management.md` | MCP配置和管理 |
| RAG构建 | `rag-builder.md` | 检索增强生成系统 |

### 🎯 思维与自动化

| 技能 | 文件 | 用途 |
|------|------|------|
| 顺序思维 | `sequential-thinking.md` | 结构化推理过程 |
| Hooks指南 | `hooks-guide.md` | Claude生命周期钩子 |
| n8n工作流 | `n8n-workflow.md` | 自动化工作流设计 |
| Artifacts | `artifacts-builder.md` | 构建交互式组件 |

## 核心概念

### Agent 架构

```
┌─────────────────────────────────────────┐
│              Orchestrator               │
│         (multi-agent-orchestration)     │
├─────────────────────────────────────────┤
│  ┌─────────┐  ┌─────────┐  ┌─────────┐ │
│  │ Agent A │  │ Agent B │  │ Agent C │ │
│  │(creator)│  │(creator)│  │(creator)│ │
│  └────┬────┘  └────┬────┘  └────┬────┘ │
│       │            │            │       │
│       └────────────┴────────────┘       │
│                ↓│
│           Shared Context                │
│       (context-engineering)             │
└─────────────────────────────────────────┘
```

### 技能依赖关系

```mermaid
graph TD
    CE[context-engineering] --> MAO[multi-agent-orchestration]
    PE[prompt-engineer] --> AC[agent-creator]
    AC --> MAO
    MAO --> SUB[subagent-development]
    MCP[mcp-builder] --> RAG[rag-builder]
    CP[context-prime] --> CE
```

## 典型工作流

### 创建新 Agent

```
1. @ai-agent/prompt-engineer     →设计 System Prompt
2. @ai-agent/agent-creator       → 定义 Agent 配置
3. @ai-agent/context-engineering → 优化上下文策略
4. 测试和迭代
```

### 构建多Agent系统

```
1. @ai-agent/multi-agent-orchestration→ 设计工作流
2. @ai-agent/agent-creator              → 创建各个Agent
3. @ai-agent/subagent-development       → 配置子代理
4. @ai-agent/context-engineering        → 上下文共享策略
```

### 构建RAG系统

```
1. @ai-agent/rag-builder         → 设计RAG架构
2. @ai-agent/mcp-builder         → 创建数据源MCP
3. @ai-agent/prompt-engineer     → 优化检索Prompt
```

## 使用方式

```
# 引用单个技能
@ai-agent/multi-agent-orchestration

# 快速开始多Agent开发
/orchestrate

# 创建新Agent
@ai-agent/agent-creator

# 优化上下文
@ai-agent/context-engineering
```

## 模板文件

相关模板位于 `templates/` 目录：
- `AGENT_TEMPLATE.md` - Agent 完整模板
- `AGENT_INTERFACE_TEMPLATE.md` - Agent 接口定义模板
- `SKILL_TEMPLATE.md` - Skill 创建模板

## 与其他目录的关系

| 目录 | 关系 |
|------|------|
| `core/` | 核心规则，Agent 必须遵循 |
| `development/` | 开发技能，Agent 可调用 |
| `workflows/` | 工作流示例，参考模板 |
| `templates/` | 模板文件，快速创建 |

---

>💡 **提示**: 使用 `@ai-agent/multi-agent-orchestration` 了解完整的多Agent编排框架