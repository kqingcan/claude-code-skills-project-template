# 数据库迁移指南

> 🗄️ 数据库 Schema 迁移与版本管理最佳实践

## 触发条件

当用户提到以下内容时激活此技能：
- 数据库迁移、Migration、Schema 变更
- Prisma、Drizzle、Knex、TypeORM
- 数据库版本控制、回滚

## 核心原则

### 1. 迁移原则

- **向前兼容**: 新代码能处理旧数据
- **可回滚**: 每个迁移都有对应的回滚脚本
- **原子性**: 迁移要么全部成功，要么全部失败
- **幂等性**: 重复执行不会产生副作用

### 2. 命名规范

```
migrations/
├── 20240101_000001_create_users_table.sql
├── 20240101_000002_add_email_to_users.sql
└── 20240102_000001_create_posts_table.sql
```

## Prisma 迁移

### 创建迁移

```bash
# 生成迁移文件
npx prisma migrate dev --name add_user_table

# 应用迁移到生产环境
npx prisma migrate deploy

# 重置数据库
npx prisma migrate reset
```

### Schema 示例

```prisma
model User {
  id        String   @id @default(cuid())
  email     String   @unique
  name      String?
  posts     Post[]
  createdAt DateTime @default(now())
  updatedAt DateTime @updatedAt
}
```

## SQL 迁移模板

### 添加列

```sql
-- Up
ALTER TABLE users ADD COLUMN phone VARCHAR(20);

-- Down
ALTER TABLE users DROP COLUMN phone;
```

### 创建索引

```sql
-- Up
CREATE INDEX idx_users_email ON users(email);

-- Down
DROP INDEX idx_users_email;
```

### 数据迁移

```sql
-- Up
UPDATE users SET status = 'active' WHERE status IS NULL;
ALTER TABLE users ALTER COLUMN status SET NOT NULL;

-- Down
ALTER TABLE users ALTER COLUMN status DROP NOT NULL;
```

## 最佳实践

-✅ 小步迁移，频繁发布
- ✅ 先部署代码，再执行迁移
- ✅ 生产环境迁移前先备份
- ✅ 大表迁移使用 pt-online-schema-change
- ✅ 测试环境验证迁移脚本
- ❌ 不要修改已执行的迁移文件