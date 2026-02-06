---
name: feature-development-workflow
description: 需求驱动的功能开发工作流示例。展示从需求分析到代码提交的完整多Agent协作流程，可作为创建其他工作流的参考模板。
version: "1.0.0"
---

# 需求驱动的功能开发工作流

>📘 完整示例：从用户需求到代码交付的多Agent协作流程

---

## 工作流概述

**场景**: 用户提出一个新功能需求，系统自动完成从需求分析到代码提交的全流程。

**目标**: 展示多Agent协作的完整模式，包括顺序执行、条件路由、循环重试和人工介入。

---

## 工作流架构图

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           FEATURE DEVELOPMENT WORKFLOW                        │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│  ┌──────────┐    ┌───────────┐    ┌──────────┐                │
│  │ Analyst  │───→│ Architect │───→│ Planner  │                              │
│  │Agent│    │   Agent   │    │  Agent   │                              │
│  └──────────┘    └───────────┘    └────┬─────┘                              │
│       │                                 │                                    │
│       │ [需求不清晰]│ [✓ 检查点: 计划确认]               │
│       ↓                                 ↓                                    │
│  ┌──────────┐┌──────────┐                              │
│  │Clarifier │                    │  Coder   │←─────────────────────┐        │
│  │  Agent   │                    │  Agent   ││        │
│  └──────────┘                    └────┬─────┘                      │        │
│                │                            │        │
│                                       ↓                            │        │
│                                 ┌──────────┐[测试失败]         │        │
│                                 │  Tester  │───────────────────────┘        │
│                                 │  Agent   │                                │
│                                 └────┬─────┘                                │
│                                      │                                      │
│                                      ↓                                      │
│                ┌──────────┐    [审查未通过]                 │
│                                │ Reviewer │────────────────────────┐        │
│                                │  Agent   │                        │        │
│                                └────┬─────┘                        │        │
│                                │                              ↓        │
│                                     │ [✓]┌──────────┐    │
│                                     ↓                       │  Fixer   │    │
│  ┌───────────┐    ┌───────────┐    ┌──────────┐            │  Agent   │    │
│  │ Committer │←───│Documenter │←───│ Approved │            └────┬─────┘    │
│  │   Agent   │    │   Agent   │    │          │                 │          │
│  └───────────┘    └───────────┘    └──────────┘↓          │
│       │                                                   [回到Tester]      │
│       ↓                                                                │
│  ┌───────────┐                │
│  │    END    │                                                              │
│  │  (完成)   │                                                              │
│  └───────────┘                                                              │
│                                                                               │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Agent定义

### 1. Analyst Agent (需求分析师)

```yaml
agent:
  id: "analyst"
  name: "需求分析师"
  role: "理解用户需求，提取关键信息，评估可行性"
  
  position:
    stage: "planning"
    order: 1
    
  input:
    required:
      - name: "user_request"
        type: "string"
        description: "用户原始需求描述"
        source: "user_input"
        example: "我需要一个用户登录功能，支持邮箱和手机号登录"
        optional:
      - name: "project_context"
        type: "object"
        description: "项目背景信息"
        source: "shared_context.project"
        default: nulloutput:
    success:
      - name: "requirement_analysis"
        type: "object"
        schema:
          summary:
            type: "string"
            description: "需求摘要"
          functional_requirements:
            type: "array"
            items:
              id: "string"
              description: "string"
              priority: "string"  # high | medium | low
            description: "功能需求列表"
          non_functional_requirements:
            type: "array"
            description: "非功能需求（性能、安全等）"
          acceptance_criteria:
            type: "array"
            description: "验收标准"
          clarity_score:
            type: "number"
            description: "需求清晰度评分 (0-100)"
          questions:
            type: "array"
            description: "需要澄清的问题"
            error:
      - name: "error_info"
        type: "object"
        schema:
          code: "string"
          message: "string"
          
  routing:
    on_success: "architect"
    on_failure: "human-intervention"
    conditions:
      - when: "requirement_analysis.clarity_score < 60"
        goto: "clarifier"
        priority: 1
        description: "需求不够清晰，需要澄清"
      - when: "requirement_analysis.questions.length > 3"
        goto: "clarifier"
        priority: 2
        description: "有太多问题需要确认"
        
  tools:
    required: ["read_file", "grep", "list_directory"]
    optional: ["fetch"]
    
  skills:
    auto_load: ["@brainstorming"]
```

**输出示例**:

