# 缓存策略指南

> ⚡ 缓存设计与实现最佳实践

## 触发条件

当用户提到以下内容时激活此技能：
- 缓存、Cache、Redis、Memcached
- 缓存策略、缓存失效、缓存穿透
- CDN、浏览器缓存、服务端缓存

## 缓存层级

```
┌─────────────────┐
│  浏览器缓存     │ ← L1: 最快，容量小
├─────────────────┤
│  CDN 缓存       │ ← L2: 边缘节点
├─────────────────┤
│  应用层缓存     │ ← L3: Redis/Memcached
├─────────────────┤
│  数据库缓存     │ ← L4: Query Cache
└─────────────────┘
```

## 缓存策略模式

### 1. Cache-Aside (旁路缓存)

```typescript
async function getData(key: string) {
  // 1. 先查缓存
  let data = await cache.get(key);
  if (data) return JSON.parse(data);

  // 2.缓存未命中，查数据库
  data = await db.query(key);

  // 3. 写入缓存
  await cache.set(key, JSON.stringify(data), 'EX', 3600);
  return data;
}
```

### 2. Write-Through (写穿透)

```typescript
async function saveData(key: string, data: any) {
  // 同时写入缓存和数据库
  await Promise.all([
    cache.set(key, JSON.stringify(data)),
    db.save(key, data)
  ]);
}
```

### 3. Write-Behind (写回)

```typescript
// 先写缓存，异步写数据库
async function saveData(key: string, data: any) {
  await cache.set(key, JSON.stringify(data));
  queue.push({ key, data }); // 异步批量写入
}
```

## Redis 缓存实现

```typescript
import Redis from 'ioredis';

const redis = new Redis({
  host: 'localhost',
  port: 6379,
  retryDelayOnFailover: 100,
});

// 带过期时间的缓存
async function cacheWithTTL(key: string, ttl: number, fn: () => Promise<any>) {
  const cached = await redis.get(key);
  if (cached) return JSON.parse(cached);

  const data = await fn();
  await redis.setex(key, ttl, JSON.stringify(data));
  return data;
}
```

## 缓存问题与解决

### 缓存穿透
```typescript
// 布隆过滤器防止穿透
const bloom = new BloomFilter();
if (!bloom.has(key)) return null;
```

### 缓存雪崩
```typescript
// 随机过期时间
const ttl = baseTTL + Math.random() * 300;
```

### 缓存击穿
```typescript
// 互斥锁
const lock = await redis.set(`lock:${key}`, '1', 'NX', 'EX', 10);
if (lock) {
  // 重建缓存
}
```

## 最佳实践

-✅ 合理设置 TTL
- ✅ 使用一致性哈希
- ✅ 监控缓存命中率
- ✅ 预热热点数据
- ✅ 降级策略