---
name: rag-builder
description: RAG (检索增强生成) 系统构建技能。用于设计和实现基于向量检索的知识库系统、文档问答系统和智能搜索。当用户需要构建知识库、文档检索系统或 LLM 增强应用时使用此技能。
triggers:
  - RAG
  - 检索增强
  - 向量数据库
  - 知识库
  - embedding
  - 文档问答
  - semantic search
---

# RAG 系统构建技能

## 概述

RAG (Retrieval-Augmented Generation) 是一种结合检索和生成的技术，通过从知识库中检索相关信息来增强 LLM 的回答质量。

## 核心架构

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   文档库│ --> │  向量化│ --> │ 向量数据库  │
└─────────────┘     └─────────────┘
                │
┌─────────────┐     ┌─────────────┐           │
│  用户查询   │ --> │  查询向量化│──────────┘
└─────────────┘     └─────────────┘           │
                ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   LLM 回答  │ <-- │  Prompt组装│ <-- │  相似检索   │
└─────────────┘     └─────────────┘
```

## 核心组件

### 1. 文档处理 (Document Processing)

| 步骤 | 说明 |
|------|------|
| 加载 | 读取 PDF/Word/Markdown 等格式 |
| 分块 | 将长文档切分为合适大小的块 |
| 清洗 | 去除噪音、标准化格式 |

### 分块策略

```python
# 固定大小分块
chunk_size = 500# 字符数
chunk_overlap = 50  # 重叠字符

# 语义分块 (推荐)
# 按段落、章节等语义边界分割
```

### 2. 向量化 (Embedding)

| 模型 | 维度 | 特点 |
|------|------|------|
| OpenAI text-embedding-3-small | 1536 | 高质量、付费 |
| BGE-large-zh | 1024 | 中文优化、开源 |
| all-MiniLM-L6-v2 | 384 | 轻量、快速 |

### 3. 向量数据库

| 数据库 | 特点 | 适用场景 |
|--------|------|----------|
| Pinecone | 托管服务、易用| 生产环境 |
| Chroma | 轻量、本地 | 开发测试 |
| Milvus | 高性能、分布式 | 大规模|
| pgvector | PostgreSQL 扩展 | 已有 PG |

### 4. 检索策略

```python
# 基础相似度检索
results = vector_db.similarity_search(query, k=5)

# 混合检索 (推荐)
# 结合向量检索 + 关键词检索
results = hybrid_search(query, alpha=0.7)

# 重排序
results = rerank(results, query)
```

## 实现示例

### Python + LangChain

```python
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma

# 1. 加载文档
loader = PyPDFLoader("document.pdf")
documents = loader.load()

# 2. 分块
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_documents(documents)

# 3. 向量化并存储
embeddings = OpenAIEmbeddings()
vectorstore = Chroma.from_documents(chunks, embeddings)

# 4. 检索
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
docs = retriever.get_relevant_documents("查询问题")
```

## Prompt 模板

```
你是一个知识库助手。请根据以下参考资料回答用户问题。

## 参考资料
{context}

## 用户问题
{question}

## 回答要求
1. 仅基于参考资料回答
2. 如果资料中没有相关信息，请明确说明
3. 引用具体来源
```

## 评估指标

| 指标 | 说明 |
|------|------|
| 召回率 | 检索到相关文档的比例 |
| 准确率 | 检索结果中相关文档的比例 |
| MRR | 平均倒数排名 |
| 回答准确性 | LLM 回答的正确性 |

## 最佳实践

### ✅ DO

- 选择合适的分块大小 (300-500 字符)
- 保留适当的上下文重叠
- 使用混合检索提高召回率
- 添加元数据便于过滤
- 定期更新知识库

### ❌ DON'T

- 不要分块过大或过小
- 不要忽略文档预处理
- 不要跳过检索结果验证
- 不要在Prompt 中塞入过多上下文

## 与其他技能集成

- **@postgres**: 使用 pgvector 存储
- **@api-design**: RAG API 设计
- **@prompt-engineer**: Prompt 优化

---

> 💡 **提示**: RAG 系统的效果很大程度取决于分块策略和检索质量，建议先优化这两个环节。