```json
{
  "requirement_analysis": {
    "summary": "实现用户登录功能，支持邮箱和手机号两种方式",
    "functional_requirements": [
      {
        "id": "FR-001",
        "description": "用户可以使用邮箱+密码登录",
        "priority": "high"
      },
      {
        "id": "FR-002", 
        "description": "用户可以使用手机号+验证码登录",
        "priority": "high"
      },
      {
        "id": "FR-003",
        "description": "登录失败时显示错误信息",
        "priority": "medium"
      }
    ],
    "non_functional_requirements": [
      "登录响应时间 < 2秒",
      "密码加密存储",
      "防止暴力破解"
    ],
    "acceptance_criteria": [
      "用户可以成功使用邮箱登录",
      "用户可以成功使用手机号登录",
      "错误密码时显示友好提示"
    ],
    "clarity_score": 85,
    "questions": []
  }
}
```

---

### 2. Clarifier Agent (需求澄清者)

```yaml
agent:
  id: "clarifier"
  name: "需求澄清者"
  role: "与用户交互，澄清不明确的需求"
  
  position:
    stage: "planning"
    order: 0# 按需调用
    
  input:
    required:
      - name: "requirement_analysis"
        type: "object"
        description: "初步需求分析结果"
        source: "analyst.output"- name: "questions"
        type: "array"
        description: "需要澄清的问题列表"
        source: "analyst.output.questions"
        
  output:
    success:
      - name: "clarification"
        type: "object"
        schema:
          answered_questions:
            type: "array"
            items:
              question: "string"
              answer: "string"
          updated_requirements:
            type: "object"
            description: "更新后的需求"user_confirmed:
            type: "boolean"
            description: "用户是否确认"
            routing:
    on_success: "analyst"  # 回到分析师重新分析
    on_failure: "human-intervention"
    conditions:
      - when: "clarification.user_confirmed == false"
        goto: "self"
        max_iterations: 3
        description: "用户未确认，继续澄清"
        
  checkpoint:
    enabled: true
    require_approval: true  # 需要用户确认
    approval_prompt: "请确认以上需求理解是否正确？"
```

---

### 3. Architect Agent (架构师)

```yaml
agent:
  id: "architect"
  name: "架构师"
  role: "设计技术方案，确定实现架构"
  
  position:
    stage: "planning"
    order: 2
    
  input:
    required:
      - name: "requirement_analysis"
        type: "object"
        source: "analyst.output.requirement_analysis"
      - name: "codebase_context"
        type: "object"
        description: "代码库上下文"
        source: "shared_context"
        
  output:
    success:
      - name: "technical_design"
        type: "object"
        schema:
          overview:
            type: "string"
            description: "技术方案概述"
          architecture:
            type: "object"
            properties:
              pattern: "string"      # MVC, MVVM, etc.
              layers: "array"
              components: "array"
          files_to_create:
            type: "array"
            items:
              path: "string"
              purpose: "string"
              template: "string"
          files_to_modify:
            type: "array"
            items:
              path: "string"
              changes: "string"
          dependencies:
            type: "array"
            description: "需要的依赖包"
          api_design:
            type: "object"
            description: "API接口设计"
          risk_assessment:
            type: "object"
            properties:
              risks: "array"
              mitigations: "array"
              complexity: "string"   # low | medium | high
              
  routing:
    on_success: "planner"
    on_failure: "human-intervention"
    conditions:
      - when: "technical_design.risk_assessment.complexity == 'high'"
        goto: "human-review"
        priority: 1
        description: "高复杂度需要人工确认"
      - when: "technical_design.dependencies.length > 5"
        goto: "human-review"
        priority: 2
        description: "依赖过多需要确认"
        
  tools:
    required: ["read_file", "grep", "list_directory"]
    
  skills:
    auto_load: ["@software-architecture", "@api-design"]
```

**输出示例**:

```json
{
  "technical_design": {
    "overview": "采用分层架构实现用户登录功能，包括API层、Service层和数据层",
    "architecture": {
      "pattern": "Clean Architecture",
      "layers": ["API", "Service", "Repository", "Domain"],
      "components": [
        "AuthController",
        "AuthService", 
        "UserRepository",
        "AuthMiddleware"
      ]
    },
    "files_to_create": [
      {
        "path": "src/controllers/auth.controller.ts",
        "purpose": "处理登录请求",
        "template": "controller"
      },
      {
        "path": "src/services/auth.service.ts",
        "purpose": "登录业务逻辑",
        "template": "service"
      },
      {
        "path": "src/dto/login.dto.ts",
        "purpose": "登录请求/响应数据结构",
        "template": "dto"
      }
    ],
    "files_to_modify": [
      {
        "path": "src/routes/index.ts",
        "changes": "添加 /auth/login 路由"
      }
    ],
    "dependencies": ["bcrypt", "jsonwebtoken"],
    "api_design": {
      "endpoint": "POST /api/v1/auth/login",
      "request": {
        "email": "string (optional)",
        "phone": "string (optional)",
        "password": "string (for email)",
        "code": "string (for phone)"
      },
      "response": {
        "token": "string",
        "user": "object",
        "expires_at": "datetime"
      }
    },
    "risk_assessment": {
      "risks": ["密码泄露", "暴力破解"],
      "mitigations": ["bcrypt加密", "登录限流"],
      "complexity": "medium"
    }
  }
}
```

