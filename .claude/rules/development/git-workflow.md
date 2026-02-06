---
name: git-workflow
description: Git 工作流实践技能（扩展版）。提供详细的 Git 操作指导和工作流示例。与 `@core/git-conventions`（核心规则，始终生效）配合使用，本技能提供更完整的操作流程。
triggers:
  - git workflow
  - git工作流
  - 分支管理
  - branch
  - 合并冲突
  - merge conflict
  - rebase
  - 提交信息
  - commit message
  - git操作
  - 版本控制
---

# Git Workflow

>📌 **与核心规则的关系**: `@core/git-conventions` 定义 Git 的核心规范（始终生效），本技能提供完整的工作流程和操作示例。

提供专业的 Git 版本控制工作流指导，确保团队协作高效有序。

## 分支策略

### 主要分支
- `main/master`：生产环境代码，始终保持可部署状态
- `develop`：开发主分支，集成最新功能

### 功能分支命名
```
feature/[issue-id]-简短描述    # 新功能
bugfix/[issue-id]-简短描述     # Bug修复
hotfix/[issue-id]-简短描述     # 紧急修复
refactor/简短描述              # 重构
docs/简短描述                  # 文档更新
```

## Commit 规范 (Conventional Commits)

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type类型
| Type | 描述 |
|------|------|
| feat | 新功能 |
| fix | Bug 修复 |
| docs | 文档更新 |
| style | 代码格式（不影响逻辑） |
| refactor | 重构（非新功能/修复） |
| perf | 性能优化 |
| test | 测试相关 |
| chore | 构建/工具变更 |

### 示例
```
feat(auth):添加 OAuth2.0 登录支持

- 集成 Google OAuth 认证
- 添加 token刷新机制
- 更新用户模型

Closes #123
```

## 常用工作流

### 开始新功能
```bash
git checkout develop
git pull origin develop
git checkout -b feature/123-user-auth
```

### 提交变更
```bash
git add .
git commit -m "feat(auth): 实现用户登录功能"
git push origin feature/123-user-auth
```

### 合并前更新
```bash
git fetch origin
git rebase origin/develop
# 解决冲突后
git push --force-with-lease
```

## 冲突解决原则

1. **理解双方变更**：先了解冲突原因
2. **保留正确逻辑**：不要简单地选择一方
3. **测试验证**：解决后必须测试
4. **及时沟通**：复杂冲突与相关人员确认

## 与其他技能集成

- **@core/git-conventions**: 核心 Git 规范（始终生效）
- **@finishing-branch**: 分支完成和清理
- **@code-review**: PR 代码审查
- **@tdd-workflow**: 提交前测试验证