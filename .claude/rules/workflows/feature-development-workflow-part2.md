---
name: feature-development-workflow-part2
description: 需求驱动的功能开发工作流示例（第二部分）：Documenter、Committer和完整工作流配置
---

# 需求驱动的功能开发工作流（续）

>📘 本文档是工作流示例的第二部分，包含Documenter、Committer和完整配置

---

## Agent定义（续）

### 9. Documenter Agent (文档者)

```yaml
agent:
  id: "documenter"
  name: "文档者"
  role: "生成和更新文档，包括代码注释、README和API文档"
  
  position:
    stage: "output"
    order: 1
    
  input:
    required:
      - name: "code_changes"
        type: "object"
        source: "coder.output.code_changes"
      - name: "review_result"
        type: "object"
        source: "reviewer.output.review_result"- name: "technical_design"
        type: "object"
        source: "architect.output.technical_design"
  output:
    success:
      - name: "documentation"
        type: "object"
        schema:
          files_updated:
            type: "array"
            items:
              path: "string"
              type: "string"# readme | api | changelog | inline
              changes: "string"
          readme_updated:
            type: "boolean"
          api_docs_generated:
            type: "boolean"
          changelog_entry:
            type: "string"
          inline_comments_added:
            type: "number"
          summary:
            type: "string"routing:
    on_success: "committer"
    on_failure: "human-intervention"
    conditions:
      - when: "documentation.readme_updated == false AND technical_design.is_public_api == true"
        goto: "self"max_iterations: 2
        description: "公共API需要更新README"
  tools:
    required: ["read_file", "edit_file"]
    
  skills:
    auto_load: ["@doc-generator", "@changelog-writer"]
```

**输出示例**:

```json
{
  "documentation": {
    "files_updated": [
      {
        "path": "README.md",
        "type": "readme",
        "changes": "添加了登录API使用说明"
      },
      {
        "path": "docs/api/auth.md",
        "type": "api",
        "changes": "生成了登录接口文档"
      },
      {
        "path": "CHANGELOG.md",
        "type": "changelog",
        "changes": "添加了v1.2.0更新条目"
      }
    ],
    "readme_updated": true,
    "api_docs_generated": true,
    "changelog_entry": "## [1.2.0] - 2024-01-15\n\n### Added\n- 用户登录功能，支持邮箱和手机号登录\n- JWT token认证\n- 登录限流保护",
    "inline_comments_added": 15,
    "summary": "更新了README、API文档和CHANGELOG"
  }
}
```

---

### 10. Committer Agent (提交者)

```yaml
agent:
  id: "committer"
  name: "提交者"
  role: "代码提交、创建分支、生成PR"
  
  position:
    stage: "output"
    order: 2
    
  input:
    required:
      - name: "code_changes"
        type: "object"
        source: "coder.output.code_changes"
      - name: "documentation"
        type: "object"
        source: "documenter.output.documentation"
      - name: "requirement_analysis"
        type: "object"
        source: "analyst.output.requirement_analysis"
        
  output:
    success:
      - name: "commit_result"
        type: "object"
        schema:
          branch:
            type: "string"
            description: "分支名称"
          commits:
            type: "array"
            items:
              hash: "string"
              message: "string"
              files_changed: "number"
          pr_created:
            type: "boolean"
          pr_url:
            type: "string"pr_title:
            type: "string"pr_description:
            type: "string"summary:
            type: "string"
            
  routing:
    on_success: "END"
    on_failure: "human-intervention"
    
  checkpoint:
    enabled: true
    id: "final-commit"
    require_approval: true
    approval_prompt: |
      准备提交以下更改：
      
      分支: ${commit_result.branch}
      提交数: ${commit_result.commits.length}
      
      是否确认提交并创建PR？
    on_reject: "documenter"
    
  tools:
    required: ["terminal"]
    
  skills:
    auto_load: ["@git-workflow", "@finishing-branch"]
```

**输出示例**:

```json
{
  "commit_result": {
    "branch": "feature/user-login",
    "commits": [
      {
        "hash": "a1b2c3d",
        "message": "feat(auth): add login DTO and validation",
        "files_changed": 2
      },
      {
        "hash": "e4f5g6h",
        "message": "feat(auth): implement AuthService with JWT",
        "files_changed": 3
      },
      {
        "hash": "i7j8k9l",
        "message": "feat(auth): add login endpoint and routes",
        "files_changed": 4
      },
      {
        "hash": "m0n1o2p",
        "message": "docs: update README and API documentation",
        "files_changed": 3
      }
    ],
    "pr_created": true,
    "pr_url": "https://github.com/user/repo/pull/123",
    "pr_title": "feat:用户登录功能",
    "pr_description": "## 概述\n实现用户登录功能，支持邮箱和手机号登录。\n\n## 变更\n- 新增登录DTO\n- 实现AuthService\n- 添加登录API端点\n\n## 测试\n- 12个测试用例全部通过\n- 代码覆盖率: 87.5%",
    "summary": "成功创建PR #123"
  }
}
```

