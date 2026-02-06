---
name: agent-interface-template
description: Agent接口定义模板。用于快速定义新 Agent 的标准接口，包括输入输出规范、路由规则和协作配置。
---

# [Agent 名称] Agent

>一句话描述此 Agent 的核心职责

---

## Agent 元数据

```yaml
agent:
  id: "agent-id"                    # 唯一标识符 (小写, 连字符分隔)
  name: "Agent 显示名称"             # 用户友好的名称
  role: "角色描述"                   # 简要描述职责
  version: "1.0.0"                  # 版本号
  
  # Agent 类型
  type: "processor"                 # processor | validator | transformer | router
  
  # 是否可并行执行
  parallelizable: false
  
  # 最大重试次数
  max_retries: 3
  
  # 超时设置 (毫秒)
  timeout_ms: 30000
```

---

## 工作流位置

```yaml
position:
  # 所属阶段
  stage: "execution"                # planning | execution | validation | output
  
  #阶段内顺序 (数字越小越先执行)
  order: 1
  
  # 前置依赖 Agent
  depends_on:
    - "explorer"
    - "planner"
  
  # 可选的前置 Agent (如果存在则等待)
  optional_depends_on:
    - "config-loader"
```

###阶段说明

| 阶段 | 描述 | 典型 Agent |
|------|------|------------|
| `planning` | 信息收集、分析、规划 | Explorer, Planner |
| `execution` | 核心任务执行 | Coder, Tester |
| `validation` | 验证、审查、质量检查 | Reviewer, Validator |
| `output` | 输出生成、提交、通知 | Documenter, Committer |

---

## 输入规范 (Input)

```yaml
input:
  # 必需输入
  required:
    - name: "task"type: "object"
      description: "要执行的任务对象"
      source: "planner.output.current_task"   # 数据来源
      schema:
        id: 
          type: "string"
          description: "任务ID"
        title:
          type: "string"
          description: "任务标题"
        steps:
          type: "array"
          items:
            type: "string"
          description: "执行步骤列表"
          - name: "context"
      type: "object"
      description: "执行上下文"
      source: "shared_context"
      schema:
        files:
          type: "array"
          description: "相关文件列表"
        dependencies:
          type: "array"
          description: "依赖项"# 可选输入
  optional:
    - name: "config"
      type: "object"
      description: "配置选项"
      default:
        verbose: false
        strict_mode: trueschema:
        verbose:
          type: "boolean"
          default: false
        strict_mode:
          type: "boolean"
          default: true
    - name: "previous_attempt"
      type: "object"
      description: "上次尝试的结果（重试时）"
      default: null
```

### 输入验证规则

```yaml
input_validation:
  # 前置条件检查
  preconditions:
    - check: "task.steps.length > 0"
      error: "任务必须包含至少一个步骤"
      - check: "context.files != null"
      error: "必须提供上下文文件列表"
      # 输入转换（预处理）
  transformations:
    - field: "task.steps"
      transform: "filter_empty_strings"
      
    - field: "context.files"
      transform: "resolve_paths"
```

---

## 输出规范 (Output)

```yaml
output:
  # 成功输出
  success:
    - name: "result"
      type: "object"
      description: "执行结果"
      schema:
        status:
          type: "string"
          enum: ["completed", "partial", "skipped"]
          description: "执行状态"
        changes:
          type: "array"
          items:
            file: "string"
            action: "string"     # created | modified | deleted
            summary: "string"
          description: "变更列表"
        metrics:
          type: "object"
          properties:
            duration_ms: "number"
            items_processed: "number"
          description: "执行指标"
          - name: "next_action"
      type: "object"
      description: "建议的下一步操作"
      schema:
        recommended_agent: "string"
        reason: "string"
        priority: "string"      # high | medium | low
        
  # 错误输出
  error:
    - name: "error_info"
      type: "object"
      schema:
        code:
          type: "string"
          description: "错误代码"
        message:
          type: "string"
          description: "错误信息"
        recoverable:
          type: "boolean"
          description: "是否可恢复"
        details:
          type: "object"
          description: "详细错误信息"
        suggested_fix:
          type: "string"
          description: "建议的修复方式"
```

