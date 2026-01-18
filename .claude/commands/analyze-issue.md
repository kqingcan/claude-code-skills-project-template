---
name: analyze-issue
description: 分析 GitHub Issue 并创建详细的实施规范
arguments:
  - name: issue_number
    description: GitHub Issue 编号
    required: true
---

# 分析 GitHub Issue

## 任务

分析 GitHub Issue #$ARGUMENTS.issue_number，创建全面的实施规范。

## 执行步骤

### 1. 获取 Issue 详情

```bash
gh issue view $ARGUMENTS.issue_number --json title,body,labels,assignees,milestone
```

### 2. 分析需求

请分析以下内容：
- **核心需求**: Issue要解决什么问题？
- **验收标准**: 如何判断任务完成？
- **影响范围**: 涉及哪些模块/文件？
- **依赖关系**: 是否依赖其他 Issue 或功能？

### 3. 生成实施规范

输出格式：

```markdown
## Issue #$ARGUMENTS.issue_number 实施规范

### 📋 概要
[一句话描述]

### 🎯 目标
- [ ] 目标 1
- [ ] 目标 2

### 📁涉及文件
- `path/to/file1.ts` - [修改说明]
- `path/to/file2.ts` - [修改说明]

### 🔧 实施步骤
1. [步骤 1]
2. [步骤 2]
3. [步骤 3]

### ✅ 验收标准
- [ ] 标准 1
- [ ] 标准 2

### ⚠️ 风险与注意事项
- [风险/注意事项]

### 🧪 测试计划
- [ ] 单元测试
- [ ] 集成测试
```

### 4. 确认

生成规范后，询问用户是否：
- 开始实施
- 需要调整规范
- 创建子任务