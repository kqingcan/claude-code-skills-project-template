---
name: fix-issue
description: 分析并修复 GitHub Issue
arguments:
  - name: issue_number
    description: GitHub Issue 编号
    required: true
---

# 修复 GitHub Issue

## 任务

分析 GitHub Issue #$ARGUMENTS.issue_number 并实施修复。

## 执行步骤

### 1. 获取 Issue 信息

```bash
gh issue view $ARGUMENTS.issue_number --json title,body,labels
```

### 2. 分析问题

-理解问题描述
- 识别相关代码
- 确定修复方案

### 3. 创建修复分支

```bash
git checkout -b fix/issue-$ARGUMENTS.issue_number
```

### 4. 实施修复

- 定位问题代码
- 实施修复
- 添加测试

### 5. 验证修复

```bash
npm test
```

### 6. 提交变更

```bash
git add .
git commit -m "fix: 修复 #$ARGUMENTS.issue_number"
```

### 7. 完成

提示用户是否创建 PR。