### 输出示例

```json
// 成功输出示例
{
  "result": {
    "status": "completed",
    "changes": [
      {
        "file": "src/utils/helper.ts",
        "action": "modified",
        "summary": "添加了validateInput 函数"
      }
    ],
    "metrics": {
      "duration_ms": 1250,
      "items_processed": 3
    }
  },
  "next_action": {
    "recommended_agent": "tester",
    "reason": "代码变更需要测试验证",
    "priority": "high"
  }
}

// 错误输出示例
{
  "error_info": {
    "code": "SYNTAX_ERROR",
    "message": "文件存在语法错误",
    "recoverable": true,
    "details": {
      "file": "src/utils/helper.ts",
      "line": 42,
      "column": 15
    },
    "suggested_fix": "检查第42行的括号匹配"
  }
}
```

---

## 路由规则 (Routing)

```yaml
routing:
  # 成功时的默认下一个Agent
  on_success: "tester"
  
  # 失败时的默认处理 Agent
  on_failure: "debugger"
  
  # 条件路由（按优先级顺序评估）
  conditions:
    # 条件1: 需要测试
    - when: "result.changes.length > 0AND result.status == 'completed'"
      goto: "tester"
      priority: 1
      description: "有代码变更时，转交测试"
      
    # 条件2: 部分完成，需要继续
    - when: "result.status == 'partial'"
      goto: "self"          # 自循环
      priority: 2
      max_iterations: 5
      description: "部分完成时继续执行"
      
    # 条件3: 跳过测试直接审查
    - when: "result.changes.length == 0OR config.skip_test == true"
      goto: "reviewer"
      priority: 3
      description: "无变更或跳过测试时，直接审查"
      
    # 条件4: 检测到高风险变更
    - when: "result.changes.any(c => c.file.includes('security'))"
      goto: "security-reviewer"
      priority: 0# 最高优先级
      description: "安全相关变更需要专门审查"
      
    # 条件5: 错误可恢复
    - when: "error_info.recoverable == true"
      goto: "debugger"
      priority: 1
      description: "可恢复错误交给调试器"
    # 条件6: 错误不可恢复
    - when: "error_info.recoverable == false"
      goto: "human-intervention"
      priority: 0
      description: "不可恢复错误需要人工介入"
      # 默认路由（所有条件都不满足时）
  default: "reviewer"
  
  # 终止条件
  terminate_when:
    - "result.status == 'completed' AND next_action == null"
    - "error_info.code == 'FATAL_ERROR'"
```

### 路由决策流程图

```
                    Agent执行完成│▼
                   ┌──────────────┐
                   │  检查执行状态  │
                   └──────┬───────┘
                          │
          ┌───────────────┼───────────────┐
          ▼               ▼               ▼
     [成功]          [部分完成]        [失败]
          │               │               │
          ▼               ▼               ▼
   ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
   │ 评估条件路由 │ │自循环/继续  │ │ 检查可恢复性 │
   └──────┬──────┘ └──────┬──────┘ └──────┬──────┘
          │               │               │
          ▼               ▼               ▼
   ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
   │ 下一个 Agent │ │ 再次执行自身 │ │ Debugger/│
   ││ │             │ │ Human│
   └─────────────┘ └─────────────┘ └─────────────┘
```

---

## 工具集 (Tools)

```yaml
tools:
  # 必需工具
  required:
    - name: "read_file"
      purpose: "读取文件内容"
      permissions: ["read"]
      
    - name: "edit_file"
      purpose: "编辑文件"
      permissions: ["write"]
      
  # 可选工具
  optional:
    - name: "terminal"
      purpose: "执行命令"
      permissions: ["execute"]
      requires_confirmation: true
      
    - name: "grep"
      purpose: "搜索代码"
      permissions: ["read"]# 禁止使用的工具
  forbidden:
    - name: "delete_path"
      reason: "此Agent 不应删除文件"
```

---

## 错误处理

