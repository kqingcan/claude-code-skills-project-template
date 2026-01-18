# Skills 使用指南

> 快速上手 Claude Skills 系统

## 🚀 快速开始

**自动触发**：直接描述需求，Claude 自动选择 Skills  
**手动引用**：使用 `@skill-name` 明确引用

## 🔥 高频场景

| 场景 | Skill |
|------|-------|
| 实现功能 | `@tdd-workflow` |
| 修复Bug | `@debug-helper` |
| 代码审查 | `@code-review` |
| 设计API | `@api-design` |

## 📚 Skills 分类

**🔥 高频**：tdd-workflow, code-review, api-design, debug-helper  
**🚀 项目**：project-init, todo-manager, writing-plans  
**📄 文档**：pdf, docx, pptx, xlsx（含可执行脚本）

> 完整列表见 `AGENT.md`

## 💡 使用技巧

- Skills 可自动协同工作
- 使用 `/plan` `/review` `/test` 等快捷命令
- 文档类 Skills 包含可执行脚本

## 🎯 最佳实践

**✅ DO**：明确描述需求、信任自动触发、熟悉高频Skills  
**❌ DON'T**：过度手动引用、一次加载太多、忽略Core Rules

## 📖 相关文档

- `AGENT.md` - 完整索引
- `.claude/rules/core/` - 核心规则
- `.claude/commands/` - Slash 命令

祝你使用愉快！🚀
