# n8n Workflow（n8n 工作流自动化）

> 使用 n8n 构建自动化工作流，连接各种应用和服务。

## 触发条件

当以下情况时激活此技能：
- 需要构建自动化工作流
- 连接多个应用/服务
- 设置定时任务
- 处理 Webhook 事件

## 核心概念

### n8n 架构

```
触发器 → 节点1 → 节点2 → ... → 输出
   ↓
Webhook/定时/手动
```

### 节点类型

| 类型 | 用途 | 示例 |
|------|------|------|
| Trigger | 启动工作流 | Webhook, Schedule, Manual |
| Action | 执行操作 | HTTP Request, Send Email |
| Transform | 数据处理 | Set, Function, IF |
| Integration | 第三方集成 | Slack, GitHub, Google |

## 常用模式

### 1. Webhook 处理

```json
{
  "nodes": [
    {
      "name": "Webhook",
      "type": "n8n-nodes-base.webhook",
      "parameters": {
        "path": "my-webhook",
        "httpMethod": "POST"
      }
    },
    {
      "name": "Process Data",
      "type": "n8n-nodes-base.set",
      "parameters": {
        "values": {
          "string": [
            {
              "name": "processed",
              "value": "={{ $json.body.data }}"
            }
          ]
        }
      }
    }
  ]
}
```

### 2. 定时任务

```json
{
  "name": "Schedule Trigger",
  "type": "n8n-nodes-base.scheduleTrigger",
  "parameters": {
    "rule": {
      "interval": [
        {
          "field": "hours",
          "hoursInterval": 1
        }
      ]
    }
  }
}
```

### 3. 条件分支

```json
{
  "name": "IF",
  "type": "n8n-nodes-base.if",
  "parameters": {
    "conditions": {
      "string": [
        {
          "value1": "={{ $json.status }}",
          "operation": "equals",
          "value2": "success"
        }
      ]
    }
  }
}
```

## 表达式语法

### 数据访问

```javascript
// 当前节点数据
{{ $json.fieldName }}

// 上一节点数据
{{ $node["NodeName"].json.fieldName }}

// 环境变量
{{ $env.API_KEY }}

// 当前时间
{{ $now }}
```

### 常用函数

```javascript
// 字符串处理
{{ $json.name.toUpperCase() }}
{{ $json.text.split(',') }}

// 数组处理
{{ $json.items.length }}
{{ $json.items[0] }}

// 条件判断
{{ $json.value > 10 ? 'high' : 'low' }}
```

## 最佳实践

### ✅ 推荐

- 使用有意义的节点名称
- 添加错误处理节点
- 测试每个节点输出
- 使用环境变量存储密钥
- 添加适当的日志记录

### ❌ 避免

- 硬编码敏感信息
- 忽略错误处理
- 创建过于复杂的单一工作流
- 不测试就部署

## 调试技巧

1. **使用 Execute Node** - 单独测试每个节点
2. **查看输入/输出** - 检查数据流转
3. **添加 Set节点** - 调试中间数据
4. **使用 Error Trigger** - 捕获错误

## 相关技能

- `@webhook` - Webhook 处理
- `@api-design` - API 设计
- `@mcp-builder` - MCP 服务器构建