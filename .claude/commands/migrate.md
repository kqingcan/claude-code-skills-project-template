---
name: migrate
description: 数据库迁移操作和管理
arguments:
  - name: action
    description: 迁移操作 (status/up/down/create/reset)
    required: true
  - name: name
    description: 迁移名称 (仅 create 时需要)
    required: false
---

# 数据库迁移

执行数据库迁移操作：`$ARGUMENTS.action`

## 执行步骤

### 1. 检查迁移状态

```bash
# Prisma
npx prisma migrate status

# Drizzle
npx drizzle-kit status

# Knex
npx knex migrate:status
```

### 2. 执行迁移

根据 action 参数执行对应操作：

#### status - 查看状态
-显示已执行的迁移
- 显示待执行的迁移
- 检查数据库连接

#### up - 执行迁移
```bash
npx prisma migrate deploy
```
- [ ] 备份数据库
- [ ] 执行迁移
- [ ] 验证数据完整性

#### down - 回滚迁移
```bash
npx prisma migrate reset --skip-seed
```
- [ ] 确认回滚范围
- [ ] 执行回滚
- [ ] 检查数据状态

#### create - 创建迁移
```bash
npx prisma migrate dev --name $ARGUMENTS.name
```
- [ ] 修改 Schema
- [ ] 生成迁移文件
- [ ] 审查SQL 语句

#### reset - 重置数据库
```bash
npx prisma migrate reset
```
-⚠️ 仅限开发环境
- [ ] 确认环境
- [ ] 删除所有数据
- [ ] 重新执行迁移

## 安全检查

- [ ] 确认当前环境 (dev/staging/prod)
- [ ] 生产环境需要备份
- [ ] 大表迁移需要维护窗口

## 最佳实践

-小步迁移，频繁发布
- 迁移脚本必须可回滚
- 生产环境先在staging 验证