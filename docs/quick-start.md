#🚀 快速开始指南

> 5分钟内配置好你的 Claude Code 开发环境

---

## 📋 前置要求

- Claude Code CLI 已安装
- Node.js 18+ 或 Python 3.8+
- Git

---

## 🔧 安装步骤

### 1. 克隆模板

```bash
git clone https://github.com/your-username/claude-skills-template.git my-project
cd my-project
```

### 2. 初始化配置

```bash
# 复制本地配置模板
cp CLAUDE.md.example CLAUDE.md

# 根据项目修改配置
# 编辑 CLAUDE.md 中的项目信息
```

### 3. 启动 Claude Code

```bash
claude
```

---

## 📁 目录结构

```
.claude/
├── rules/          # 52个技能文件
├── commands/       # 10个自定义命令
├── hooks/          # 自动化钩子
└── settings.json   # 配置文件
```

---

## ⚡ 常用命令

| 命令 | 说明 |
|------|------|
| `/plan` | 规划复杂任务 |
| `/review` | 代码审查 |
| `/test` | 编写测试 |
| `/commit` | 生成提交信息 |
| `/prime` | 加载项目上下文 |

---

## 🎯 下一步

1. 阅读 `CLAUDE.md` 了解完整配置
2. 浏览 `.claude/rules/` 查看可用技能
3. 根据项目需求自定义配置

---

> 💡 遇到问题？查看 `docs/` 目录下的详细文档