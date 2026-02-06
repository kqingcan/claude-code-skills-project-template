---
name: context-prime
description: 上下文初始化技能。当开始新会话、需要快速了解项目、或需要加载项目上下文时使用此技能。帮助 Claude 快速建立对项目的全面理解。
triggers:
  - 上下文初始化
  - context prime
  - 项目上下文
  - 了解项目
  - 新会话
  - 项目结构
  - 快速了解
  - 项目概览
  - 初始化上下文
  - load context
---

# Context Prime

快速建立项目上下文，让 Claude 高效理解项目结构和规范。

## 核心目标

> **最小Token，最大理解** - 精准加载必要上下文

## 初始化流程

### 1. 项目结构探索

```bash
# 查看目录结构
ls -la
tree -L 2 -I 'node_modules|.git|dist|build'

# 识别项目类型
cat package.json | head -30# Node.js
cat Cargo.toml               # Rust
cat pyproject.toml           # Python
cat go.mod                   # Go
```

### 2. 关键文件加载

**优先级顺序**:

| 优先级 | 文件 | 目的 |
|--------|------|------|
| 1 | `AGENT.md` / `CLAUDE.md` | AI 配置和规范 |
| 2 | `README.md` | 项目概述 |
| 3 | `package.json` /依赖文件 | 技术栈 |
| 4 | 入口文件 | 核心逻辑 |
| 5 | 测试文件 | 使用示例 |

### 3. 上下文检查清单

```markdown
## 项目理解检查

- [ ] 项目类型和目的
- [ ] 技术栈和依赖
- [ ] 目录结构
- [ ] 构建和测试命令
- [ ] 代码规范
- [ ] 架构约束
```

## 快速初始化 Prompt

```
请帮我了解这个项目：

1. 查看目录结构 (tree -L 2)
2. 读取 AGENT.md 或 CLAUDE.md
3. 读取 README.md
4. 读取 package.json (或对应的依赖文件)
5. 总结：项目类型、技术栈、核心功能
```

## 渐进式加载策略

### 层级 1: 元数据 (~100 tokens)
- 项目名称和类型
- 主要技术栈

### 层级 2: 配置 (~500 tokens)
- AGENT.md 核心内容
- 构建命令

### 层级 3: 结构 (~1000 tokens)
- 目录结构
- 关键文件列表

### 层级 4: 详情 (按需)
- 具体文件内容
- API 文档
- 测试用例

## 上下文管理命令

| 命令 | 作用 |
|------|------|
| `/clear` | 清除所有上下文 |
| `/drop @file` | 移除特定文件 |
| `/compact` | 压缩历史对话 |
| `@file` | 加载特定文件 |

## 最佳实践

### ✅ DO

- 先探索再深入
- 使用 `@` 引用而非粘贴
- 按需加载详细文档
- 定期清理无关上下文

### ❌ DON'T

- 不要一次加载整个 src/
- 不要粘贴大段代码
- 不要保留过时上下文
- 不要忽略 AGENT.md

## 项目类型识别

| 标识文件 | 项目类型 |
|----------|----------|
| `package.json` + `next.config.js` | Next.js |
| `package.json` + `vite.config.ts` | Vite |
| `Cargo.toml` | Rust |
| `pyproject.toml` / `setup.py` | Python |
| `go.mod` | Go |
| `pom.xml` / `build.gradle` | Java |

## 输出模板

```markdown
## 项目概述

**名称**: [项目名]
**类型**: [Web App / API / CLI / Library]
**技术栈**: [主要技术]

### 目录结构
[简化的目录树]

### 关键命令
- 开发: `npm run dev`
- 测试: `npm test`
- 构建: `npm run build`

### 注意事项
- [重要约束1]
- [重要约束2]

### 下一步
准备好接受任务，请告诉我需要做什么。
```
