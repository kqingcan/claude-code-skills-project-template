---
name: postgres
description: PostgreSQL 数据库查询技能。用于执行安全的只读 SQL 查询、数据分析、性能优化和数据库管理。当用户需要查询数据库、分析数据、优化查询性能或进行数据库操作时使用此技能。
triggers:
  - postgres
  - postgresql
  - 数据库
  - sql
  - 查询
  - database
---

# PostgreSQL 数据库技能

## 概述

本技能提供安全的PostgreSQL 数据库操作能力，包括查询执行、数据分析、性能优化和数据库管理。

## 安全原则

###🔒 核心安全规则

1. **只读优先**: 默认执行只读查询
2. **参数化查询**: 防止 SQL 注入
3. **权限最小化**: 仅请求必要权限
4. **敏感数据保护**: 脱敏处理敏感字段

### ⚠️ 禁止操作

- ❌ 未经确认的 DELETE/DROP 操作
- ❌ 直接拼接用户输入到SQL
- ❌ 暴露数据库连接凭证
- ❌ 查询敏感个人信息

## 查询模式

### 1. 安全查询模板

```sql
-- ✅ 参数化查询
SELECT * FROM users WHERE id = $1;

-- ✅ 限制返回行数
SELECT * FROM orders LIMIT 100;

-- ✅ 只选择需要的列
SELECT id, name, email FROM users;
```

### 2. 常用查询模式

#### 分页查询
```sql
SELECT * FROM table_name
ORDER BY created_at DESC
LIMIT $1 OFFSET $2;
```

#### 聚合统计
```sql
SELECT DATE_TRUNC('day', created_at) as date,
  COUNT(*) as count
FROM orders
GROUP BY DATE_TRUNC('day', created_at)
ORDER BY date DESC;
```

#### 关联查询
```sql
SELECT 
  u.name,
  COUNT(o.id) as order_count
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.name;
```

## 性能优化

### 查询分析

```sql
-- 执行计划分析
EXPLAIN ANALYZE SELECT * FROM users WHERE email = 'test@example.com';

-- 查看索引使用情况
SELECT
  schemaname,
  tablename,
  indexname,
  idx_scan,
  idx_tup_read
FROM pg_stat_user_indexes;
```

### 索引建议

| 场景 | 索引类型 | 示例 |
|------|----------|------|
| 等值查询 | B-tree | `CREATE INDEX idx_email ON users(email);` |
| 范围查询 | B-tree | `CREATE INDEX idx_date ON orders(created_at);` |
| 全文搜索 | GIN | `CREATE INDEX idx_search ON posts USING GIN(to_tsvector('english', content));` |
| JSON 字段 | GIN | `CREATE INDEX idx_data ON events USING GIN(data);` |

###慢查询诊断

```sql
-- 查找慢查询
SELECT 
  query,
  calls,
  mean_time,
  total_time
FROM pg_stat_statements
ORDER BY mean_time DESC
LIMIT 10;
```

## 数据库管理

### 表结构查看

```sql
-- 查看表结构
\d table_name

-- 查看所有表
SELECT table_name 
FROM information_schema.tables 
WHERE table_schema = 'public';

-- 查看列信息
SELECT column_name, data_type, is_nullable
FROM information_schema.columns
WHERE table_name = 'users';
```

### 数据库统计

```sql
-- 表大小
SELECT 
  relname as table,
  pg_size_pretty(pg_total_relation_size(relid)) as size
FROM pg_catalog.pg_statio_user_tables
ORDER BY pg_total_relation_size(relid) DESC;

-- 连接数
SELECT count(*) FROM pg_stat_activity;
```

## 工作流程

### 查询执行流程

```
1. 理解查询需求
2. 检查安全性（是否只读、是否有注入风险）
3. 编写 SQL 查询
4. 使用 EXPLAIN 分析执行计划
5. 执行查询并返回结果
6. 如需修改数据，请求用户确认
```

### 性能优化流程

```
1. 识别慢查询
2. 分析执行计划
3. 检查索引使用
4. 提出优化建议
5. 验证优化效果
```

## 最佳实践

### ✅ DO

- 使用参数化查询
- 限制返回结果数量
- 只选择需要的列
- 添加适当的索引
- 使用事务保证一致性

### ❌ DON'T

- 不要使用 SELECT *（生产环境）
- 不要在循环中执行查询
- 不要忽略执行计划
- 不要在大表上无索引查询

## 与其他技能集成

- **@api-design**: 数据库驱动的 API 设计
- **@security-audit**: 数据库安全审计
- **@test-writer**: 数据库测试

---

>💡 **提示**: 执行任何修改数据的操作前，请先在测试环境验证。