---
description: 初始化项目上下文，快速了解项目结构和规范
---

# 上下文初始化命令

快速建立对当前项目的全面理解。

## 执行步骤

### 1. 探索项目结构

```bash
# 查看目录结构
tree -L 2 -I 'node_modules|.git|dist|build|__pycache__|.venv'
```

### 2. 加载关键配置

按优先级读取以下文件：

1. `AGENT.md` 或 `CLAUDE.md` - AI 配置规范
2. `README.md` - 项目概述
3. `package.json` / `Cargo.toml` / `pyproject.toml` - 依赖信息

### 3. 识别项目类型

根据配置文件识别：
- `next.config.js` → Next.js
- `vite.config.ts` → Vite
- `Cargo.toml` → Rust
- `go.mod` → Go

### 4. 输出项目摘要

```markdown
## 项目概述

**名称**: [项目名]
**类型**: [Web App / API / CLI / Library]
**技术栈**: [主要技术]

### 关键命令
- 开发: `[dev command]`
- 测试: `[test command]`
- 构建: `[build command]`

### 重要约束
- [约束1]
- [约束2]

### 准备就绪
已了解项目上下文，请告诉我需要做什么。
```

## 注意事项

- 只加载必要的文件，避免消耗过多 Token
- 使用 `@` 引用而非粘贴内容
- 如果项目较大，先了解整体再深入细节