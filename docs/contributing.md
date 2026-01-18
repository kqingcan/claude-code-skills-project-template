# 贡献指南

>🤝 感谢你对本项目的关注！本文档将指导你如何参与贡献。

## 开始之前

### 环境准备

1. Fork 本仓库
2. 克隆到本地：
   ```bash
   git clone https://github.com/your-username/project.git
   cd project
   ```
3. 安装依赖：
   ```bash
   npm install
   ```
4. 创建功能分支：
   ```bash
   git checkout -b feature/your-feature-name
   ```

## 开发流程

### 1. 分支命名规范

```
feature/[issue-id]-简短描述    # 新功能
bugfix/[issue-id]-简短描述     # Bug修复
hotfix/[issue-id]-简短描述     # 紧急修复
docs/简短描述                  # 文档更新
```

### 2. 提交规范

遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Type类型**:

| Type | 说明 |
|------|------|
| feat | 新功能 |
| fix | Bug 修复 |
| docs | 文档更新 |
| style | 代码格式 |
| refactor | 重构 |
| test | 测试相关 |
| chore | 构建/工具 |

### 3. 代码规范

- 遵循项目的 ESLint/Prettier 配置
- 运行 `npm run lint` 检查代码风格
- 确保所有测试通过：`npm test`

### 4. 提交 PR

1. 确保代码通过所有检查
2. 更新相关文档
3. 填写 PR 模板
4. 等待代码审查

## PR 模板

```markdown
## 变更描述

[简要描述你的变更]

## 变更类型

- [ ] 新功能
- [ ] Bug 修复
- [ ] 文档更新
- [ ] 重构
- [ ] 其他

## 检查清单

- [ ] 代码通过 lint 检查
- [ ] 添加了必要的测试
- [ ] 更新了相关文档
- [ ] 本地测试通过

## 关联Issue

Closes #[issue-number]
```

## 代码审查

### 审查标准

- 代码质量和可读性
- 测试覆盖率
- 文档完整性
- 安全性考虑

### 反馈处理

- 及时回复审查意见
- 必要时进行讨论
- 根据反馈修改代码

## 问题反馈

### 报告 Bug

请包含以下信息：

1. 问题描述
2. 复现步骤
3. 预期行为
4. 实际行为
5. 环境信息

### 功能建议

1. 描述你想要的功能
2. 说明使用场景
3. 提供可能的实现方案

## 行为准则

- 尊重所有贡献者
- 保持建设性的讨论
- 接受不同的观点

---

> 💡 如有疑问，欢迎在 Issue 中讨论！