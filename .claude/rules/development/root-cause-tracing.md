---
name: root-cause-tracing
description: 根因追踪技能。当错误发生在执行深处、需要向后追踪找到原始触发点时使用此技能。通过系统化的回溯方法定位问题源头。
---

# 根因追踪 (Root Cause Tracing)

## 概述

当错误发生在调用栈深处时，使用此技能向后追踪找到原始触发点。

> **核心原则**: 在症状处修复是临时方案，在源头修复才是永久解决

## 适用场景

- 错误发生在深层调用栈
- 坏数据在多层传递后才暴露
- 需要找到问题的真正源头
- 症状和原因不在同一位置

## 追踪流程

### 1. 识别症状位置

```
错误发生在: src/services/payment.ts:145
错误信息: "Cannot read property 'amount' of undefined"
```

### 2. 向后追踪

```
追踪路径:
payment.ts:145 ← order.ts:89 ← cart.ts:56 ← api.ts:23↑↑            ↑           症状位置      传递层传递层      源头?
```

### 3. 在每层检查

对于每一层，问：
- 这层接收到什么数据？
- 这层应该接收什么数据？
- 数据在这层是否被修改？
- 坏数据是从上层传入还是在这层产生？

### 4. 定位源头

```
发现: api.ts:23 返回了 null而非预期的对象
原因: API 响应处理没有检查空值
源头: api.ts:23
```

## 追踪模板

```markdown
## 根因追踪报告

### 症状
- 位置: [文件:行号]
- 错误: [错误信息]
- 表现: [具体表现]

### 追踪路径
1. [文件:行号] - [这层做什么]
2. [文件:行号] - [这层做什么]
3. [文件:行号] - [这层做什么]

### 每层分析
#### 层 1: [文件名]
- 接收: [什么数据]
- 期望: [应该是什么]
- 状态: ✓ 正常 / ✗ 异常

### 根本原因
- 源头位置: [文件:行号]
- 原因: [为什么产生坏数据]
- 修复: [应该如何修复]
```

## 追踪技巧

### 添加诊断日志

```typescript
// 在每层添加临时日志
console.log('[payment.ts:145] order:', JSON.stringify(order));
console.log('[order.ts:89] cart:', JSON.stringify(cart));
console.log('[cart.ts:56] items:', JSON.stringify(items));
console.log('[api.ts:23] response:', JSON.stringify(response));
```

### 使用断点

```
1. 在症状位置设置断点
2. 检查调用栈
3. 逐层向上检查变量值
4. 找到第一个出现坏数据的位置
```

### 二分法定位

```
1. 在调用链中间位置检查
2. 如果数据正常 → 问题在后半段
3. 如果数据异常 → 问题在前半段
4. 重复直到定位
```

## 常见根因类型

| 类型 | 示例 | 修复位置 |
|------|------|----------|
| 空值未处理 | API 返回 null | 数据源层 |
| 类型错误 | 字符串当数字用 | 类型转换层 |
| 异步问题 | 数据未加载完| 异步调用层 |
| 状态不一致 | 缓存过期 | 状态管理层 |
| 边界条件 | 空数组/空对象 | 输入验证层 |

## 修复原则

### 在源头修复

```typescript
// ✅ 在源头修复
async function fetchOrder(id: string) {
  const response = await api.get(`/orders/${id}`);
  if (!response.data) {
    throw new Error(`Order ${id} not found`);
  }
  return response.data;
}

// ❌ 在症状处修复
function processPayment(order) {
  if (!order?.amount) {  // 这只是掩盖问题
    return;
  }
  // ...
}
```

### 添加防御层

在源头修复后，可以在关键层添加防御性检查：

```typescript
// 源头:确保返回有效数据
// 中间层: 验证接收的数据
// 症状层: 优雅处理异常情况
```

## 与其他技能集成

- **配合**: `@.claude/rules/systematic-debugging.md` - 系统化调试
- **配合**: `@.claude/rules/tdd-workflow.md` - 写测试验证修复
- **配合**: `@.claude/rules/verification-completion.md` - 验证修复有效