---

## 完整工作流配置

```yaml
workflow:
  id: "feature-development"
  name: "需求驱动的功能开发"
  version: "1.0.0"
  description: "从用户需求到代码交付的完整自动化流程"
  
  # 触发条件
  trigger:
    type: "user_request"
    pattern: "新功能|实现功能|添加功能|开发.*功能"
    
  # Agent列表
  agents:
    - id: "analyst"
      config: "./agents/analyst.yaml"
    - id: "clarifier"
      config: "./agents/clarifier.yaml"
    - id: "architect"
      config: "./agents/architect.yaml"
    - id: "planner"
      config: "./agents/planner.yaml"
    - id: "coder"
      config: "./agents/coder.yaml"
    - id: "tester"
      config: "./agents/tester.yaml"
    - id: "fixer"
      config: "./agents/fixer.yaml"
    - id: "reviewer"
      config: "./agents/reviewer.yaml"
    - id: "documenter"
      config: "./agents/documenter.yaml"
    - id: "committer"
      config: "./agents/committer.yaml"
  # 阶段定义
  stages:
    - id: "planning"
      name: "规划阶段"
      agents: ["analyst", "clarifier", "architect", "planner"]
      parallel: false
      
    - id: "execution"
      name: "执行阶段"
      agents: ["coder", "tester", "fixer"]
      parallel: false
      retry_on_failure: 3
      
    - id: "validation"
      name: "验证阶段"
      agents: ["reviewer"]
      parallel: false
      
    - id: "output"
      name: "输出阶段"
      agents: ["documenter", "committer"]
      parallel: false
      
  # 共享上下文
  shared_context:
    project:
      name: "${PROJECT_NAME}"
      root: "${PROJECT_ROOT}"
      tech_stack: "${TECH_STACK}"
    results: {}
    metadata:
      workflow_id: "${WORKFLOW_ID}"
      start_time: "${START_TIME}"
      
  # 检查点配置
  checkpoints:
    - id: "after-planning"
      after_agent: "planner"
      require_approval: true
      save_state: true
      approval_message: "实施计划已生成，是否开始执行？"
      
    - id: "after-review"
      after_agent: "reviewer"
      require_approval: false
      save_state: true
    - id: "before-commit"
      after_agent: "documenter"
      require_approval: true
      save_state: true
      approval_message: "准备提交代码，是否确认？"
      
  # 错误处理
  error_handling:
    global_retry:
      max_attempts: 3
      backoff: "exponential"
      
    fallback_agent: "human-intervention"
    
    error_routes:
      - error_type: "VALIDATION_ERROR"
        goto: "clarifier"
      - error_type: "COMPILE_ERROR"
        goto: "fixer"
      - error_type: "TEST_FAILURE"
        goto: "fixer"
      - error_type: "REVIEW_REJECTED"
        goto: "fixer"
      - error_type: "FATAL_ERROR"
        goto: "human-intervention"
        
  # 超时配置
  timeouts:
    agent_timeout_ms: 300000      # 5分钟
    stage_timeout_ms: 1800000     # 30分钟
    workflow_timeout_ms: 7200000  # 2小时
    
  # 监控配置
  monitoring:
    log_level: "info"
    metrics_enabled: true
    alert_on_failure: true
```

---

## 路由规则汇总表

| 源Agent | 条件 | 目标 Agent | 说明 |
|----------|------|------------|------|
| analyst | clarity_score< 60 | clarifier | 需求不清晰 |
| analyst | success | architect | 正常流转 |
| clarifier | user_confirmed | analyst | 重新分析 |
| architect | complexity == 'high' | human-review | 高风险确认 |
| architect | success | planner | 正常流转 |
| planner | success + approval | coder | 计划确认后执行 |
| coder | partial | coder | 继续执行 |
| coder | success | tester | 正常流转 |
| coder | failure | debugger | 需要调试 |
| tester | failed > 0 | fixer | 测试失败 |
| tester | coverage < 80 | coder | 覆盖率不足 |
| tester | all_passed | reviewer | 正常流转 |
| fixer | confidence < 60 | human-intervention | 无法自动修复 |
| fixer | success | coder | 应用修复 |
| reviewer | critical.length > 0 | fixer | 有严重问题 |
| reviewer | score < 6 | fixer | 评分过低 |
| reviewer | approved | documenter | 正常流转 |
| documenter | success | committer | 正常流转 |
| committer | success + approval | END | 完成 |

