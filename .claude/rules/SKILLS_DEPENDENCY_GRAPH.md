# Skills 依赖关系图

>📊 可视化 Skills 之间的依赖和协作关系

---

## 整体架构图

```mermaid
graph TB
    subgraph Core["🔴 Core Rules (始终生效)"]
        CS[coding-standards]
        GC[git-conventions]
        EP[error-patterns]
        WO[workflow-orchestration]
    end

    subgraph Dev["🟢 Development (高频)"]
        TDD[tdd-workflow]
        CR[code-review]
        SD[systematic-debugging]
        RG[refactor-guide]
        TW[test-writer]
        WP[writing-plans]
        XP[executing-plans]
        BS[brainstorming]
        PI[project-init]
        TM[todo-manager]
        VC[verification-completion]
        FB[finishing-branch]
    end

    subgraph Arch["🏗️ Architecture"]
        SA[software-architecture]
        API[api-design]
        GQL[graphql-design]
        TSE[tech-stack-evaluator]
        WS[websocket]
        CS_A[caching-strategy]end

    subgraph DevOps["🐳 DevOps"]
        DK[docker-guide]
        CICD[ci-cd]
        OBS[observability]
        SEC[security-audit]
        PG[postgres]end

    subgraph Frontend["🌐 Frontend"]
        FD[frontend-design]
        A11Y[accessibility]
        MR[mobile-responsive]
        SEO[seo-optimization]
        I18N[i18n]end

    subgraph Agent["🤖 AI Agent"]
        MAO[multi-agent-orchestration]
        SUB[subagent-development]
        AC[agent-creator]
        CE[context-engineering]
        CP[context-prime]
        PE[prompt-engineer]
        MCP[mcp-builder]
        RAG[rag-builder]
    end

    subgraph Academic["📚 Academic"]
        LPW[latex-paper-writer]
        CV[citation-verifier]
        RW[research-workflow]
    end

    %% Core到 Development 的依赖
    CS --> TDD
    CS --> CR
    CS --> RG
    GC --> CR
    GC --> FB
    EP --> SD
    WO --> XP
    WO --> MAO

    %% Development 内部依赖
    BS --> WP
    WP --> XP
    XP --> TDD
    TDD --> CR
    TDD --> TW
    SD --> TDD
    PI --> TM
    TM --> WP
    CR --> VC
    VC --> FB

    %% Architecture 依赖
    TSE --> SA
    SA --> API
    SA --> GQL
    SA --> WS

    %% DevOps 依赖
    SA --> DK
    DK --> CICD
    CICD --> OBS
    SEC --> CR

    %% AI Agent 依赖
    CE --> MAO
    CP --> CE
    PE --> AC
    AC --> MAO
    MAO --> SUB
    MCP --> RAG

    %% Academic 依赖
    RW --> LPW
    CV --> LPW
    WP --> LPW

    %%跨领域依赖
    SA --> DK
    API --> SEC
    FD --> A11Y
    FD --> MR
```

---

## 开发工作流依赖链

```mermaid
flowchart LR
    subgraph Planning["📋 规划阶段"]
        BS[brainstorming] --> WP[writing-plans]
    end

    subgraph Execution["⚙️ 执行阶段"]
        WP --> XP[executing-plans]
        XP --> TDD[tdd-workflow]
        TDD --> |测试失败| SD[systematic-debugging]
        SD --> TDD
    end

    subgraph Review["🔍 审查阶段"]
        TDD --> CR[code-review]
        CR --> |问题| RG[refactor-guide]
        RG --> TDD
    end

    subgraph Completion["✅ 完成阶段"]
        CR --> VC[verification-completion]
        VC --> FB[finishing-branch]end
```

---

## 多Agent协作依赖链

```mermaid
flowchart TB
    subgraph Context["🧠 上下文层"]
        CP[context-prime] --> CE[context-engineering]
    end

    subgraph Design["📐 设计层"]
        PE[prompt-engineer] --> AC[agent-creator]
        CE --> MAO[multi-agent-orchestration]
    end

    subgraph Execution["🔄 执行层"]
        AC --> MAO
        MAO --> SUB[subagent-development]
    end

    subgraph Tools["🔧 工具层"]
        MCP[mcp-builder] --> RAG[rag-builder]MCP --> MAO
    end
```

---

## 架构设计依赖链

```mermaid
flowchart LR
    TSE[tech-stack-evaluator] --> SA[software-architecture]
    SA --> API[api-design]
    SA --> GQL[graphql-design]
    SA --> WS[websocket]
    API --> SEC[security-audit]
    SA --> CS_A[caching-strategy]
```

---

## DevOps 依赖链

