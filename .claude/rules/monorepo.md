# Monorepo 管理指南

>📦 Monorepo 架构设计与工具链最佳实践

## 触发条件

当用户提到以下内容时激活此技能：
- Monorepo、单仓库、多包管理
- Turborepo、Nx、Lerna、pnpm workspace
- 包依赖管理、工作空间配置

## 核心概念

### Monorepo 优势

- **代码共享**: 跨项目复用代码
- **原子提交**: 相关变更一次提交
- **统一工具链**: 一致的开发体验
- **依赖管理**: 统一版本控制

### 目录结构

```
monorepo/
├── apps/                # 应用程序
│   ├── web/
│   ├── mobile/
│   └── api/
├── packages/             # 共享包
│   ├── ui/
│   ├── utils/
│   └── config/
├── package.json          # 根配置
├── turbo.json            # Turborepo 配置
└── pnpm-workspace.yaml   #工作空间定义
```

## 工具配置

### pnpm Workspace

```yaml
# pnpm-workspace.yaml
packages:
  - 'apps/*'
  - 'packages/*'
```

### Turborepo 配置

```json
{
  "$schema": "https://turbo.build/schema.json",
  "pipeline": {
    "build": {
      "dependsOn": ["^build"],
      "outputs": ["dist/**"]
    },
    "test": {
      "dependsOn": ["build"]
    },
    "lint": {},
    "dev": {
      "cache": false,
      "persistent": true
    }
  }
}
```

###根package.json

```json
{
  "name": "monorepo",
  "private": true,
  "scripts": {
    "build": "turbo run build",
    "dev": "turbo run dev",
    "test": "turbo run test",
    "lint": "turbo run lint"
  },
  "devDependencies": {
    "turbo": "^2.0.0"
  }
}
```

## 常用命令

```bash
# 安装依赖
pnpm install

# 运行所有包的构建
pnpm build

# 只运行特定包
pnpm --filter @repo/web dev

# 添加依赖到特定包
pnpm --filter @repo/ui add react

# 添加内部包依赖
pnpm --filter @repo/web add @repo/ui --workspace
```

## 最佳实践

- 使用统一的 TypeScript 配置
- 共享 ESLint 和 Prettier 配置
- 利用缓存加速构建
- 合理划分包的边界