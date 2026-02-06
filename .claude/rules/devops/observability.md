---
name: observability
description: 可观测性指南。当用户需要配置日志、指标、链路追踪、监控告警或实现系统可观测性时使用此技能。涵盖 Prometheus、Grafana、ELK 等工具。
triggers:
  - 可观测性
  - observability
  - 日志
  - logging
  - 指标
  - metrics
  - 追踪
  - tracing
  - 监控
  - monitoring
  - prometheus
  - grafana
  - APM
  - 告警
---

# 可观测性指南 (Observability)

> 📊 日志、指标、追踪三支柱最佳实践

## 三支柱概述

```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│   Logs      │  │   Metrics   │  │   Traces    │
│   日志      │  │   指标      │  │   追踪      │
├─────────────┤  ├─────────────┤  
│ 离散事件    │  │ 聚合数据    │  │ 请求链路    │
│ 调试排查    │  │ 趋势告警    │  │ 性能分析    │
└─────────────┘  └─────────────┘
```

## 1. 日志 (Logging)

### 结构化日志

```typescript
import pino from 'pino';

const logger = pino({
  level: process.env.LOG_LEVEL || 'info',
  formatters: {
    level: (label) => ({ level: label }),
  },
});

// 使用
logger.info({ userId: '123', action: 'login' }, 'User logged in');
logger.error({ err, requestId }, 'Request failed');
```

### 日志级别

| 级别 | 用途 |
|------|------|
| ERROR | 需要立即处理的错误 |
| WARN | 潜在问题，需关注 |
| INFO | 重要业务事件 |
| DEBUG | 调试信息 |

## 2. 指标 (Metrics)

### Prometheus 指标

```typescript
import { Counter, Histogram, Registry } from 'prom-client';

const registry = new Registry();

// 计数器
const httpRequests = new Counter({
  name: 'http_requests_total',
  help: 'Total HTTP requests',
  labelNames: ['method', 'path', 'status'],registers: [registry],
});

// 直方图
const httpDuration = new Histogram({
  name: 'http_request_duration_seconds',
  help: 'HTTP request duration',
  labelNames: ['method', 'path'],
  buckets: [0.1, 0.5, 1, 2, 5],
  registers: [registry],
});

// 使用
httpRequests.inc({ method: 'GET', path: '/api', status: 200 });
httpDuration.observe({ method: 'GET', path: '/api' }, 0.5);
```

### 关键指标 (RED/USE)

**RED 方法 (服务)**
- Rate: 请求速率
- Errors: 错误率
- Duration: 响应时间

**USE 方法 (资源)**
- Utilization: 使用率
- Saturation: 饱和度
- Errors: 错误数

## 3. 追踪 (Tracing)

### OpenTelemetry

```typescript
import { trace } from '@opentelemetry/api';

const tracer = trace.getTracer('my-service');

async function handleRequest(req) {
  const span = tracer.startSpan('handleRequest');
  span.setAttribute('http.method', req.method);
  
  try {
    const result = await processRequest(req);
    span.setStatus({ code: SpanStatusCode.OK });
    return result;
  } catch (error) {
    span.setStatus({ code: SpanStatusCode.ERROR });
    span.recordException(error);
    throw error;
  } finally {
    span.end();
  }
}
```

## 最佳实践

### 日志
- ✅ 使用结构化 JSON 格式
- ✅ 包含 requestId/traceId
- ✅敏感信息脱敏
- ❌ 不要记录密码/Token

### 指标
- ✅ 使用标准命名规范
- ✅ 控制标签基数
- ✅ 设置合理的桶边界

### 追踪
- ✅ 传播上下文 (Context)
- ✅ 记录关键属性
- ✅ 采样策略配置

## 工具栈推荐

| 类型 | 工具 |
|------|------|
| 日志 | ELK, Loki, CloudWatch |
| 指标 | Prometheus, Grafana |
| 追踪 | Jaeger, Zipkin, Tempo |
| APM | Datadog, New Relic |