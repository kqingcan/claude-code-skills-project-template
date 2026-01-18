---
name: error-patterns
description: 核心错误处理模式。此规则始终生效，定义项目的错误处理标准。
alwaysApply: true
---

# 错误处理模式

> 🎯 核心错误处理规范 - 始终生效

## 核心原则

### 永不静默失败

```typescript
// ✅ 正确：显式处理
try {
  const data = await fetchData();
  return { success: true, data };
} catch (error) {
  logger.error('Fetch failed', { error });
  return { success: false, error:'FETCH_FAILED' };
}

// ❌ 禁止：静默失败
const data = await fetchData().catch(() => null);
```

## Result 模式

```typescript
type Result<T, E = Error> = 
  | { success: true; data: T }
  | { success: false; error: E };

async function fetchUser(id: string): Promise<Result<User>> {
  try {
    const user = await db.users.findById(id);
    if (!user) {
      return { success: false, error: new Error('NOT_FOUND') };
    }
    return { success: true, data: user };
  } catch (error) {
    return { success: false, error };
  }
}
```

## 错误分类

| 类型 | 处理方式 |
|------|----------|
| 可恢复 | 重试/提示用户 |
| 不可恢复 | 记录并终止 |
| 业务错误 | 返回友好提示 |

## 日志规范

```typescript
// 开发者日志：包含上下文
logger.error('Operation failed', {
  operation: 'createOrder',
  userId: user.id,
  error: error.message,
});

// 用户提示：友好简洁
const ERROR_MESSAGES = {
  NETWORK_ERROR: '网络连接失败，请重试',
  AUTH_FAILED: '登录已过期，请重新登录',
};
```

## 快速检查清单

- [ ] 无空catch 块
- [ ] 无静默失败
- [ ] 错误有上下文信息
- [ ] 用户提示友好
- [ ] 敏感信息不暴露

> 📚 详细指南：`@.claude/rules/error-handling.md`
