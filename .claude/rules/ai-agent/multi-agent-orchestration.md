---
name: multi-agent-orchestration
description: 多Agent协作编排框架。当需要设计、实现多个Agent协同工作的复杂工作流时使用此技能。定义Agent角色、输入输出接口、路由规则和状态流转。
triggers:
  - 多Agent
  - multi-agent
  - 协作
  - 编排
  - orchestration
  - 工作流
  - pipeline
alwaysApply: false
---

# 多Agent协作编排框架

> 定义Agent角色、接口规范、路由规则，实现复杂任务的自动化协作

## 核心概念

### Agent 协作模型

```
┌─────────────────────────────────────────────────────────────────┐
│                        Orchestrator (编排器)                      │
│┌─────────┐   ┌─────────┐   ┌─────────┐   ┌─────────┐         │
│  │ Agent A │──→│ Agent B │──→│ Agent C │──→│ Agent D │         │
│  └─────────┘   └─────────┘   └─────────┘   └─────────┘         │
││             │             │             │               │
│       └─────────────┴─────────────┴─────────────┘               │
│↓                                       │
│                Shared Context (共享上下文)│
└─────────────────────────────────────────────────────────────────┘
```

### 协作模式

| 模式 | 描述 | 适用场景 |
|------|------|----------|
| **Sequential (顺序)** | A → B → C 线性执行 | 流水线处理 |
| **Parallel (并行)** | A, B, C 同时执行 | 独立子任务 |
| **Conditional (条件)** | 根据结果选择分支 | 决策点处理 |
| **Loop (循环)** | 重复直到满足条件 |迭代优化 |
| **Hierarchical (层级)** | 主Agent调度子Agent | 复杂任务分解 |

---

## Agent 接口规范

### 标准 Agent 定义

```yaml
agent:
  id: "agent-unique-id"
  name: "Agent 显示名称"
  role: "角色描述"
  
  # 在工作流中的位置
  position:
    stage: "planning | execution | validation | output"
    order:1  # 同阶段内的顺序
    
  # 输入规范
  input:
    required:
      - name: "input_name"
        type: "string | object | array | file"
        description: "输入描述"
        schema: {}# JSON Schema (可选)
    optional:
      - name: "optional_input"
        type: "string"
        default: "默认值"
        
  # 输出规范
  output:
    success:
      - name: "output_name"
        type: "object"
        description: "输出描述"
        schema: {}
    error:
      - name: "error_info"
        type: "object"
        
  # 路由规则
  routing:
    on_success: "next-agent-id"
    on_failure: "error-handler-agent-id"
    conditions:
      - when: "output.status == 'needs_review'"
        goto: "review-agent-id"
      - when: "output.confidence< 0.8"
        goto: "human-review-agent-id"
```

---

## Agent 角色库

### 🔍 Explorer Agent (探索者)

```yaml
agent:
  id: "explorer"
  name: "Explorer Agent"
  role: "代码库探索、信息收集、上下文构建"
  
  position:
    stage: "planning"
    order: 1
    
  input:
    required:
      - name: "task_description"
        type: "string"
        description: "任务描述或用户需求"
    optional:
      - name: "scope"
        type: "array"
        description: "搜索范围限定"
        default: ["./"]
        
  output:
    success:
      - name: "context_report"
        type: "object"
        schema:
          files_found: "array"
          dependencies: "array"
          architecture_notes: "string"
          recommendations: "array"
          
  routing:
    on_success: "planner"
    on_failure: "human-intervention"
    conditions:
      - when: "context_report.files_found.length == 0"
        goto: "clarification-agent"
```

**工具集**: `read_file`, `grep`, `find_path`, `list_directory`

---

###📋 Planner Agent (规划者)

```yaml
agent:
  id: "planner"
  name: "Planner Agent"
  role: "任务分解、实施计划制定、风险评估"
  
  position:
    stage: "planning"
    order: 2
    
  input:
    required:
      - name: "context_report"
        type: "object"
        description: "来自 Explorer 的上下文报告"- name: "task_description"
        type: "string"
        description: "原始任务描述"
        
  output:
    success:
      - name: "implementation_plan"
        type: "object"
        schema:
          overview: "string"
          tasks:
            type: "array"
            items:
              id: "string"
              title: "string"
              files: "array"
              steps: "array"
              verification: "string"
              dependencies: "array"
          risks: "array"
          estimated_effort: "string"
          
  routing:
    on_success: "coder"
    on_failure: "explorer"# 返回收集更多信息
    conditions:
      - when: "implementation_plan.risks.high_count > 0"
        goto: "human-review"
      - when: "implementation_plan.tasks.length > 10"
        goto: "task-splitter"
```

