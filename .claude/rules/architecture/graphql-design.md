---
name: graphql-design
description: GraphQL API 设计指南。当用户需要设计 GraphQL Schema、编写 Query/Mutation/Subscription、实现 Resolver 或使用 Apollo/Relay 等工具时使用此技能。
triggers:
  - graphql
  - schema设计
  - query
  - mutation
  - subscription
  - resolver
  - dataloader
  - apollo
  - relay
  - urql
---

# GraphQL API 设计指南

> 🔮 GraphQL Schema设计与实现最佳实践

## 核心原则

### 1. Schema 设计原则

- **Schema First**: 先设计 Schema，再实现 Resolver
- **单一职责**: 每个类型只负责一个领域
- **命名一致**: 使用清晰、一致的命名约定
- **文档完善**: 为所有字段添加描述

### 2. 命名约定

```graphql
# 类型: PascalCase
type User { ... }

# 字段: camelCase
type User {
  firstName: String
  lastName: String
}

# 枚举值: SCREAMING_SNAKE_CASE
enum UserStatus {
  ACTIVE
  INACTIVE
  SUSPENDED
}

# Mutation: 动词开头
type Mutation {
  createUser(input: CreateUserInput!): User!
  updateUser(id: ID!, input: UpdateUserInput!): User!
  deleteUser(id: ID!): Boolean!
}
```

## Schema 模板

### 基础类型定义

```graphql
"""
用户实体
"""
type User {
  "唯一标识符"
  id: ID!
  "用户名"
  username: String!
  "邮箱地址"
  email: String!
  "创建时间"
  createdAt: DateTime!
  "用户发布的文章"
  posts(first: Int, after: String): PostConnection!
}

"""
文章实体
"""
type Post {
  id: ID!
  title: String!
  content: String!
  author: User!
  createdAt: DateTime!
}
```

### 分页设计 (Relay规范)

```graphql
type PostConnection {
  edges: [PostEdge!]!
  pageInfo: PageInfo!
  totalCount: Int!
}

type PostEdge {
  node: Post!
  cursor: String!
}

type PageInfo {
  hasNextPage: Boolean!
  hasPreviousPage: Boolean!
  startCursor: String
  endCursor: String
}
```

### Input 类型

```graphql
input CreateUserInput {
  username: String!
  email: String!
  password: String!
}

input UpdateUserInput {
  username: String
  email: String
}

input UserFilter {
  status: UserStatus
  createdAfter: DateTime
  search: String
}
```

### 错误处理

```graphql
union CreateUserResult = User | ValidationError | ConflictError

type ValidationError {
  field: String!
  message: String!
}

type ConflictError {
  message: String!
  conflictingField: String!
}
```

## Resolver 最佳实践

### DataLoader 防止N+1

```typescript
// dataLoaders.ts
import DataLoader from 'dataloader';

export const createLoaders = () => ({
  userLoader: new DataLoader<string, User>(async (ids) => {
    const users = await db.user.findMany({
      where: { id: { in: [...ids] } }
    });
    const userMap = new Map(users.map(u => [u.id, u]));
    return ids.map(id => userMap.get(id)!);
  }),
});

// resolver
const resolvers = {
  Post: {
    author: (post, _, { loaders }) => 
      loaders.userLoader.load(post.authorId),
  },
};
```

### 权限控制

```typescript
const resolvers = {
  Mutation: {
    deleteUser: async (_, { id }, context) => {
      // 检查认证
      if (!context.user) {
        throw new AuthenticationError('Must be logged in');
      }
      // 检查授权
      if (context.user.role !== 'ADMIN') {
        throw new ForbiddenError('Admin access required');
      }
      return db.user.delete({ where: { id } });
    },
  },
};
```

## 性能优化

### 查询复杂度限制

```typescript
import { createComplexityLimitRule } from 'graphql-validation-complexity';

const complexityLimitRule = createComplexityLimitRule(1000, {
  scalarCost: 1,
  objectCost: 10,
  listFactor: 10,
});
```

### 查询深度限制

```typescript
import depthLimit from 'graphql-depth-limit';

const server = new ApolloServer({
  validationRules: [depthLimit(5)],
});
```

## 最佳实践检查清单

- [ ] 所有类型和字段都有描述文档
- [ ] 使用 Input 类型封装 Mutation 参数
- [ ] 实现分页查询 (Relay Cursor)
- [ ] 使用 DataLoader 解决 N+1 问题
- [ ] 配置查询复杂度和深度限制
- [ ] 实现统一的错误处理
- [ ] 添加认证和授权中间件