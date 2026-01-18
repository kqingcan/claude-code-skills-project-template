---
name: deploy
description: 部署前检查清单和部署流程指引
arguments:
  - name: environment
    description: 部署环境 (staging/production)
    required: true
---

# 部署检查清单

部署到`$ARGUMENTS.environment` 环境前的完整检查流程。

## 执行步骤

### 1. 代码检查

- [ ] 所有测试通过: `npm test`
- [ ] 类型检查通过: `npm run typecheck`
- [ ] Lint 检查通过: `npm run lint`
- [ ] 无未提交的更改: `git status`

### 2. 版本确认

- [ ] 版本号已更新 (package.json)
- [ ] CHANGELOG 已更新
- [ ] Git tag 已创建

### 3. 环境配置

- [ ] 环境变量已配置
- [ ] 数据库迁移已准备
- [ ] 第三方服务 API Key 有效

### 4. 安全检查

- [ ] 无硬编码敏感信息
- [ ] 依赖无已知漏洞: `npm audit`
- [ ] HTTPS 已启用

### 5. 性能检查

- [ ] 构建产物大小合理
- [ ] 静态资源已压缩
- [ ] CDN 配置正确

### 6. 回滚准备

- [ ] 回滚脚本已准备
- [ ] 数据库备份已完成
- [ ] 监控告警已配置

## 部署命令

```bash
# Staging
npm run deploy:staging

# Production (需要确认)
npm run deploy:production
```

## 部署后验证

- [ ] 健康检查通过
- [ ] 核心功能冒烟测试
- [ ] 监控指标正常
- [ ] 日志无异常错误