```mermaid
flowchart LR
    SA[software-architecture] --> DK[docker-guide]
    DK --> CICD[ci-cd]
    CICD --> OBS[observability]
    OBS --> SEC[security-audit]
    DK --> PG[postgres]
```

---

## 前端开发依赖链

```mermaid
flowchart TB
    FD[frontend-design] --> A11Y[accessibility]
    FD --> MR[mobile-responsive]
    FD --> SEO[seo-optimization]
    FD --> I18N[i18n]
    A11Y --> MR
```

---

## 学术写作依赖链

```mermaid
flowchart LR
    subgraph Research["🔍 研究阶段"]
        RW[research-workflow] --> LPW[latex-paper-writer]
    end

    subgraph Writing["✍️ 写作阶段"]
        LPW --> CV[citation-verifier]
        CV --> |验证通过| LPW
    end

    subgraph QA["✅ 质量阶段"]
        LPW --> QA_Check[QA Gate]
        QA_Check --> |编译成功| PDF[main.pdf]
    end
```

---

## 依赖关系表

### 核心规则依赖

| 规则 | 被依赖者 | 说明 |
|------|----------|------|
| `coding-standards` | tdd-workflow, code-review, refactor-guide | 代码风格基础 |
| `git-conventions` | code-review, finishing-branch | Git规范基础 |
| `error-patterns` | systematic-debugging | 错误处理基础 |
| `workflow-orchestration` | executing-plans, multi-agent-orchestration | 工作流基础 |

### 开发核心依赖

| 技能 | 依赖 | 被依赖 |
|------|------|--------|
| `brainstorming` | - | writing-plans |
| `writing-plans` | brainstorming | executing-plans |
| `executing-plans` | writing-plans, workflow-orchestration | tdd-workflow |
| `tdd-workflow` | executing-plans, coding-standards | code-review, test-writer |
| `code-review` | tdd-workflow, git-conventions | verification-completion |
| `systematic-debugging` | error-patterns | tdd-workflow |
| `refactor-guide` | coding-standards | - |
| `verification-completion` | code-review | finishing-branch |
| `finishing-branch` | verification-completion, git-conventions | - |

### AI Agent 依赖

| 技能 | 依赖 | 被依赖 |
|------|------|--------|
| `context-prime` | - | context-engineering |
| `context-engineering` | context-prime | multi-agent-orchestration |
| `prompt-engineer` | - | agent-creator |
| `agent-creator` | prompt-engineer | multi-agent-orchestration |
| `multi-agent-orchestration` | context-engineering, agent-creator, workflow-orchestration | subagent-development |
| `subagent-development` | multi-agent-orchestration | - |
| `mcp-builder` | - | rag-builder |
| `rag-builder` | mcp-builder | - |

### Academic 依赖

| 技能 | 依赖 | 被依赖 |
|------|------|--------|
| `research-workflow` | - | latex-paper-writer |
| `citation-verifier` | - | latex-paper-writer |
| `latex-paper-writer` | research-workflow, citation-verifier, writing-plans | - |

---

## 加载优先级

### 始终加载 (Priority: 0)

```
core/coding-standards
core/git-conventions
core/error-patterns
core/workflow-orchestration
```

### 高频加载 (Priority: 1)

```
development/tdd-workflow
development/code-review
development/systematic-debugging
development/writing-plans
development/executing-plans
```

### 按需加载 (Priority: 2)

```
architecture/*
devops/*
frontend/*
ai-agent/*
documentation/*
```

### 可选加载 (Priority: 3)

```
optional/*
```

---

## 工作流模式

### 模式1: 新功能开发

```
brainstorming → writing-plans → executing-plans → tdd-workflow → code-review → finishing-branch
```

### 模式2: Bug修复

```
systematic-debugging → tdd-workflow → code-review → finishing-branch
```

### 模式3: 代码重构

```
refactor-guide → tdd-workflow → code-review → finishing-branch
```

### 模式4: 架构设计

```
tech-stack-evaluator → software-architecture → api-design → writing-plans
```

### 模式5: 多Agent开发

```
context-engineering → agent-creator → multi-agent-orchestration → subagent-development
```

### 模式6: 学术论文写作

```
research-workflow → latex-paper-writer → citation-verifier → QA Gate → main.pdf
```

---

## 循环依赖处理

以下场景存在循环依赖，需要通过检查点打断：

```
tdd-workflow ←→ systematic-debugging└──通过"测试通过"检查点打断

code-review ←→ refactor-guide
  └── 通过"审查通过"检查点打断

executing-plans ←→ writing-plans
  └── 通过"计划确认"检查点打断
```

---

>💡 **提示**: 使用 `@workflow-orchestration` 查看工作流编排的详细规则