---
name: todo
description: TODO 管理 - 查看、更新和追踪项目任务
arguments:
  - name: action
    description: 操作类型 (status/done/add/next/block)
    required: true
  - name: task
    description: 任务描述或编号
    required: false
---

# TODO 管理

对项目 TODO.md 执行 `$ARGUMENTS.action` 操作。

## 支持的操作

### status - 查看进度

显示当前项目进度概览：

```
📊 项目进度

总体进度: ████████░░░░░░░░░░░░ 40%

| Phase | 完成 | 总数 | 进度 |
|-------|------|------|------|
| Phase 1 | 5 | 5 | 100% |
| Phase 2 | 3 | 10 | 30% |
| Phase 3 | 0 | 8 | 0% |

下一个任务: [任务描述]
```

### done - 标记完成

将指定任务标记为已完成：

1. 更新任务状态 `[ ]` → `[x]`
2. 更新进度概览数字
3. 添加更新日志记录
4. 更新最后修改时间

### add - 新增任务

添加新任务到 TODO.md：

1. 询问任务所属 Phase
2. 添加任务到对应位置
3. 更新总任务数
4. 添加更新日志记录

### next - 下一个任务

显示下一个待完成的任务：

```
📌 下一个任务

Phase2.3: 实现用户登录功能

依赖: Phase 2.1,2.2 ✅
预计时间: 2-3 小时

准备开始？输入 /todo done "用户登录" 完成后标记
```

### block - 标记阻塞

将任务标记为阻塞状态：

1. 更新状态 `[ ]` → `[!]`
2. 添加阻塞原因
3. 添加更新日志

## 使用示例

```bash
/todo status              # 查看进度
/todo done "用户登录"# 标记完成
/todo add "支付集成"       # 新增任务
/todo next                # 查看下一个任务
/todo block "API集成"     # 标记阻塞
```

## 更新规范

每次操作后自动更新：

- [ ] 任务状态
- [ ] 进度统计
- [ ] 更新日志
- [ ] 最后更新时间