**工具集**: `read_file`, `thinking`

---

### 💻 Coder Agent (编码者)

```yaml
agent:
  id: "coder"
  name: "Coder Agent"
  role: "代码实现、重构、Bug修复"
  
  position:
    stage: "execution"
    order: 1
    
  input:
    required:
      - name: "task"
        type: "object"
        description: "当前要执行的任务"
        schema:
          id: "string"
          files: "array"
          steps: "array"
          
  output:
    success:
      - name: "code_changes"
        type: "object"
        schema:
          files_modified: "array"
          files_created: "array"
          summary: "string"
          needs_test: "boolean"
          
  routing:
    on_success: "tester"
    on_failure: "debugger"
    conditions:
      - when: "code_changes.needs_test == true"
        goto: "tester"
      - when: "code_changes.needs_test == false"
        goto: "reviewer"
```

**工具集**: `read_file`, `edit_file`, `terminal`

---

###🧪 Tester Agent (测试者)

```yaml
agent:
  id: "tester"
  name: "Tester Agent"
  role: "编写测试、运行验证、覆盖率检查"
  
  position:
    stage: "execution"
    order: 2
    
  input:
    required:
      - name: "code_changes"
        type: "object"
        description: "来自 Coder 的代码变更"
  output:
    success:
      - name: "test_report"
        type: "object"
        schema:
          tests_written: "number"
          tests_passed: "number"
          tests_failed: "number"
          coverage: "number"
          failures: "array"
          
  routing:
    on_success: "reviewer"
    on_failure: "coder"  # 返回修复
    conditions:
      - when: "test_report.tests_failed > 0"
        goto: "coder"
      - when: "test_report.coverage < 80"
        goto: "coder"
```

**工具集**: `read_file`, `edit_file`, `terminal`

---

###🔍 Reviewer Agent (审查者)

```yaml
agent:
  id: "reviewer"
  name: "Reviewer Agent"
  role: "代码审查、质量检查、最佳实践验证"
  
  position:
    stage: "validation"
    order: 1
    
  input:
    required:
      - name: "code_changes"
        type: "object"
      - name: "test_report"
        type: "object"
  output:
    success:
      - name: "review_result"
        type: "object"
        schema:
          approved: "boolean"
          score: "number"
          issues:
            critical: "array"
            major: "array"
            minor: "array"
          suggestions: "array"
          
  routing:
    on_success: "documenter"
    on_failure: "coder"
    conditions:
      - when: "review_result.issues.critical.length > 0"
        goto: "coder"
      - when: "review_result.approved == false"
        goto: "coder"
      - when: "review_result.score < 7"
        goto: "coder"
```

**工具集**: `read_file`, `grep`, `diagnostics`

---

### 📖Documenter Agent (文档者)

```yaml
agent:
  id: "documenter"
  name: "Documenter Agent"
  role: "生成文档、更新注释、编写变更日志"
  
  position:
    stage: "output"
    order: 1
    
  input:
    required:
      - name: "code_changes"
        type: "object"
      - name: "review_result"
        type: "object"
        
  output:
    success:
      - name: "documentation"
        type: "object"
        schema:
          readme_updated: "boolean"
          api_docs: "array"
          changelog_entry: "string"
          inline_comments: "number"
          
  routing:
    on_success: "committer"
    on_failure: "human-review"
```

**工具集**: `read_file`, `edit_file`

---

### 🚀 Committer Agent (提交者)

```yaml
agent:
  id: "committer"
  name: "Committer Agent"
  role: "代码提交、PR创建、分支管理"
  
  position:
    stage: "output"
    order: 2
    
  input:
    required:
      - name: "code_changes"
        type: "object"
      - name: "documentation"
        type: "object"
        
  output:
    success:
      - name: "commit_result"
        type: "object"
        schema:
          commit_hash: "string"
          branch: "string"
          pr_url: "string"
  routing:
    on_success: "END"
    on_failure: "human-intervention"
```

**工具集**: `terminal`

---

### 🐛 Debugger Agent (调试者)

