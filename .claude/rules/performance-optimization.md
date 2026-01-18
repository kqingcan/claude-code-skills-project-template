---
name: performance-optimization
description: 性能优化技能。用于前端性能优化、后端性能调优、数据库查询优化和系统性能分析。当用户需要提升应用性能、分析性能瓶颈或优化资源使用时使用此技能。
triggers:
  - 性能优化
  - performance
  - 优化
  - 加速
  - 缓存
  - 慢查询
---

# 性能优化技能

## 核心原则

### 优化三步法

```
1. 测量 → 找到瓶颈
2. 优化 → 针对性改进
3. 验证 → 确认效果
```

## 前端性能优化

### 加载性能

| 优化项 | 方法 |
|--------|------|
| 代码分割 | 动态 import、路由懒加载 |
| 资源压缩 | Gzip、图片压缩、Tree Shaking |
| 缓存策略 | Service Worker、HTTP缓存 |
| CDN | 静态资源分发 |

### 运行时性能

```typescript
// ✅ 虚拟列表
<VirtualList items={largeArray} />

// ✅ 防抖节流
const handleSearch = debounce(search, 300);

// ✅ 避免不必要渲染
const MemoComponent = React.memo(Component);
```

## 后端性能优化

### 数据库优化

```sql
-- 添加索引
CREATE INDEX idx_user_email ON users(email);

-- 避免 SELECT *
SELECT id, name FROM users WHERE status = 'active';

-- 分页查询
SELECT * FROM orders LIMIT 20 OFFSET 0;
```

### 缓存策略

| 层级 | 工具 | 场景 |
|------|------|------|
| 应用缓存 | Redis | 热点数据 |
| 查询缓存 | 数据库 | 重复查询 |
| HTTP 缓存 | CDN | 静态资源 |

## 性能指标

### 前端核心指标

| 指标 | 目标 | 说明 |
|------|------|------|
| LCP | < 2.5s | 最大内容绘制 |
| FID | < 100ms | 首次输入延迟 |
| CLS | < 0.1 | 累积布局偏移 |

### 后端指标

| 指标 | 目标 |
|------|------|
| 响应时间 | P99 < 200ms |
| 吞吐量 | 根据业务定|
| 错误率 | < 0.1% |

## 最佳实践

### ✅ DO

- 先测量再优化
- 关注核心路径
- 使用性能监控工具
- 设置性能预算

### ❌ DON'T

- 不要过早优化
- 不要凭感觉优化
- 不要忽略移动端

## 与其他技能集成

- **@postgres**: 数据库性能优化
- **@test-writer**: 性能测试
- **@software-architecture**: 架构层面优化

---

> 💡 **提示**: 性能优化要有数据支撑，避免盲目优化。