---
name: coding-standards
description: 核心代码风格标准。此规则始终生效，定义项目的基础编码规范。
alwaysApply: true
---

# 代码风格标准

>🎯 核心编码规范 - 始终生效

## TypeScript 规范

### 类型安全

```typescript
// ✅ 正确：显式类型
function calculateTotal(items: CartItem[]): number {
  return items.reduce((sum, item) => sum + item.price, 0);
}

// ❌ 禁止：any类型
function process(data: any) { ... }  // 禁止
```

### 严格模式要求

- `strict: true` 必须启用
- `noImplicitAny: true`
- `strictNullChecks: true`

## 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 变量/函数 | camelCase | `getUserName`, `isActive` |
| 常量 | UPPER_SNAKE_CASE | `MAX_RETRY_COUNT` |
| 类/接口/类型 | PascalCase | `UserService`, `ApiResponse` |
| 文件 | kebab-case | `user-service.ts` |
| 组件文件 | PascalCase | `UserProfile.tsx` |

## 函数规范

```typescript
// ✅ 好的函数
// - 单一职责
// - 长度 < 50 行
// - 参数 < 4 个
// - 有明确返回类型
async function fetchUserById(id: string): Promise<User | null> {
  const user = await db.users.findUnique({ where: { id } });
  return user;
}

// ❌ 避免
// - 超过 50 行
// - 参数过多
// - 多重职责
functiondoEverything(a, b, c, d, e, f) { ... }
```

## 注释规范

```typescript
// ✅ 解释 WHY，不是 HOW
// 使用指数退避避免服务器过载
const delay = Math.min(1000 * 2 ** attempt, 30000);

// ❌ 无意义的注释
// 设置 delay 变量
const delay = 1000;
```

### JSDoc (公共 API 必须)

```typescript
/**
 * 计算订单总价
 * @param items - 购物车商品列表
 * @param discount - 折扣比例 (0-1)
 * @returns 折后总价
 */
function calculateTotal(items: CartItem[], discount = 0): number {
  // ...
}
```

## 导入顺序

```typescript
// 1. 外部依赖
import React from 'react';
import { useQuery } from '@tanstack/react-query';

// 2. 内部模块 (绝对路径)
import { Button } from '@/components/ui';
import { useAuth } from '@/hooks';

// 3. 相对路径
import { formatDate } from './utils';
import type { Props } from './types';
```

## 快速检查清单

- [ ] 无`any` 类型
- [ ] 函数有返回类型
- [ ] 命名清晰有意义
- [ ] 公共 API 有JSDoc
- [ ] 导入顺序正确