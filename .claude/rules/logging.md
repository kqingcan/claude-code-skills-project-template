---
name: logging
description: 日志记录规范技能。用于指导日志级别使用、日志格式规范、结构化日志和日志监控。当用户需要设计日志系统、规范日志输出或排查问题时使用此技能。
triggers:
  - 日志
  - logging
  - log
  - 日志记录
  - 监控
---

# 日志记录规范技能

## 日志级别

| 级别 | 用途 | 示例 |
|------|------|------|
| ERROR | 错误，需要立即关注 | 数据库连接失败 |
| WARN | 警告，潜在问题 | 接口响应慢 |
| INFO | 重要业务事件 | 用户登录成功 |
| DEBUG | 调试信息 | 函数参数值 |

## 结构化日志

```typescript
//✅ 推荐：结构化日志
logger.info('Order created', {
  orderId: order.id,
  userId: user.id,
  amount: order.total,
  timestamp: new Date().toISOString()
});

// ❌ 避免：字符串拼接
logger.info(`Order ${orderId} created by user ${userId}`);
```

## 日志格式

```json
{
  "level": "info",
  "message": "Order created",
  "timestamp": "2024-01-15T10:30:00Z",
  "service": "order-service",
  "traceId": "abc-123",
  "data": {
    "orderId": "12345",
    "userId": "user-001"
  }
}
```

## 最佳实践

### ✅ DO

- 使用结构化日志
- 包含请求追踪ID
- 脱敏敏感信息
- 设置日志轮转

### ❌ DON'T

- 不要记录密码/Token
- 不要在循环中大量打日志
- 不要使用 console.log (生产环境)

## 与其他技能集成

- **@error-handling**: 错误日志记录
- **@security-audit**: 日志安全审查

---

> 💡 **提示**: 好的日志应该能让你在不看代码的情况下理解系统行为。