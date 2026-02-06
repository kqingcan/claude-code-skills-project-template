---
name: docker-guide
description: Docker 容器化最佳实践。当用户需要构建 Docker 镜像、编写 Dockerfile、配置 docker-compose、优化镜像大小或进行容器编排时使用此技能。
triggers:
  - docker
  - dockerfile
  - 容器
  - container
  - 镜像
  - image
  - docker-compose
  - 容器化
  - 多阶段构建
---

# Docker 容器化最佳实践

> 🐳 Docker镜像构建与容器编排指南

## 核心原则

### 1. 镜像构建原则

- **最小化镜像**: 使用 Alpine或 Distroless 基础镜像
- **多阶段构建**: 分离构建环境和运行环境
- **层缓存优化**: 将不常变化的指令放在前面
- **单一职责**: 每个容器只运行一个进程

### 2. 安全原则

- 不使用 root 用户运行应用
- 不在镜像中存储敏感信息
- 定期更新基础镜像
-扫描镜像漏洞

## Dockerfile 模板

### Node.js 应用

```dockerfile
# 构建阶段
FROM node:20-alpine AS builder
WORKDIR /app

# 先复制依赖文件（利用缓存）
COPY package*.json ./
RUN npm ci --only=production

# 复制源码并构建
COPY . .
RUN npm run build

# 运行阶段
FROM node:20-alpine AS runner
WORKDIR /app

# 创建非root 用户
RUN addgroup --system --gid 1001 nodejs \
    && adduser --system --uid 1001 appuser

# 复制构建产物
COPY --from=builder --chown=appuser:nodejs /app/dist ./dist
COPY --from=builder --chown=appuser:nodejs /app/node_modules ./node_modules

USER appuser
EXPOSE 3000

CMD ["node", "dist/main.js"]
```

### Python 应用

```dockerfile
FROM python:3.12-slim AS builder
WORKDIR /app

RUN pip install --no-cache-dir poetry
COPY pyproject.toml poetry.lock ./
RUN poetry export -f requirements.txt -o requirements.txt

FROM python:3.12-slim AS runner
WORKDIR /app

RUN useradd --create-home --shell /bin/bash appuser
COPY --from=builder /app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=appuser:appuser . .
USER appuser

EXPOSE 8000
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0"]
```

## Docker Compose 模板

```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - DATABASE_URL=postgres://user:pass@db:5432/app
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:3000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  db:
    image: postgres:16-alpine
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
      POSTGRES_DB: app
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d app"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes

volumes:
  postgres_data:
  redis_data:
```

## 最佳实践检查清单

### 镜像优化
- [ ] 使用多阶段构建
- [ ] 选择合适的基础镜像
- [ ] 合并RUN 指令减少层数
- [ ] 使用 .dockerignore 排除无关文件
- [ ] 固定依赖版本

### 安全加固
- [ ] 使用非 root 用户
- [ ] 不暴露不必要的端口
- [ ] 使用 secrets 管理敏感信息
- [ ] 定期扫描镜像漏洞

### 运维友好
- [ ] 配置健康检查
- [ ] 设置资源限制
- [ ] 配置日志驱动
- [ ] 使用命名卷持久化数据

## .dockerignore 示例

```
node_modules
npm-debug.log
dist
.git
.gitignore
.env*
*.md
Dockerfile*
docker-compose*
.dockerignore
coverage
.nyc_output
```
