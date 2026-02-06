---
name: context-engineering
description: 上下文工程技能。当用户需要设计 AI Agent 架构、优化 Token 使用、实现记忆系统、构建多Agent协调或评估 Agent 性能时使用此技能。上下文工程决定了 Agent 的性能上限。
triggers:
  - 上下文工程
  - context engineering
  - token优化
  - 记忆系统
  - memory
  - agent架构
  - 上下文管理
  - context window
  - 多agent协调
---

# Context Engineering（上下文工程）

> 上下文工程是 AI Agent 系统设计的核心能力，决定了 Agent 的性能上限。

## 核心概念

### 什么是上下文工程？

上下文工程是设计和管理 AI 系统动态上下文的学科，包括：
- **信息选择**：决定什么信息进入上下文
- **信息压缩**：如何高效表示信息
- **信息组织**：如何结构化上下文
- **信息更新**：何时刷新或淘汰信息

### 上下文的组成部分

```
┌─────────────────────────────────────────────────┐
│                   上下文窗口                      │
├─────────────────────────────────────────────────┤
│  系统提示词 (System Prompt)                      │
│├── 角色定义                │
│  ├── 行为规则                                    │
│  └── 输出格式                                    │
├─────────────────────────────────────────────────┤
│  动态上下文 (Dynamic Context)│
│  ├── 工具结果                                    │
│  ├── 检索内容 (RAG)                              │
│  ├── 环境状态                                    │
│  └── 记忆片段                                    │
├─────────────────────────────────────────────────┤
│  对话历史 (Conversation History)                 │
│  ├── 用户消息                                    │
│  └── 助手回复                                    │
└─────────────────────────────────────────────────┘
```

## 上下文退化模式

### 1. 上下文溢出 (Context Overflow)

**症状**：信息被截断，早期重要信息丢失

**解决方案**：
```typescript
// 实现滑动窗口
function slidingWindow(messages: Message[], maxTokens: number): Message[] {
  const systemPrompt = messages[0]; // 保留系统提示
  const recent = messages.slice(-10); // 保留最近消息
  
  // 中间消息按重要性压缩
  const middle = summarizeMiddle(messages.slice(1, -10));
  
  return [systemPrompt, ...middle, ...recent];
}
```

### 2. 上下文污染 (Context Pollution)

**症状**：无关信息干扰决策，输出质量下降

**解决方案**：
- 严格过滤工具输出
- 使用相关性评分
- 定期清理过时信息

### 3. 上下文碎片化 (Context Fragmentation)

**症状**：相关信息分散，无法形成连贯理解

**解决方案**：
- 信息聚类
- 主题分组
- 时间线整理

### 4. 上下文冲突 (Context Conflict)

**症状**：矛盾信息导致不一致行为

**解决方案**：
- 时间戳标记
- 来源优先级
- 冲突检测与解决

## 优化技术

### 1. 上下文压缩 (Compaction)

```typescript
// 压缩策略
interface CompactionStrategy {
  //摘要压缩：将长文本压缩为摘要
  summarize(content: string, maxTokens: number): string;
  
  // 提取压缩：只保留关键信息
  extract(content: string, keywords: string[]): string;
  
  // 结构压缩：转换为结构化格式
  structure(content: string): Record<string, any>;
}

// 示例：对话历史压缩
function compactHistory(messages: Message[]): Message[] {
  const groups = groupByTopic(messages);
  return groups.map(group => ({
    role: 'system',
    content: `[${group.topic}] ${summarize(group.messages)}`
  }));
}
```

### 2. 上下文遮蔽 (Masking)

```typescript
// 根据任务动态遮蔽无关信息
function maskContext(context: Context, task: Task): Context {
  const relevantKeys = getRelevantKeys(task);
  return {
    ...context,
    data: pick(context.data, relevantKeys)
  };
}
```

### 3. 上下文缓存 (Caching)

```typescript
// 缓存常用上下文片段
class ContextCache {
  private cache = new Map<string, CachedContext>();
  
  get(key: string): CachedContext | undefined {
    const cached = this.cache.get(key);
    if (cached && !this.isExpired(cached)) {
      return cached;
    }
    return undefined;
  }
  
  set(key: string, context: Context, ttl: number): void {
    this.cache.set(key, {
      context,
      timestamp: Date.now(),
      ttl
    });
  }
}
```

## 记忆架构

### 三层记忆模型