```yaml
agent:
  id: "debugger"
  name: "Debugger Agent"
  role: "问题诊断、根因分析、修复建议"
  
  position:
    stage: "execution"
    order: 0# 特殊：按需调用
    
  input:
    required:
      - name: "error_context"
        type: "object"
        schema:
          error_message: "string"
          stack_trace: "string"
          related_files: "array"
          
  output:
    success:
      - name: "diagnosis"
        type: "object"
        schema:
          root_cause: "string"
          fix_suggestion: "string"
          affected_files: "array"
          confidence: "number"
          
  routing:
    on_success: "coder"
    on_failure: "human-intervention"
    conditions:
      - when: "diagnosis.confidence < 0.6"
        goto: "human-intervention"
```

**工具集**: `read_file`, `grep`, `terminal`, `diagnostics`

---

## 工作流模板

### 模板1: 标准开发流程

```
┌─────────┐     ┌─────────┐     ┌─────────┐
│Explorer │────→│ Planner │────→│Coder  │
└─────────┘     └─────────┘     └────┬────┘│
                    ┌────────────────┴────────────────┐
                    ↓                                 ↓
              ┌─────────┐                       ┌─────────┐
              │ Tester  │←──────────────────────│Debugger │
              └────┬────┘                       └─────────┘│
                   ↓
              ┌─────────┐┌───────────┐     ┌──────────┐
              │Reviewer │────→│Documenter │────→│Committer │
              └─────────┘     └───────────┘     └──────────┘
```

**配置**:

```yaml
workflow:
  id: "standard-dev-flow"
  name: "标准开发流程"
  
  stages:
    - id: "planning"
      agents: ["explorer", "planner"]
      parallel: false
    - id: "execution"
      agents: ["coder", "tester"]
      parallel: false
      retry_on_failure: 3
      
    - id: "validation"
      agents: ["reviewer"]
      parallel: false
    - id: "output"
      agents: ["documenter", "committer"]
      parallel: falseerror_handlers:
    - agent: "debugger"
      trigger_on: ["coder.failure", "tester.failure"]
    - agent: "human-intervention"
      trigger_on: ["reviewer.critical_issues"]
```

---

### 模板2: 代码审查流程

```
┌──────────────┐     ┌──────────────┐
│   Explorer   │────→│   Reviewer   │
└──────────────┘     └──────┬───────┘
                            │
            ┌───────────────┼───────────────┐
            ↓               ↓               ↓
       ┌────────┐     ┌──────────┐    ┌──────────┐
       │ APPROVE││ REQUEST│    │  REJECT  │
       ││     │ CHANGES  │    │          │
       └───┬────┘     └────┬─────┘    └────┬─────┘
           │               │               │
           ↓               ↓               ↓┌─────────┐    ┌─────────┐     ┌──────────┐
      │Committer│    │  Coder  ││  Human   │
      └─────────┘    └─────────┘     └──────────┘
```

---

### 模板3: Bug修复流程

```
┌─────────┐     ┌──────────┐     ┌─────────┐
│Explorer │────→│ Debugger │────→│ Planner │
└─────────┘     └──────────┘     └────┬────┘│
                     ┌────────────────┘↓
┌─────────┐     ┌─────────┐     ┌─────────┐
│Coder  │────→│ Tester  │────→│Committer│
└─────────┘     └────┬────┘     └─────────┘↑│
      └──────────────┘
         (如果测试失败)
```

---

## 路由规则语法

### 条件表达式

```yaml
conditions:
  # 简单比较
  - when: "output.status == 'success'"
    goto: "next-agent"
  # 数值比较
  - when: "output.score >= 80"
    goto: "approve-agent"
    
  # 数组检查
  - when: "output.errors.length > 0"
    goto: "error-handler"
    
  # 布尔检查
  - when: "output.needs_review == true"
    goto: "review-agent"
    
  # 组合条件
  - when: "output.score >= 80 AND output.errors.length == 0"
    goto: "approve-agent"
    
  # 包含检查
  - when: "output.type IN ['bug', 'hotfix']"
    goto: "urgent-handler"
    
  # 默认路由
  - when: "DEFAULT"
    goto: "fallback-agent"
```

### 路由优先级

```yaml
routing:
  # 1. 首先检查条件路由（按顺序）
  conditions:
    - when: "..."
      goto: "..."
      priority: 1
      
  # 2. 然后检查成功/失败路由
  on_success: "next-agent"
  on_failure: "error-handler"
  
  # 3. 最后使用默认路由
  default: "fallback-agent"
```

---

## 上下文传递

### 共享上下文结构

```yaml
shared_context:
  # 原始输入
  original_request:
    task: "string"
    user_id: "string"
    timestamp: "datetime"
    
  # 累积结果
  results:
    explorer: {}
    planner: {}
    coder: {}
    tester: {}
    reviewer: {}
    
  # 元数据
  metadata:
    workflow_id: "string"
    current_stage: "string"
    current_agent: "string"
    retry_count: 0
    start_time: "datetime"
    
  # 错误日志
  errors: []
```

