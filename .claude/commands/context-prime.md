---
name: context-prime
description: 初始化项目上下文，加载关键文件和项目结构
arguments:
  - name: scope
    description: 上下文范围 (full/minimal)
    required: false
---

# 项目上下文初始化

## 任务

加载项目关键信息，建立完整的项目理解。

## 执行步骤

### 1. 项目结构探索

```bash
# 查看目录结构
ls -la
find . -type f -name "*.md" -maxdepth 2
```

### 2. 加载核心文件

按优先级加载：

1. **配置文件**
   - `CLAUDE.md` / `AGENT.md`
   - `package.json` / `pyproject.toml`
   - `tsconfig.json`

2. **文档文件**
   - `README.md`
   - `docs/architecture.md`

3. **入口文件**
   - `src/index.ts` / `src/main.ts`
   - `src/App.tsx`

### 3. 识别技术栈

分析并报告：
- 编程语言
- 框架/库
- 构建工具
- 测试框架

### 4. 输出摘要

```markdown
## 项目概览

- **名称**: [项目名]
- **类型**: [Web App/API/CLI/Library]
- **技术栈**: [主要技术]

## 目录结构

[关键目录说明]

## 常用命令

- 开发: `npm run dev`
- 测试: `npm test`
- 构建: `npm run build`

## 注意事项

[从CLAUDE.md 提取的关键规则]
```

### 5. 确认就绪

提示用户项目上下文已加载，可以开始工作。