---

### 4. Planner Agent (计划者)

```yaml
agent:
  id: "planner"
  name: "计划者"
  role: "将技术设计转化为可执行的实施计划"
  
  position:
    stage: "planning"
    order: 3
    
  input:
    required:
      - name: "requirement_analysis"
        type: "object"
        source: "analyst.output.requirement_analysis"
      - name: "technical_design"
        type: "object"
        source: "architect.output.technical_design"
  output:
    success:
      - name: "implementation_plan"
        type: "object"
        schema:
          title:
            type: "string"overview:
            type: "string"
          tasks:
            type: "array"
            items:
              id: "string"
              title: "string"
              description: "string"
              files:
                create: "array"
                modify: "array"
                test: "array"
              steps:
                type: "array"
                items:
                  order: "number"
                  action: "string"
                  code: "string"
                  verification: "string"
              dependencies: "array"
              estimated_minutes: "number"
          total_tasks:
            type: "number"estimated_total_minutes:
            type: "number"
  routing:
    on_success: "coder"
    on_failure: "architect"  # 返回重新设计
    
  checkpoint:
    enabled: true
    id: "plan-approval"
    require_approval: true
    approval_prompt: |
      实施计划已生成，包含 ${implementation_plan.total_tasks} 个任务，
      预计耗时 ${implementation_plan.estimated_total_minutes} 分钟。
      
      是否批准开始执行？
    on_reject: "architect"
    
  skills:
    auto_load: ["@writing-plans"]
```

**输出示例**:

```json
{
  "implementation_plan": {
    "title": "用户登录功能实施计划",
    "overview": "分3个任务实现登录功能：DTO定义、Service实现、Controller实现",
    "tasks": [
      {
        "id": "TASK-001",
        "title": "定义登录DTO",
        "description": "创建登录请求和响应的数据传输对象",
        "files": {
          "create": ["src/dto/login.dto.ts"],
          "modify": [],
          "test": ["tests/dto/login.dto.test.ts"]
        },
        "steps": [
          {
            "order": 1,
            "action": "创建测试文件",
            "code": "// tests/dto/login.dto.test.ts\nimport { LoginDto } from '../../src/dto/login.dto';\n\ndescribe('LoginDto', () => {\n  it('should validate email login', () => {\n    const dto = new LoginDto({ email: 'test@example.com', password: '123456' });\n    expect(dto.isValid()).toBe(true);\n  });\n});",
            "verification": "npm test tests/dto/login.dto.test.ts --预期失败"
          },
          {
            "order": 2,
            "action": "实现DTO类",
            "code": "// src/dto/login.dto.ts\nexport class LoginDto {\n  email?: string;\n  phone?: string;\n  password?: string;\n  code?: string;\n\n  constructor(data: Partial<LoginDto>) {\n    Object.assign(this, data);\n  }\n\n  isValid(): boolean {\n    return !!(this.email || this.phone);\n  }\n}",
            "verification": "npm test tests/dto/login.dto.test.ts -- 预期通过"
          }
        ],
        "dependencies": [],
        "estimated_minutes": 15
      },
      {
        "id": "TASK-002",
        "title": "实现AuthService",
        "description": "实现登录业务逻辑",
        "files": {
          "create": ["src/services/auth.service.ts"],
          "modify": [],
          "test": ["tests/services/auth.service.test.ts"]
        },
        "steps": [
          {
            "order": 1,
            "action": "创建测试文件",
            "code": "...",
            "verification": "npm test -- 预期失败"
          },
          {
            "order": 2,
            "action": "实现Service",
            "code": "...",
            "verification": "npm test -- 预期通过"
          }
        ],
        "dependencies": ["TASK-001"],
        "estimated_minutes": 30
      },
      {
        "id": "TASK-003",
        "title": "实现AuthController",
        "description": "实现登录API端点",
        "files": {
          "create": ["src/controllers/auth.controller.ts"],
          "modify": ["src/routes/index.ts"],
          "test": ["tests/controllers/auth.controller.test.ts"]
        },
        "steps": [
          {
            "order": 1,
            "action": "创建测试文件",
            "code": "...",
            "verification": "npm test -- 预期失败"
          },
          {
            "order": 2,
            "action": "实现Controller",
            "code": "...",
            "verification": "npm test -- 预期通过"
          },
          {
            "order": 3,
            "action": "更新路由",
            "code": "...",
            "verification": "npm run dev启动成功"
          }
        ],
        "dependencies": ["TASK-002"],
        "estimated_minutes": 25
      }
    ],
    "total_tasks": 3,
    "estimated_total_minutes": 70
  }
}
```

