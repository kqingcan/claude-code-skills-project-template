---
name: create-pr
description: 创建 Pull Request，自动生成规范的 PR 描述
arguments:
  - name: base_branch
    description: 目标分支 (默认: main)
    required: false
---

# 创建 Pull Request

## 任务

基于当前分支的变更，创建一个规范的 Pull Request。

## 执行步骤

### 1. 检查当前状态

```bash
# 获取当前分支
git branch --show-current

# 检查是否有未提交的更改
git status --porcelain
```

如果有未提交的更改，提示用户先提交。

### 2. 分析变更

```bash
# 获取与目标分支的差异
git log origin/${ARGUMENTS.base_branch:-main}..HEAD --oneline

# 获取变更的文件
git diff origin/${ARGUMENTS.base_branch:-main} --stat
```

### 3. 生成 PR 描述

根据 commit 历史和变更内容，生成以下格式的 PR 描述：

```markdown
## 📋 概要

[简要描述此PR 的目的]

## 🔄 变更类型

- [ ] 🐛 Bug 修复
- [ ] ✨ 新功能
- [ ] 🔧 重构
- [ ] 📝 文档更新
- [ ] 🎨 样式调整
- [ ] ⚡ 性能优化

## 📝 变更内容

- [变更 1]
- [变更 2]

## 🧪 测试

- [ ] 单元测试通过
- [ ] 集成测试通过
- [ ] 手动测试完成

## 📸 截图 (如适用)

##✅ 检查清单

- [ ] 代码符合项目规范
- [ ] 已添加必要的测试
- [ ] 文档已更新
- [ ] 无console.log 或调试代码
```

### 4. 创建 PR

```bash
gh pr create \
  --base ${ARGUMENTS.base_branch:-main} \
  --title "[类型]: 简要描述" \
  --body "生成的描述内容"
```

### 5. 输出结果

显示创建的 PR 链接和后续操作建议。