```
┌─────────────────────────────────────────────────┐
│           工作记忆 (Working Memory)              │
│           当前对话上下文，容量有限                │
│           TTL: 会话级别                          │
└─────────────────────────────────────────────────┘↓↑
┌─────────────────────────────────────────────────┐
│           短期记忆 (Short-term Memory)           │
│           最近交互摘要，向量存储                   │
│           TTL: 小时/天级别                       │
└─────────────────────────────────────────────────┘
                        ↓↑
┌─────────────────────────────────────────────────┐
│           长期记忆 (Long-term Memory)            │
│           持久化知识，结构化存储                   │
│           TTL: 永久/手动管理                     │
└─────────────────────────────────────────────────┘
```

### 记忆检索策略

```typescript
interface MemoryRetrieval {
  // 语义检索
  semantic(query: string, topK: number): Memory[];
  
  // 时间检索
  temporal(startTime: Date, endTime: Date): Memory[];
  
  // 关联检索
  associative(memory: Memory, depth: number): Memory[];
  
  // 混合检索
  hybrid(query: string, filters: Filter[]): Memory[];
}
```

## 多Agent 上下文协调

### 上下文共享模式

```
┌─────────┐     ┌─────────┐     ┌─────────┐
│ Agent A │     │ Agent B │     │ Agent C │
└────┬────┘     └────┬────┘
     │               │               │
     └───────────────┼───────────────┘
                     │
              ┌──────┴──────┐
              │共享上下文池│
              │ (Blackboard) │
              └─────────────┘
```

### 上下文传递协议

```typescript
interface ContextHandoff {
  // 任务上下文
  task: {
    goal: string;
    constraints: string[];
    progress: string;
  };
  
  // 关键发现
  findings: {
    key: string;
    value: any;
    confidence: number;
  }[];
  
  // 待处理项
  pending: {
    action: string;
    reason: string;
  }[];
}
```

## 工具设计原则

### 1. 输出精简

```typescript
// ❌ 错误：返回过多信息
function searchFiles(query: string) {
  return files.map(f => ({
    path: f.path,
    content: f.content,  // 完整内容
    metadata: f.metadata,
    history: f.history,// 不需要
    permissions: f.permissions  // 不需要
  }));
}

// ✅ 正确：只返回必要信息
function searchFiles(query: string) {
  return files.map(f => ({
    path: f.path,
    preview: f.content.slice(0, 200),// 预览
    relevance: calculateRelevance(f, query)
  }));
}
```

### 2. 渐进式加载

```typescript
// 先返回摘要，按需加载详情
interface ProgressiveResult {
  summary: string;
  loadDetails(): Promise<Details>;
}
```

### 3. 结构化输出

```typescript
// 使用结构化格式便于解析和压缩
interface ToolOutput {
  status: 'success' | 'error';
  data: Record<string, any>;
  nextActions?: string[];
}
```

## 评估指标

### 上下文效率

```typescript
interface ContextMetrics {
  // Token利用率
  tokenUtilization: number;  // 有效信息 / 总 Token
  
  // 检索准确率
  retrievalPrecision: number;  // 相关结果 / 检索结果
  
  // 上下文命中率
  contextHitRate: number;  // 使用的上下文 / 提供的上下文
  
  // 任务完成率
  taskCompletionRate: number;
}
```

## 最佳实践清单

### 设计阶段
- [ ] 定义上下文预算（Token 限制）
- [ ] 设计信息优先级
- [ ] 规划记忆架构
- [ ] 设计压缩策略

### 实现阶段
- [ ] 实现上下文管理器
- [ ] 添加监控和日志
- [ ] 实现缓存机制
- [ ] 测试边界情况

### 优化阶段
- [ ] 分析 Token 使用
- [ ] 识别上下文瓶颈
- [ ] 优化检索策略
- [ ] 迭代压缩算法

## 常见问题

### Q: 如何决定上下文预算分配？

**A**: 推荐分配：
- 系统提示：10-15%
- 工具结果：20-30%
- 对话历史：30-40%
- 检索内容：20-30%

### Q: 何时应该清理上下文？

**A**: 当出现以下情况时：
- Token 使用超过 80%
- 任务主题发生切换
- 检测到信息冲突
- 性能明显下降

### Q: 如何处理长对话？

**A**: 
1. 定期生成对话摘要
2. 保留关键决策点
3. 使用滑动窗口
4. 按主题分段存储

## 参考资源

- [Anthropic Prompt Engineering Guide](https://docs.anthropic.com/claude/docs/prompt-engineering)
- [LangChain Memory](https://python.langchain.com/docs/modules/memory/)
- [Context Window Management](https://www.anthropic.com/research)