---

## 状态流转图 (Mermaid)

```mermaid
stateDiagram-v2
    [*] --> Analyst: 用户需求
    Analyst --> Clarifier: 需求不清晰
    Analyst --> Architect: 需求清晰
    Clarifier --> Analyst: 用户确认
    
    Architect --> HumanReview: 高复杂度
    Architect --> Planner: 设计完成
    HumanReview --> Architect: 修改设计
    HumanReview --> Planner: 确认继续
    
    Planner --> Coder: 计划确认 ✓
    
    Coder --> Tester: 代码完成
    Coder --> Coder: 部分完成
    Coder --> Debugger: 编码失败
    Debugger --> Coder: 修复建议
    
    Tester --> Fixer: 测试失败
    Tester --> Coder: 覆盖率不足
    Tester --> Reviewer: 测试通过 ✓
    
    Fixer --> Coder: 应用修复
    Fixer --> HumanIntervention: 无法修复
    
    Reviewer --> Fixer: 审查未通过
    Reviewer --> Documenter: 审查通过 ✓
    
    Documenter --> Committer: 文档完成
    
    Committer --> [*]: 提交完成 ✓
```

---

## 使用示例

### 示例1: 启动工作流

```
用户: 我需要一个用户登录功能，支持邮箱和手机号登录

系统: [自动启动 feature-development 工作流]

=== Analyst Agent ===
分析需求中...

输出:
- 功能需求: 3项
- 非功能需求: 3项
- 验收标准: 3项
- 清晰度评分: 85/100

→ 转交Architect Agent
```

### 示例2: 检查点确认

```
=== Planner Agent ===

📋 实施计划已生成:
- 任务数: 3
- 预计耗时: 70分钟

任务列表:
1. [TASK-001] 定义登录DTO (15分钟)
2. [TASK-002] 实现AuthService (30分钟)
3. [TASK-003] 实现AuthController (25分钟)

✅ 是否批准开始执行？ [Y/n]
```

### 示例3: 自动修复循环

```
=== Tester Agent ===
运行测试中...

❌ 测试失败: 2/12
- testEmailLogin: AssertionError
- testPhoneLogin: TypeError

→ 转交 Fixer Agent

=== Fixer Agent ===
分析失败原因...

诊断结果:
- 根因: 邮箱验证正则表达式错误
- 置信度: 92%

修复建议:
- 文件: src/dto/login.dto.ts
- 行号: 15
- 修复: 更正正则表达式

→ 转交 Coder Agent 应用修复

=== Coder Agent ===
应用修复中...

→ 转交 Tester Agent 重新测试

=== Tester Agent ===
✅ 测试通过: 12/12
覆盖率: 87.5%

→ 转交 Reviewer Agent
```

---

## 自定义指南

### 添加新 Agent

1. 定义 Agent YAML 配置
2. 设置 position (stage + order)
3. 定义 input/output schema
4. 配置 routing 规则
5. 添加到workflow.agents 列表
6. 更新 stages 配置

### 修改路由规则

```yaml
# 添加新的条件路由
routing:
  conditions:
    - when: "your_condition"
      goto: "target_agent"
      priority: 1
      description: "路由说明"
```

### 添加检查点

```yaml
checkpoints:
  - id: "new-checkpoint"
    after_agent: "agent_id"
    require_approval: true
    save_state: true
    approval_message: "确认消息"
```

---

## 最佳实践

### ✅ DO

- 为每个 Agent 定义清晰的输入输出 schema
- 设置合理的超时和重试策略
- 在关键节点添加检查点
- 提供详细的路由条件描述
- 使用 confidence 分数控制自动化边界

### ❌ DON'T

- 不要创建过于复杂的条件路由
- 不要跳过测试和审查阶段
- 不要让循环无限制运行
- 不要忽略错误处理路径
- 不要在单个 Agent 中承担过多职责

---

## 相关技能

| 技能 | 用途 |
|------|------|
| `@multi-agent-orchestration` | 多Agent编排框架 |
| `@AGENT_INTERFACE_TEMPLATE` | Agent接口模板 |
| `@writing-plans` | 计划编写 |
| `@executing-plans` | 计划执行 |
| `@tdd-workflow` | TDD工作流 |
| `@code-review` | 代码审查 |
| `@subagent-development` | 子代理开发 |

---

>💡 **提示**: 此工作流示例可作为模板，根据实际项目需求进行裁剪和扩展。