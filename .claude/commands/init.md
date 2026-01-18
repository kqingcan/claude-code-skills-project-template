---
name: init
description: 项目初始化 - 从需求到可执行任务的完整流程
arguments:
  - name: project_name
    description: 项目名称
    required: true
  - name: type
    description: 项目类型 (web/api/fullstack/cli/mobile)
    required: false
    default: fullstack
---

# 项目初始化

启动项目 `$ARGUMENTS.project_name` 的完整初始化流程。

## 执行流程

### Phase 1: 需求理解

使用 `@project-init` 和 `@brainstorming` 技能：

1. 询问产品定位和核心价值
2. 明确 MVP 功能范围
3. 确定约束条件（时间、资源、技术）
4. 定义成功标准

### Phase 2: 技术选型

使用 `@tech-stack-evaluator` 技能：

1. 根据需求推荐技术栈
2. 对比候选方案
3. 确定最终选型
4. 记录决策理由

### Phase 3: 架构设计

使用 `@software-architecture` 技能：

1. 设计模块划分
2. 定义模块间关系
3. 绘制架构图
4. 设计数据模型

### Phase 4: 任务分解

使用 `@writing-plans` 技能：

1. 按功能垂直切片
2. 分解为2-4 小时粒度任务
3. 标注任务依赖关系
4. 估算各阶段时间

### Phase 5: 生成文档

生成以下文件：

| 文件 | 内容 |
|------|------|
| `PROJECT.md` | 项目概览 |
| `TODO.md` | 任务列表 |
| `docs/architecture.md` | 架构设计 |
| `docs/tech-stack.md` | 技术选型 |

## 输出示例

完成后输出：

```
✅ 项目初始化完成！

📁 已生成文件：
- PROJECT.md
- TODO.md
- docs/architecture.md
- docs/tech-stack.md

📊 任务概览：
- 总任务数：XX
- 预计工期：X周

🚀 下一步：
运行 /todo next 查看第一个任务
```

## 注意事项

- 每个阶段完成后确认再继续
- 不要跳过需求理解阶段
- 保持任务粒度适中