#================================
# 构建阶段 (Builder)
# ================================
FROM node:20-alpine AS builder

WORKDIR /app

# 安装依赖（利用缓存）
COPY package*.json ./
RUN npm ci

# 复制源码并构建
COPY . .
RUN npm run build

# ================================
# 运行阶段 (Runner)
# ================================
FROM node:20-alpine AS runner

WORKDIR /app

# 创建非root 用户
RUN addgroup --system --gid 1001 nodejs \
    && adduser --system --uid 1001 appuser

# 设置环境变量
ENV NODE_ENV=production
ENV PORT=3000

# 复制构建产物
COPY --from=builder --chown=appuser:nodejs /app/dist ./dist
COPY --from=builder --chown=appuser:nodejs /app/node_modules ./node_modules
COPY --from=builder --chown=appuser:nodejs /app/package.json ./

# 切换到非 root 用户
USER appuser

# 暴露端口
EXPOSE 3000

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \CMD wget --no-verbose --tries=1 --spider http://localhost:3000/health || exit 1

# 启动应用
CMD ["node", "dist/main.js"]
