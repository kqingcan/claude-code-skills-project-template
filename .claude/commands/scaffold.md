---
name: scaffold
description: 快速生成项目骨架结构
arguments:
  - name: type
    description: 项目类型 (web/api/cli/fullstack/monorepo)
    required: true
  - name: name
    description: 项目名称
    required: true
---

# 项目骨架生成器

根据用户指定的项目类型`$ARGUMENTS.type` 和名称 `$ARGUMENTS.name`，生成完整的项目骨架。

## 执行步骤

### 1. 确认项目类型

支持的项目类型：
- **web**: React/Vue/Next.js 前端项目
- **api**: Node.js/Express/Fastify 后端 API
- **cli**: 命令行工具项目
- **fullstack**: 全栈项目 (前端 + 后端)
- **monorepo**: Monorepo 多包项目

### 2. 生成目录结构

根据项目类型创建对应的目录和文件：

#### Web项目
```
$ARGUMENTS.name/
├── src/
│   ├── components/
│├── pages/
│   ├── hooks/
│   ├── utils/
│   └── styles/
├── public/
├── tests/
├── package.json
├── tsconfig.json
└── README.md
```

#### API 项目
```
$ARGUMENTS.name/
├── src/
│   ├── controllers/
│   ├── services/
│   ├── models/
│   ├── middlewares/
│   ├── routes/
│   └── utils/
├── tests/
├── package.json
├── tsconfig.json
└── README.md
```

#### Monorepo 项目
```
$ARGUMENTS.name/
├── apps/
│   ├── web/
│   └── api/
├── packages/
│   ├── ui/
│   ├── utils/
│   └── config/
├── package.json
├── turbo.json
├── pnpm-workspace.yaml
└── README.md
```

### 3. 生成配置文件

- `package.json`: 包含基础依赖和脚本
- `tsconfig.json`: TypeScript 配置
- `.gitignore`: Git 忽略规则
- `.env.example`: 环境变量示例
- `README.md`: 项目说明文档

### 4. 初始化 Claude 配置

复制当前模板的 `.claude/` 目录到新项目，包括：
- rules/ 技能文件
- commands/ 命令文件
- settings.json 配置

### 5. 输出结果

完成后显示：
- 创建的文件列表
- 下一步操作指引
- 常用命令提示

## 注意事项

- 不覆盖已存在的文件
- 使用用户偏好的包管理器 (npm/pnpm/yarn)
- 询问是否需要额外功能 (测试框架、CI/CD 等)