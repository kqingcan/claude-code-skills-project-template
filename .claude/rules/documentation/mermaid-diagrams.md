---
name: mermaid-diagrams
description: Mermaid 图表生成技能。用于创建流程图、时序图、类图、ER图、甘特图等各类图表。当用户需要可视化架构、流程、数据关系或项目计划时使用此技能。
triggers:
  - mermaid
  - 流程图
  - 时序图
  - 类图
  - ER图
  - 甘特图
  - 图表
  - diagram
---

# Mermaid 图表生成技能

## 概述

本技能用于生成各类 Mermaid 图表，帮助可视化系统架构、业务流程、数据关系等。

## 支持的图表类型

| 类型 | 用途 | 关键字 |
|------|------|--------|
| 流程图 | 业务流程、决策树| `flowchart` |
| 时序图 | API调用、交互流程 | `sequenceDiagram` |
| 类图 | 对象关系、系统设计 | `classDiagram` |
| ER图 | 数据库设计 | `erDiagram` |
| 甘特图 | 项目计划 | `gantt` |
| 状态图 | 状态机 | `stateDiagram-v2` |

---

## 1. 流程图 (Flowchart)

```mermaid
flowchart TD
    A[开始] --> B{条件判断}
    B -->|是| C[执行操作]
    B -->|否| D[其他操作]
    C --> E[结束]
    D --> E
```

### 节点形状

| 语法 | 形状 |
|------|------|
| `[文本]` | 矩形 |
| `(文本)` | 圆角矩形 |
| `{文本}` | 菱形(判断) |
| `((文本))` | 圆形|
| `[[文本]]` | 子程序 |

### 方向

- `TD` / `TB`: 从上到下
- `LR`: 从左到右
- `BT`: 从下到上
- `RL`: 从右到左

---

## 2. 时序图 (Sequence Diagram)

```mermaid
sequenceDiagram
    participant U as 用户
    participant A as API
    participant D as 数据库
    
    U->>A: 发送请求
    A->>D: 查询数据
    D-->>A: 返回结果
    A-->>U: 响应数据
```

### 箭头类型

| 语法 | 说明 |
|------|------|
| `->` | 实线无箭头 |
| `->>` | 实线有箭头 |
| `-->` | 虚线无箭头 |
| `-->>` | 虚线有箭头 |

---

## 3. 类图 (Class Diagram)

```mermaid
classDiagram
    class User {
        +String name
        +String email
        +login()
        +logout()
    }
    class Order {
        +int id
        +Date date
        +calculate()
    }
    User "1" --> "*" Order : places
```

---

## 4. ER图 (Entity Relationship)

```mermaid
erDiagram
    USER ||--o{ ORDER : places
    ORDER ||--|{ LINE_ITEM : contains
    PRODUCT ||--o{ LINE_ITEM : includes
```

### 关系符号

| 符号 | 含义 |
|------|------|
| `||` | 一个|
| `o{` | 零或多个 |
| `|{` | 一个或多个 |

---

## 5. 甘特图 (Gantt)

```mermaid
gantt
    title 项目计划
    dateFormat YYYY-MM-DD
    section 设计
    需求分析    :a1, 2024-01-01, 7d
    UI设计      :a2, after a1, 5d
    section 开发
    后端开发    :b1, after a2, 14d
    前端开发    :b2, after a2, 14d
```

---

## 最佳实践

### ✅ DO

- 保持图表简洁清晰
- 使用有意义的节点名称
- 添加适当的注释
- 选择合适的图表类型

### ❌ DON'T

- 不要在一个图中放太多元素
- 不要使用过长的标签文本
- 不要忽略图表方向的选择

## 与其他技能集成

- **@software-architecture**: 架构图
- **@doc-generator**: 文档配图
- **@api-design**: API 流程图

---

> 💡 **提示**: Mermaid 图表可直接嵌入 Markdown，GitHub/GitLab 原生支持渲染。