---
name: deps
description: 检查和更新项目依赖
arguments:
  - name: action
    description: 操作类型 (check/update/outdated)
    required: false
    default: check
---

# 依赖管理

检查项目依赖状态，操作：`$ARGUMENTS.action`

## 执行步骤

### 1. 检查过时依赖

```bash
# 查看过时的包
npm outdated

# 详细信息
npx npm-check-updates
```

### 2. 依赖分析

- [ ] 检查未使用的依赖
- [ ] 检查重复依赖
- [ ] 检查依赖大小

```bash
# 分析包大小
npx bundlephobia <package-name>

# 检查未使用依赖
npx depcheck
```

### 3. 更新策略

| 类型 | 策略 |
|------|------|
| patch | 自动更新 (x.x.1→ x.x.2) |
| minor | 评估后更新 (x.1.x → x.2.x) |
| major | 谨慎评估 (1.x.x → 2.x.x) |

### 4. 安全更新

```bash
# 自动修复安全漏洞
npm audit fix

# 强制更新 (谨慎使用)
npm audit fix --force
```

### 5. 更新流程

1. 创建更新分支
2. 更新依赖
3. 运行测试
4. 检查构建
5. 提交 PR

## 输出报告

-过时依赖列表
- 安全漏洞统计
- 更新建议