---

### 5. Coder Agent (编码者)

```yaml
agent:
  id: "coder"
  name: "编码者"
  role: "按照计划实现代码，遵循TDD流程"
  
  position:
    stage: "execution"
    order: 1
    
  input:
    required:
      - name: "current_task"
        type: "object"
        description: "当前要执行的任务"
        source: "planner.output.implementation_plan.tasks[current_index]"
      - name: "implementation_plan"
        type: "object"
        source: "planner.output.implementation_plan"optional:
      - name: "previous_attempt"
        type: "object"
        description: "上次尝试的结果（重试时）"
        default: null
      - name: "fix_instructions"
        type: "object"
        description: "来自Fixer的修复指令"
        source: "fixer.output.fix_instructions"
        default: null
        
  output:
    success:
      - name: "code_changes"
        type: "object"
        schema:
          task_id:
            type: "string"status:
            type: "string"enum: ["completed", "partial", "blocked"]
          files_created:
            type: "array"
            items:
              path: "string"
              content_hash: "string"
          files_modified:
            type: "array"
            items:
              path: "string"
              diff_summary: "string"
          tests_written:
            type: "number"
          implementation_notes:
            type: "string"remaining_tasks:
            type: "number"
            error:
      - name: "error_info"
        type: "object"
        schema:
          code: "string"
          message: "string"
          file: "string"
          line: "number"
          recoverable: "boolean"
          
  routing:
    on_success: "tester"
    on_failure: "debugger"
    conditions:
      - when: "code_changes.status == 'partial'"
        goto: "self"
        max_iterations: 5
        description: "部分完成，继续执行"
      - when: "code_changes.status == 'blocked'"
        goto: "human-intervention"
        description: "遇到阻塞，需要人工介入"
      - when: "code_changes.remaining_tasks > 0"
        goto: "self"
        description: "还有剩余任务，继续执行"
        
  loop:
    enabled: true
    over: "implementation_plan.tasks"
    index_variable: "current_index"
    exit_when: "current_index >= implementation_plan.tasks.length"
    
  error_handling:
    retry:
      enabled: true
      max_attempts: 3
      retry_on: ["SYNTAX_ERROR", "COMPILE_ERROR"]
      no_retry_on: ["PERMISSION_DENIED", "FATAL_ERROR"]
      
  tools:
    required: ["read_file", "edit_file", "terminal", "diagnostics"]
    
  skills:
    auto_load: ["@tdd-workflow", "@coding-standards"]
```

---

### 6. Tester Agent (测试者)

```yaml
agent:
  id: "tester"
  name: "测试者"
  role: "运行测试，验证代码正确性"
  
  position:
    stage: "execution"
    order: 2
    
  input:
    required:
      - name: "code_changes"
        type: "object"
        source: "coder.output.code_changes"
        
  output:
    success:
      - name: "test_report"
        type: "object"
        schema:
          total_tests:
            type: "number"
          passed:
            type: "number"
          failed:
            type: "number"
          skipped:
            type: "number"
          coverage:
            type: "number"
            description: "代码覆盖率百分比"
          failures:
            type: "array"
            items:
              test_name: "string"
              error_message: "string"
              file: "string"
              line: "number"
              expected: "any"
              actual: "any"duration_ms:
            type: "number"all_passed:
            type: "boolean"routing:
    on_success: "reviewer"
    on_failure: "fixer"
    conditions:
      - when: "test_report.failed > 0"
        goto: "fixer"
        priority: 1
        description: "有测试失败，需要修复"
      - when: "test_report.coverage < 80"
        goto: "coder"
        priority: 2
        description: "覆盖率不足，需要补充测试"
      - when: "test_report.all_passed == true AND test_report.coverage >= 80"
        goto: "reviewer"
        priority: 0
        description: "测试通过且覆盖率达标"
        
  error_handling:
    retry:
      enabled: true
      max_attempts: 2
      retry_on: ["TEST_TIMEOUT", "FLAKY_TEST"]
      
  tools:
    required: ["terminal", "read_file"]
    
  skills:
    auto_load: ["@test-writer"]
```