### 上下文访问模式

```yaml
# Agent可以访问的上下文范围
context_access:
  explorer:
    read: ["original_request"]
    write: ["results.explorer"]
    
  planner:
    read: ["original_request", "results.explorer"]
    write: ["results.planner"]
    
  coder:
    read: ["results.planner", "results.planner.current_task"]
    write: ["results.coder"]
    
  tester:
    read: ["results.coder"]
    write: ["results.tester"]
```

---

## 检查点与回滚

### 检查点定义

```yaml
checkpoints:
  - id: "after-planning"
    after_agent: "planner"
    save_state: true
    require_approval: true  # 需要人工确认
    
  - id: "after-coding"
    after_agent: "coder"
    save_state: true
    require_approval: false
    
  - id: "after-review"
    after_agent: "reviewer"
    save_state: true
    require_approval: true
```

### 回滚策略

```yaml
rollback:
  enabled: true
  
  triggers:
    - condition: "tester.failure_count > 3"
      rollback_to: "after-planning"
      
    - condition: "reviewer.rejected"
      rollback_to: "after-coding"
      
  actions:
    - restore_files: true- clear_results_after: "checkpoint_id"
    - notify_user: true
```

---

## 人机协作点

### 需要人工介入的场景

| 场景 | 触发条件 | 处理方式 |
|------|----------|----------|
| 计划确认 | 任务分解完成 | 等待用户批准计划 |
| 风险决策 | 检测到高风险变更 | 请求用户确认 |
| 审查拒绝 | 代码审查未通过 | 展示问题，请求指导 |
| 信心不足 | 诊断置信度< 60% | 请求人工判断 |
| 循环超限 | 重试次数超过阈值 | 终止并报告 |

### 人工介入接口

```yaml
human_intervention:
  id: "human-review"
  
  input:
    context: "object"  # 当前上下文
    question: "string"  # 需要人工回答的问题
    options: "array"# 可选操作
    
  output:
    decision: "string"  # 用户决策
    guidance: "string"  # 额外指导
    
  routing:
    - when: "decision == 'approve'"
      goto: "resume_workflow"
    - when: "decision == 'reject'"
      goto: "rollback"
    - when: "decision == 'modify'"
      goto: "planner"
```

---

## 实施示例

### 示例：新功能开发

```yaml
workflow:
  name: "新功能开发"
  trigger: "用户请求新功能"
  
  execution:
    - agent: "explorer"
      input:
        task_description: "${user_request}"
      checkpoint: false
      
    - agent: "planner"
      input:
        context_report: "${explorer.output}"task_description: "${user_request}"
      checkpoint: true
      require_approval: true
      
    - agent: "coder"
      input:
        task: "${planner.output.tasks[current_index]}"
      loop: true
      loop_until: "all_tasks_complete"
      
    - agent: "tester"
      input:
        code_changes: "${coder.output}"retry_on_failure: 3
      
    - agent: "reviewer"
      input:
        code_changes: "${coder.output}"test_report: "${tester.output}"
      checkpoint: true
      
    - agent: "documenter"
      input:
        code_changes: "${coder.output}"
        review_result: "${reviewer.output}"
        - agent: "committer"
      input:
        all_changes: "${accumulated_changes}"
      checkpoint: true
      require_approval: true
```

---

## 最佳实践

### ✅ DO

- 为每个 Agent 定义清晰的输入输出接口
- 使用检查点保存关键状态
- 设置合理的重试次数和超时时间
- 在关键决策点引入人工审核
- 保持 Agent 职责单一

### ❌ DON'T

- 不要让单个 Agent 承担过多职责
- 不要跳过验证步骤
- 不要在Agent 之间传递过大的上下文
- 不要忽略错误处理路径
- 不要创建过深的嵌套调用

---

## 与其他技能集成

| 技能 | 集成点 | 用途 |
|------|--------|------|
| `@writing-plans` | Planner Agent | 生成详细计划 |
| `@executing-plans` | Coder Agent | 执行计划步骤 |
| `@tdd-workflow` | Tester Agent | TDD 循环 |
| `@code-review` | Reviewer Agent | 代码审查标准 |
| `@systematic-debugging` | Debugger Agent | 系统化调试 |
| `@subagent-development` | 整体框架 | 子代理模式 |

---

>💡 **提示**: 使用 `/orchestrate` 命令可以快速创建多Agent工作流配置