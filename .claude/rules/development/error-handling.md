---
name: error-handling
description: 错误处理实现技能（扩展版）。提供具体的错误处理代码模式和实现示例。与`@core/error-patterns`（核心规则，始终生效）配合使用，本技能提供更详细的实现指导。
triggers:
  - 错误处理
  - 异常处理
  - error handling
  - try catch
  - 错误边界
  - error boundary- result模式
  - 错误提示
---

# 错误处理最佳实践

>📌 **与核心规则的关系**: `@core/error-patterns` 定义错误处理的核心原则（始终生效），本技能提供具体实现模式和代码示例。

## 核心原则

### 1. 永不静默失败

```typescript
// ❌ 错误：静默失败
const data = await fetchData().catch(() => null);

// ✅ 正确：显式处理
try {
  const data = await fetchData();
  return { success: true, data };
} catch (error) {
  logger.error('Failed to fetch data', { error });
  return { success: false, error:'FETCH_FAILED' };
}
```

### 2. 错误分类

| 类型 | 说明 | 处理方式 |
|------|------|----------|
| 可恢复错误 | 网络超时、输入验证 | 重试/提示用户 |
| 不可恢复错误 | 系统崩溃、配置错误 | 记录并终止 |
| 业务错误 | 权限不足、资源不存在 | 返回友好提示 |

## 错误处理模式

### Result 模式

```typescript
type Result<T, E = Error> = 
  | { success: true; data: T }
  | { success: false; error: E };

async function fetchUser(id: string): Promise<Result<User>> {
  try {
    const user = await db.users.findById(id);
    if (!user) {
      return { success: false, error: new Error('USER_NOT_FOUND') };
    }
    return { success: true, data: user };
  } catch (error) {
    return { success: false, error };
  }
}
```

### 错误边界 (React)

```tsx
class ErrorBoundary extends React.Component {
  state = { hasError: false };

  static getDerivedStateFromError(error) {
    return { hasError: true };
  }

  componentDidCatch(error, errorInfo) {
    logger.error('React Error', { error, errorInfo });
  }

  render() {
    if (this.state.hasError) {
      return <ErrorFallback />;
    }
    return this.props.children;
  }
}
```

## 错误信息规范

### 用户友好提示

```typescript
const ERROR_MESSAGES = {
  NETWORK_ERROR: '网络连接失败，请检查网络后重试',
  AUTH_FAILED: '登录已过期，请重新登录',
  NOT_FOUND: '请求的资源不存在',
  SERVER_ERROR: '服务器繁忙，请稍后重试',
};
```

### 开发者日志

```typescript
logger.error('Operation failed', {
  operation: 'createOrder',
  userId: user.id,
  error: error.message,
  stack: error.stack,
  timestamp: new Date().toISOString(),
});
```

## 最佳实践

### ✅ DO

- 使用自定义错误类
- 提供上下文信息
- 区分用户提示和日志
- 实现全局错误处理
- 设置错误监控告警

### ❌ DON'T

- 不要暴露敏感信息给用户
- 不要忽略 Promise rejection
- 不要使用空catch 块
- 不要在循环中重复记录相同错误

## 与其他技能集成

- **@core/error-patterns**: 核心错误处理规则（始终生效）
- **@test-writer**: 错误场景测试
- **@security-audit**: 错误信息安全审查
- **@logging**: 日志记录规范
- **@systematic-debugging**: 错误诊断和根因分析

---

>💡 **提示**: 好的错误处理应该让开发者快速定位问题，让用户知道如何解决。