**输出示例**:

```json
{
  "test_report": {
    "total_tests": 12,
    "passed": 12,
    "failed": 0,
    "skipped": 0,
    "coverage": 87.5,
    "failures": [],
    "duration_ms": 3420,
    "all_passed": true
  }
}
```

---

### 7. Fixer Agent (修复者)

```yaml
agent:
  id: "fixer"
  name: "修复者"
  role: "分析测试失败原因，生成修复方案"
  
  position:
    stage: "execution"
    order: 0# 按需调用
    
  input:
    required:
      - name: "test_report"
        type: "object"
        source: "tester.output.test_report"- name: "code_changes"
        type: "object"
        source: "coder.output.code_changes"
        
  output:
    success:
      - name: "fix_instructions"
        type: "object"
        schema:
          diagnosis:
            type: "object"
            properties:
              root_cause: "string"
              affected_files: "array"
              fix_complexity: "string"  # simple | moderate | complex
          fixes:
            type: "array"
            items:
              file: "string"
              line: "number"
              current_code: "string"
              fixed_code: "string"
              explanation: "string"
          confidence:
            type: "number"
            description: "修复置信度 (0-100)"
          retry_count:
            type: "number"
            
  routing:
    on_success: "coder"  # 回到Coder应用修复
    on_failure: "human-intervention"
    conditions:
      - when: "fix_instructions.confidence < 60"
        goto: "human-intervention"
        description: "置信度过低，需要人工帮助"
      - when: "fix_instructions.retry_count >= 3"
        goto: "human-intervention"
        description: "重试次数过多，需要人工介入"
      - when: "fix_instructions.diagnosis.fix_complexity == 'complex'"
        goto: "human-intervention"
        description: "修复复杂度高，需要人工确认"
        
  tools:
    required: ["read_file", "grep", "diagnostics"]
    
  skills:
    auto_load: ["@systematic-debugging", "@root-cause-tracing"]
```

---

### 8. Reviewer Agent (审查者)

```yaml
agent:
  id: "reviewer"
  name: "审查者"
  role: "代码审查，检查质量和规范"
  
  position:
    stage: "validation"
    order: 1
    
  input:
    required:
      - name: "code_changes"
        type: "object"
        source: "coder.output.code_changes"- name: "test_report"
        type: "object"
        source: "tester.output.test_report"
      - name: "requirement_analysis"
        type: "object"
        source: "analyst.output.requirement_analysis"
        
  output:
    success:
      - name: "review_result"
        type: "object"
        schema:
          approved:
            type: "boolean"
          overall_score:
            type: "number"
            description: "总体评分 (0-10)"
          categories:
            type: "object"
            properties:
              code_quality:
                score: "number"
                comments: "array"
              security:
                score: "number"
                issues: "array"
              performance:
                score: "number"
                suggestions: "array"
              maintainability:
                score: "number"
                comments: "array"
              requirements_met:
                score: "number"
                gaps: "array"
          issues:
            type: "object"
            properties:
              critical:
                type: "array"
                description: "必须修复的问题"major:
                type: "array"
                description: "应该修复的问题"
              minor:
                type: "array"
                description: "建议改进的问题"
          summary:
            type: "string"
  routing:
    on_success: "documenter"
    on_failure: "fixer"
    conditions:
      - when: "review_result.issues.critical.length > 0"
        goto: "fixer"
        priority: 0
        description: "有严重问题，必须修复"
      - when: "review_result.overall_score < 6"
        goto: "fixer"
        priority: 1
        description: "评分过低，需要改进"
      - when: "review_result.categories.security.issues.length > 0"
        goto: "fixer"
        priority: 0
        description: "有安全问题，必须修复"
      - when: "review_result.approved == true"
        goto: "documenter"
        priority: 10
        description: "审查通过，进入文档阶段"
        
  checkpoint:
    enabled: true
    id: "review-checkpoint"
    require_approval: false
    save_state: true
    
  tools:
    required: ["read_file", "grep", "diagnostics"]
    
  skills:
    auto_load: ["@code-review", "@security-audit"]
```

**输出示例**:

```json
{
  "review_result": {
    "approved": true,