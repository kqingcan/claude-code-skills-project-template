---
description: 生成规范的 commit message
---

# Commit Message 生成命令

分析暂存的变更，生成符合 Conventional Commits 规范的提交信息。

## 使用方式

```
/commit
```

## 执行步骤

1. 运行 `git diff --staged` 获取暂存变更
2. 分析变更内容和影响范围
3. 生成规范的 commit message

## Commit格式

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type 类型

| Type | 说明 |
|------|------|
| feat | 新功能 |
| fix | Bug 修复 |
| docs | 文档更新 |
| style | 代码格式（不影响逻辑） |
| refactor | 重构 |
| perf | 性能优化 |
| test | 测试相关 |
| chore | 构建/工具变更 |

### 规则

- subject 不超过 50 字符
- 使用祈使句（"添加"而非"添加了"）
- 首字母小写，结尾不加句号
- body 说明 what和 why，而非 how

## 输出示例

```
feat(auth):添加 OAuth2.0 登录支持

- 集成 Google OAuth 认证
- 添加 token刷新机制
- 更新用户模型

Closes #123
```

## 多文件变更

如果变更涉及多个不相关的功能，建议拆分为多个提交。