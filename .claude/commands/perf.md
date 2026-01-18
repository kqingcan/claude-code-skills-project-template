---
name: perf
description: 性能分析和优化建议
arguments:
  - name: target
    description: 分析目标 (bundle/runtime/lighthouse)
    required: false
    default: all
---

# 性能分析

对项目进行性能分析，目标：`$ARGUMENTS.target`

## 执行步骤

### 1. 构建产物分析

```bash
# 分析 bundle 大小
npx webpack-bundle-analyzer dist/stats.json

# Vite 项目
npx vite-bundle-visualizer
```

检查项：
- [ ] 总bundle 大小 < 200KB (gzip)
- [ ] 无重复依赖打包
- [ ] 代码分割合理

### 2. Lighthouse 审计

```bash
npx lighthouse https://your-site.com --output html
```

核心指标 (Core Web Vitals)：
- [ ] LCP < 2.5s (最大内容绘制)
- [ ] FID < 100ms (首次输入延迟)
- [ ] CLS < 0.1 (累积布局偏移)

### 3. 运行时性能

- [ ] 无内存泄漏
- [ ] 无不必要的重渲染
- [ ] API 响应时间 < 200ms

### 4. 优化建议

常见优化手段：
- 图片懒加载
- 代码分割
- 缓存策略
- CDN 加速
- 压缩资源

## 输出报告

- Bundle 分析图
- Lighthouse 评分
- 优化建议清单