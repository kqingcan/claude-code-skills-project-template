---
name: finishing-branch
description: 完成分支技能。当实施完成、所有测试通过、需要决定如何集成工作时使用此技能。引导完成开发工作，呈现合并、PR或清理的结构化选项。
---

# 完成开发分支 (Finishing a Development Branch)

## 概述

引导完成开发工作，呈现清晰选项并处理所选工作流。

> **核心原则**: 验证测试 →呈现选项 → 执行选择 → 清理

## 执行流程

### 步骤 1: 验证测试

**在呈现选项前，验证测试通过**：

```bash
# 运行项目测试套件
npm test / cargo test / pytest / go test ./...
```

**如果测试失败**：
```
测试失败 (<N> 个失败)。必须在完成前修复：

[显示失败]

在测试通过前无法继续合并/PR。
```

停止。不要进入步骤 2。

**如果测试通过**: 继续步骤 2。

### 步骤 2: 确定基础分支

```bash
git merge-base HEAD main2>/dev/null || git merge-base HEAD master 2>/dev/null
```

或询问："这个分支从main 分出- 对吗？"

### 步骤 3: 呈现选项

呈现这4 个选项：

```
实施完成。你想怎么做？

1. 本地合并回<base-branch>
2. 推送并创建 Pull Request
3. 保持分支现状（我稍后处理）
4. 丢弃这个工作

选择哪个？
```

### 步骤 4: 执行选择

#### 选项 1: 本地合并

```bash
# 切换到基础分支
git checkout <base-branch>

# 拉取最新
git pull

# 合并功能分支
git merge <feature-branch>

# 验证合并结果的测试
<test command>

# 如果测试通过
git branch -d <feature-branch>
```

然后：清理 worktree（步骤 5）

#### 选项 2: 推送并创建 PR

```bash
# 推送分支
git push -u origin <feature-branch>

# 创建 PR
gh pr create --title "<title>" --body "##摘要
- [变更点1]
- [变更点2]

## 测试计划
- [ ] [验证步骤]"
```

然后：清理 worktree（步骤 5）

#### 选项 3: 保持现状

报告："保持分支 <name>。Worktree 保留在 <path>。"

**不清理 worktree。**

#### 选项 4: 丢弃

**先确认**：
```
这将永久删除：
- 分支 <name>
- 所有提交：<commit-list>
- Worktree 在 <path>

输入 'discard' 确认。
```

等待确切确认。

如果确认：
```bash
git checkout <base-branch>
git branch -D <feature-branch>
```

然后：清理 worktree（步骤 5）

### 步骤 5: 清理 Worktree

**对于选项 1、2、4**：

检查是否在 worktree 中：
```bash
git worktree list | grep $(git branch --show-current)
```

如果是：
```bash
git worktree remove <worktree-path>
```

**对于选项 3**: 保留worktree。

## 快速参考

| 选项 | 合并 | 推送 | 保留Worktree | 清理分支 |
|------|------|------|---------------|----------|
| 1.本地合并 | ✓ | - | - | ✓ |
| 2. 创建 PR | - | ✓ | ✓ | - |
| 3. 保持现状 | - | - | ✓ | - |
| 4. 丢弃 | - | - | - | ✓ (强制) |

## 与其他技能集成

- **调用者**: `@.claude/rules/executing-plans.md` - 所有任务完成后
- **配对**: `@.claude/rules/git-worktrees.md` - 清理该技能创建的 worktree

## 危险信号

**不要**:
- 在测试失败时继续
- 合并而不验证结果的测试
- 删除工作而不确认
- 没有明确请求就强制推送

**要**:
- 在提供选项前验证测试
- 呈现正好4 个选项
- 选项 4 需要输入确认
- 只对选项 1 和 4 清理 worktree