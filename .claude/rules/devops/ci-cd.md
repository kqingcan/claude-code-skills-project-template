---
name: ci-cd
description: CI/CD 流水线配置指南。当用户需要配置持续集成、持续部署、GitHub Actions、GitLab CI 或其他 CI/CD 工具时使用此技能。
triggers:
  - ci/cd
  - cicd
  - 流水线
  - pipeline
  - github actions
  - gitlab ci
  - jenkins
  - 持续集成
  - 持续部署
  - 自动化部署
  - 自动化测试
  - 构建流程
  - 发布流程
---

# CI/CD 流水线配置指南

> 🚀 持续集成/持续部署最佳实践

## 核心原则

### 1. 流水线设计原则

```yaml
# ✅ 好的流水线特征
- 快速反馈：失败尽早暴露
- 可重复性：相同输入产生相同输出
- 增量构建：只构建变更部分
- 并行执行：独立任务并行运行
- 缓存优化：依赖和构建产物缓存
```

### 2. 阶段划分

```
┌─────────┐   ┌─────────┐   ┌─────────┐   ┌─────────┐┌─────────┐
│  Lint   │ → │  Test   │ → │  Build  │ → │ Deploy  │ → │ Verify  │
│ & Check │   │  Suite  │   │ Package │   │ Release │   │ Smoke│
└─────────┘   └─────────┘   └─────────┘   └─────────┘   └─────────┘
```

## GitHub Actions 模板

### 基础 CI流水线

```yaml
# .github/workflows/ci.yml
name: CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
      
      - name: Install dependencies
        run: npm ci
      
      - name: Run linter
        run: npm run lint
      
      - name: Type check
        run: npm run typecheck

  test:
    runs-on: ubuntu-latest
    needs: lint
    strategy:
      matrix:
        node-version: [18, 20, 22]
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js ${{ matrix.node-version }}
        uses: actions/setup-node@v4
        with:
          node-version: ${{ matrix.node-version }}
          cache: 'npm'
      
      - name: Install dependencies
        run: npm ci
      
      - name: Run tests
        run: npm test -- --coverage
      
      - name: Upload coverage
        uses: codecov/codecov-action@v4
        with:
          token: ${{ secrets.CODECOV_TOKEN }}

  build:
    runs-on: ubuntu-latest
    needs: test
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
      
      - name: Install dependencies
        run: npm ci
      
      - name: Build
        run: npm run build
      
      - name: Upload artifact
        uses: actions/upload-artifact@v4
        with:
          name: build-output
          path: dist/
          retention-days: 7
```

### CD 部署流水线

```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    tags:
      - 'v*'
  workflow_dispatch:
    inputs:
      environment:
        description: 'Deployment environment'
        required: true
        default: 'staging'
        type: choice
        options:
          - staging
          - production

jobs:
  deploy-staging:
    if: github.event.inputs.environment == 'staging' || startsWith(github.ref, 'refs/tags/v')
    runs-on: ubuntu-latest
    environment: staging
    steps:
      - uses: actions/checkout@v4
      
      - name: Deploy to Staging
        run: |
          echo "Deploying to staging..."
          # 添加实际部署命令

  deploy-production:
    if: github.event.inputs.environment == 'production'
    runs-on: ubuntu-latest
    environment: production
    needs: deploy-staging
    steps:
      - uses: actions/checkout@v4
      
      - name: Deploy to Production
        run: |
          echo "Deploying to production..."
          # 添加实际部署命令
```

### Docker 构建流水线

```yaml
# .github/workflows/docker.yml
name: Docker Build

on:
  push:
    branches: [main]tags: ['v*']

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  build-and-push:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3
      
      - name: Login to Container Registry
        uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      
      - name: Extract metadata
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
          tags: |
            type=ref,event=branch
            type=semver,pattern={{version}}
            type=sha,prefix=
      
      - name: Build and push
        uses: docker/build-push-action@v5
        with:
          context: .
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max
```

## GitLab CI 模板

```yaml
# .gitlab-ci.yml
stages:
  - lint
  - test
  - build
  - deploy

variables:
  NODE_VERSION: "20"

.node-cache: &node-cache
  cache:
    key:
      files:
        - package-lock.json
    paths:
      - node_modules/

lint:
  stage: lint
  image: node:${NODE_VERSION}<<: *node-cache
  script:
    - npm ci
    - npm run lint
    - npm run typecheck

test:
  stage: test
  image: node:${NODE_VERSION}
  <<: *node-cache
  script:
    - npm ci
    - npm test -- --coverage
  coverage: '/All files[^|]*\|[^|]*\s+([\d\.]+)/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage/cobertura-coverage.xml

build:
  stage: build
  image: node:${NODE_VERSION}
  <<: *node-cache
  script:
    - npm ci
    - npm run build
  artifacts:
    paths:
      - dist/
    expire_in: 1 week

deploy-staging:
  stage: deploy
  environment:
    name: staging
    url: https://staging.example.com
  script:
    - echo "Deploying to staging..."
  only:
    - develop

deploy-production:
  stage: deploy
  environment:
    name: production
    url: https://example.com
  script:
    - echo "Deploying to production..."
  only:
    - main
  when: manual
```

## 最佳实践检查清单

### 安全性
- [ ] 敏感信息使用 Secrets 管理
- [ ] 最小权限原则配置 Token
- [ ] 依赖扫描 (Dependabot/Snyk)
- [ ] 代码扫描 (CodeQL/SonarQube)
- [ ] 容器镜像扫描

### 性能优化
- [ ] 启用依赖缓存
- [ ] 并行执行独立任务
- [ ] 使用增量构建
- [ ] 合理设置超时时间
- [ ] 使用 self-hosted runner (大型项目)

### 可靠性
- [ ] 设置重试机制
- [ ] 配置失败通知
- [ ] 保留构建产物
- [ ] 环境隔离 (staging/production)
- [ ] 回滚机制

## 常见问题解决

### 缓存失效
```yaml
# 使用文件哈希作为缓存 key
cache:
  key: ${{ runner.os }}-node-${{ hashFiles('**/package-lock.json') }}
```

### 并发控制
```yaml
# 取消旧的运行
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

### 条件执行
```yaml
# 仅在特定文件变更时运行
on:
  push:
    paths:
      - 'src/**'
      - 'package.json'
```

## 输出格式

生成 CI/CD 配置时：
1. 根据项目技术栈选择合适模板
2. 配置必要的环境变量和Secrets
3. 设置合理的触发条件
4. 添加缓存优化
5. 配置通知和报告