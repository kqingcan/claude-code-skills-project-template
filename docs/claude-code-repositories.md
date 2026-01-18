# Claude Code 优秀仓库参考指南

> 本文档整理了 Claude Code 生态系统中最具价值的开源仓库，为开发者提供技能库、配置规范和最佳实践的参考。

---

## 📚 核心仓库概览

| 仓库 | Stars | 定位 | 主要内容 |
|------|-------|------|----------|
| [anthropics/skills](https://github.com/anthropics/skills) | 37.9k ⭐ | 官方技能库 | Agent Skills 规范、文档处理技能 |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 20k ⭐ | 生态索引 | Commands、Workflows、Hooks、工具链 |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 17.9k ⭐ | 技能精选 | 分类技能集合、MCP 集成 |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 552 ⭐ | 生产级技能 | 48个专业技能包、Python CLI 工具 |

---

## 1️⃣ anthropics/skills (官方仓库)

### 仓库信息
- **地址**: https://github.com/anthropics/skills
- **Stars**: 37.9k
- **维护者**: Anthropic 官方
- **许可证**: Apache2.0 (部分 source-available)

### 核心内容

#### 目录结构
```
skills/           # 技能示例
├── docx/         # Word 文档处理
├── pdf/          # PDF 文档处理
├── pptx/         # PowerPoint 处理
├── xlsx/         # Excel 表格处理
└── ...# 其他创意/技术技能
spec/# Agent Skills 规范
template/         # 技能模板
```

#### 技能分类
- **文档处理**: docx、pdf、pptx、xlsx (Claude 内置能力的底层实现)
- **创意设计**: 艺术、音乐、设计相关技能
- **技术开发**: Web 应用测试、MCP 服务器生成
- **企业工作流**: 通信、品牌等

### 安装方式

```bash
# Claude Code 插件安装
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
/plugin install example-skills@anthropic-agent-skills
```

### 技能模板规范

```yaml
---
name: my-skill-name
description: A clear description of what this skill does and when to use it
---

# My Skill Name

[Instructions for Claude]

## Examples
- Example usage1
- Example usage 2

## Guidelines
- Guideline 1
- Guideline 2
```

---

## 2️⃣ hesreallyhim/awesome-claude-code

### 仓库信息
- **地址**: https://github.com/hesreallyhim/awesome-claude-code
- **Stars**: 20k
- **定位**: Claude Code 生态系统的权威索引
- **许可证**: CC BY-NC-ND 4.0

### 资源分类

#### 🤖 Agent Skills
| 技能 | 作者 | 说明 |
|------|------|------|
| Superpowers | Jesse Vincent | 软件工程核心能力包 (规划、测试、调试) |
| Context Engineering Kit | Vlad Goncharov | 高级上下文工程技术 |
| TÂCHES | TÂCHES | 子代理、技能、命令集合 |
| Web Assets Generator | Alon Wolenitz | 生成 favicon、PWA 图标、OG 图片 |

#### 🧠 Workflows & Knowledge Guides
| 工作流 | 说明 |
|--------|------|
| AB Method | 规范驱动的增量任务工作流 |
| Agentic Workflow Patterns | Anthropic 代理模式集合 |
| RIPER Workflow | Research-Innovate-Plan-Execute-Review流程 |
| Simone | 项目管理工作流系统 |

#### 🧰 Tooling
| 工具 | 说明 |
|------|------|
| Claude Squad | 多Claude Code 实例管理 |
| Claude Swarm | Claude Code 代理集群 |
| cc-tools | Go 实现的高性能 hooks 和工具 |
| crystal | Claude Code 桌面应用 |

####🪝 Hooks
| Hook | 说明 |
|------|------|
| TDD Guard | 监控文件操作，阻止违反TDD 原则的更改 |
| TypeScript Quality Hooks | TS 编译、ESLint、Prettier 集成 |
| Claudio | 为 Claude Code 添加系统声音 |

#### 🔪 Slash Commands (精选)
| 命令 | 用途 |
|------|------|
| /commit | 生成规范的 commit message |
| /tdd | TDD 红绿重构循环 |
| /code_analysis | 代码分析菜单 |
| /context-prime | 项目上下文初始化 |
| /create-pr | 自动化PR 创建 |

---

## 3️⃣ ComposioHQ/awesome-claude-skills

### 仓库信息
- **地址**: https://github.com/ComposioHQ/awesome-claude-skills
- **Stars**: 17.9k
- **定位**: 实用Claude Skills 精选列表
- **许可证**: Apache 2.0

### 技能分类

#### 📄 Document Processing
- `docx` - Word 文档创建、编辑、分析
- `pdf` - PDF 提取、合并、注释
- `pptx` - 幻灯片读取、生成、调整
- `xlsx` - 电子表格操作、公式、图表

#### 💻 Development & Code Tools
| 技能 | 说明 |
|------|------|
| artifacts-builder | 多组件 HTML artifacts 构建 |
| mcp-builder | MCP 服务器创建指南 |
| webapp-testing | Playwright Web 应用测试 |
| skill-creator | 技能创建指南 |
| test-driven-development | TDD 工作流 |
| software-architecture | Clean Architecture、SOLID 原则 |
| subagent-driven-development | 子代理驱动开发 |
| prompt-engineering | 提示工程技术 |

#### 📊 Data & Analysis
- `postgres` - PostgreSQL 安全查询
- `root-cause-tracing` - 错误根因追踪
- CSV Data Summarizer - CSV 数据分析

#### 💼 Business & Marketing
- Brand Guidelines - 品牌视觉标准
- Competitive Ads Extractor - 竞品广告分析
- Lead Research Assistant - 潜在客户研究
- Internal Comms - 内部沟通文档

#### ✍️ Communication & Writing
- Content Research Writer - 内容研究写作
- Meeting Insights Analyzer - 会议洞察分析
- brainstorming - 头脑风暴结构化

#### 🎨 Creative & Media
- Canvas Design - 视觉艺术创作
- Image Enhancer - 图像质量增强
- Video Downloader - 视频下载
- Theme Factory - 主题工厂

####📁 Productivity & Organization
- File Organizer - 智能文件整理
- Invoice Organizer - 发票整理
- kaizen - 持续改进方法论

### 安装方式

```bash
# 放置到 Claude Code skills 目录
mkdir -p ~/.config/claude-code/skills/
cp -r skill-name ~/.config/claude-code/skills/
```

---

## 4️⃣ alirezarezvani/claude-skills

### 仓库信息
- **地址**: https://github.com/alirezarezvani/claude-skills
- **Stars**: 552
- **定位**: 生产级技能库(Your Agentic Startup Kit)
- **许可证**: MIT

### 核心特点
- ✅ **48个生产就绪技能**
- ✅ **68+ Python CLI 工具**
- ✅ **角色化技能包**
- ✅ **企业级分层架构**

### 技能包分类

#### 📣 Marketing Skills (5个)
| 技能 | 说明 | 工具 |
|------|------|------|
| Content Creator | 品牌声音分析、SEO 优化 | brand_voice_analyzer.py, seo_optimizer.py |
| Marketing Demand & Acquisition | 多渠道需求生成 | cac_calculator.py |
| Marketing Strategy & PMM | 产品营销、GTM 策略 | - |
| App Store Optimization | ASO 优化 | - |
| Social Media Analyzer | 社交媒体分析 | campaign_metrics_calculator.py |

#### 👔 C-Level Advisory (2个)
| 技能 | 说明 | 工具 |
|------|------|------|
| CEO Advisor | 战略规划、财务建模 | strategy_analyzer.py, financial_scenario_analyzer.py |
| CTO Advisor | 技术债务、团队扩展 | tech_debt_analyzer.py, team_scaling_calculator.py |

#### 📦 Product Team (5个)
| 技能 | 说明 | 工具 |
|------|------|------|
| Product Manager Toolkit | RICE 优先级、用户访谈分析 | rice_prioritizer.py, customer_interview_analyzer.py |
| Agile Product Owner | 用户故事生成、Sprint 规划 | user_story_generator.py |
| Product Strategist | OKR 级联、战略规划 | okr_cascade_generator.py |
| UX Researcher Designer | 用户画像、旅程图 | persona_generator.py |
| UI Design System | 设计令牌、组件架构 | design_token_generator.py |

#### 🛠️ Engineering Team (13个)
| 技能 | 说明 |
|------|------|
| Senior Software Architect | 架构设计、技术决策 |
| Senior Frontend Engineer | React/Next.js 开发 |
| Senior Backend Engineer | API 设计、数据库优化 |
| Senior Fullstack Engineer | 端到端开发 |
| Senior QA Testing Engineer | 测试自动化 |
| Senior DevOps Engineer | CI/CD、IaC |
| Senior SecOps Engineer | 安全运维 |
| Code Reviewer | PR 分析、代码质量 |
| AWS Solution Architect | AWS 架构设计 |
| Microsoft365 Tenant Manager | M365 管理 |
| TDD Guide | 测试驱动开发 |
| Tech Stack Evaluator | 技术栈评估 |

####📋 Project Management (6个)
- Senior PM Expert
- Scrum Master Expert
- Atlassian Jira Expert
- Atlassian Confluence Expert
- Atlassian Administrator
- Atlassian Template Creator

####🏥RA/QM Team (12个)
-监管事务、质量管理、ISO 13485、FDA、MDR 等

### 安装方式

```bash
# 方式1: Claude Code 插件
/plugin marketplace add alirezarezvani/claude-skills
/plugin install engineering-skills@claude-code-skills

# 方式2: 通用安装器
npx ai-agent-skills install alirezarezvani/claude-skills

# 方式3: 手动克隆
git clone https://github.com/alirezarezvani/claude-skills.git
```

---

## 🔗 相关资源

### 官方文档
- [Claude Code 文档](https://docs.anthropic.com/claude-code)
- [Agent Skills 规范](https://agentskills.io)
- [MCP 协议](https://modelcontextprotocol.io)

### 社区资源
- [Claude Community](https://community.anthropic.com)
- [Skills Marketplace](https://claude.ai/skills)

### 工具链
- [MCP Servers](https://github.com/modelcontextprotocol/servers)
- [Claude Code GitHub Actions](https://github.com/anthropics/claude-code-action)

---

## 📝 最佳实践总结

### 技能开发
1. **SKILL.md 必须包含**: name、description (语义触发关键)
2. **使用 allowed-tools**: 限制技能权限，遵循最小权限原则
3. **提供 Few-Shot 示例**: 明确输入输出格式
4. **分步骤指令**: 将复杂任务分解为原子操作

### 配置管理
1. **CLAUDE.md 精简**: 控制在 500 行以内
2. **渐进式披露**: 使用 `@` 引用外部文档
3. **符号链接**: 实现跨工具配置统一

### 上下文工程
1. **避免 Dump All**: 精准加载所需文件
2. **使用 /drop**: 及时清理无关上下文
3. **Token 经济**: 优化 Context Window 使用

---

>📅 最后更新: 2025年1月
> 
> 💡 建议定期同步这些仓库的更新，保持工具链的先进性