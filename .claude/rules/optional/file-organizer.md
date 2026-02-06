---
name: file-organizer
description: 文件组织技能。当用户需要整理文件和文件夹、检测重复文件、优化目录结构、或建立文件命名规范时使用此技能。通过理解上下文智能组织文件。
---

# 文件组织 (File Organizer)

## 概述

智能组织文件和文件夹，通过理解上下文、检测重复、建议更好的组织结构。

## 适用场景

- 整理混乱的项目目录
- 检测和处理重复文件
- 建立文件命名规范
- 优化目录结构
- 归档旧文件

## 组织原则

### 1. 按功能组织

```
project/
├── src/
│   ├── features/      # 按功能模块
│   ├── shared/        # 共享代码
│   └── utils/         # 工具函数
├── tests/             # 测试文件
├── docs/              # 文档
└── scripts/           # 脚本
```

### 2. 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 文件夹 | kebab-case | `user-management/` |
| 组件文件 | PascalCase | `UserProfile.tsx` |
| 工具文件 | camelCase | `formatDate.ts` |
| 常量文件 | UPPER_SNAKE | `API_ENDPOINTS.ts` |
| 测试文件 | 原名.test | `UserProfile.test.tsx` |

### 3. 文件位置规则

```
组件→ src/components/
页面 → src/pages/
API → src/api/
类型 → src/types/
工具 → src/utils/
常量 → src/constants/
钩子 → src/hooks/
```

## 重复检测

### 检测方法

```bash
# 按内容哈希检测
find . -type f -exec md5sum {} \; | sort | uniq -d -w32

# 按文件名检测
find . -type f -name "*.ts" | xargs basename -a | sort | uniq -d
```

### 处理策略

| 情况 | 处理 |
|------|------|
| 完全相同 | 保留一个，删除其他 |
| 相似内容 | 合并为共享模块 |
| 同名不同内容 | 重命名区分 |

## 目录结构模板

### 前端项目

```
src/
├── assets/          # 静态资源
├── components/      # 可复用组件
│   ├── common/      # 通用组件
│   └── layout/      # 布局组件
├── features/        # 功能模块
├── hooks/           # 自定义钩子
├── pages/           # 页面组件
├── services/        # API 服务
├── stores/          # 状态管理
├── styles/          # 全局样式
├── types/           # 类型定义
└── utils/           # 工具函数
```

### 后端项目

```
src/
├── config/          # 配置
├── controllers/     # 控制器
├── middleware/      # 中间件
├── models/          # 数据模型
├── routes/          # 路由
├── services/        # 业务逻辑
├── utils/           # 工具函数
└── validators/      # 验证器
```

## 整理工作流

### 1. 分析现状

```bash
# 统计文件类型
find . -type f | sed 's/.*\.//' | sort | uniq -c | sort -rn

# 查看目录大小
du -sh */ | sort -rh

# 找到大文件
find . -type f -size +10M
```

### 2. 制定计划

```markdown
## 整理计划

### 需要移动的文件
- [ ] `old-utils.js` → `src/utils/legacy/`
- [ ] `temp-*.ts` → 删除

### 需要重命名的文件
- [ ] `util.ts` → `stringUtils.ts`

### 需要创建的目录
- [ ] `src/features/`
- [ ] `src/shared/`
```

### 3. 执行整理

```bash
# 创建目录结构
mkdir -p src/{features,shared,utils}

# 移动文件
mv old-file.ts src/legacy/

# 批量重命名
for f in *.js; do mv "$f" "${f%.js}.ts"; done
```

### 4. 验证结果

- [ ] 所有导入路径更新
- [ ] 测试通过
- [ ] 构建成功
- [ ] 无孤立文件

## 最佳实践

### ✅ DO

- 保持目录层级扁平（最多3-4层）
- 相关文件放在一起
- 使用一致的命名规范
- 定期清理未使用文件

### ❌ DON'T

- 创建过深的嵌套
- 混合不同类型文件
- 使用模糊的文件名
- 保留"临时"文件太久

## 自动化脚本

```bash
#!/bin/bash
# organize.sh - 自动整理脚本

# 移动测试文件
find src -name "*.test.ts" -exec mv {} tests/ \;

# 删除空目录
find . -type d -empty -delete

# 格式化文件名
for f in *\ *; do mv "$f" "${f// /-}"; done