```yaml
error_handling:
  # 重试策略
  retry:
    enabled: true
    max_attempts: 3
    backoff:
      type: "exponential"# linear | exponential | fixed
      initial_delay_ms: 1000
      max_delay_ms: 10000retry_on:
      - "TIMEOUT"
      - "TRANSIENT_ERROR"
      - "RATE_LIMITED"
    no_retry_on:
      - "SYNTAX_ERROR"
      - "PERMISSION_DENIED"
      - "FATAL_ERROR"
      
  # 降级策略
  fallback:
    enabled: true
    strategies:
      - condition: "error.code == 'TOOL_UNAVAILABLE'"
        action: "use_alternative_tool"
        alternative: "manual_edit"
        
      - condition: "retry_count >= max_attempts"
        action: "escalate_to_human"
        
  # 错误日志
  logging:
    level: "error"                # debug | info | warn | error
    include_stack_trace: true
    notify_on_failure: true
```

---

## 检查点配置

```yaml
checkpoint:
  # 是否在此 Agent 后创建检查点
  enabled: true
  
  # 检查点ID
  id: "after-${agent.id}"
  
  # 保存的状态
  save_state:
    - "result"
    - "context_updates"
    - "file_snapshots"
    
  # 是否需要人工确认才能继续
  require_approval: false
  
  # 确认超时（毫秒）
  approval_timeout_ms: 300000       # 5分钟
  
  # 超时后的默认行为
  on_timeout: "pause"               # continue | pause | abort
```

---

## 上下文管理

```yaml
context:
  # 可读取的上下文路径
  read_access:
    - "original_request"
    - "results.explorer"
    - "results.planner"
    - "metadata.workflow_id"
    
  # 可写入的上下文路径
  write_access:
    - "results.${agent.id}"
    
  # 上下文更新策略
  update_strategy: "merge"          # replace | merge | append
  
  # 上下文大小限制
  max_context_size_kb: 100
  
  # 上下文压缩
  compression:
    enabled: true
    threshold_kb: 50strategy: "summarize"           # summarize | truncate | archive
```

---

## 监控与指标

```yaml
monitoring:
  # 性能指标
  metrics:
    - name: "execution_time"
      type: "histogram"
      description: "执行时间分布"
      
    - name: "success_rate"
      type: "gauge"
      description: "成功率"
      
    - name: "retry_count"
      type: "counter"
      description: "重试次数"# 告警规则
  alerts:
    - name: "high_failure_rate"
      condition: "success_rate < 0.9"
      severity: "warning"
      
    - name: "execution_timeout"
      condition: "execution_time > timeout_ms"
      severity: "error"
      
  # 日志配置
  logging:
    level: "info"
    include_input: false# 敏感数据考虑
    include_output: true
```

---

## 技能集成

```yaml
skills:
  # 自动加载的技能
  auto_load:
    - "@tdd-workflow"
    - "@coding-standards"
    
  # 条件加载的技能
  conditional_load:
    - skill: "@security-audit"
      when: "task.type == 'security'"
      
    - skill: "@performance-optimization"
      when: "task.type == 'performance'"
      
  # 技能配置覆盖
  overrides:
    "@tdd-workflow":
      strict_mode: true
```

---

## 使用示例

### 创建新Agent

1. 复制此模板
2. 填写Agent 元数据
3. 定义输入输出规范
4. 配置路由规则
5. 设置错误处理
6. 集成到工作流

### 注册到工作流

```yaml
# 在workflow配置中添加
workflow:
  agents:
    - id: "my-new-agent"
      config_file: ".claude/rules/my-new-agent.md"
      
  stages:
    - id: "execution"
      agents:
        - "coder"
        - "my-new-agent"# 新增的 Agent
        - "tester"
```

---

## 检查清单

创建新 Agent 前确认：

- [ ] Agent ID 唯一且符合命名规范
- [ ] 定义了所有必需输入
- [ ] 输出schema 完整且有示例
- [ ] 路由规则覆盖所有情况
- [ ] 配置了错误处理策略
- [ ] 设置了合理的超时和重试
- [ ] 明确了工具权限
- [ ] 测试了与相邻 Agent 的对接

---

>💡 **提示**: 使用 `@multi-agent-orchestration` 技能查看完整的工作流编排指南