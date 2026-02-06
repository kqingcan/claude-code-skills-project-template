# MCP Management（MCP 服务器管理）

> 管理 Model Context Protocol (MCP) 服务器 - 发现、分析和执行工具/提示/资源。

## 触发条件

当以下情况时激活此技能：
- 需要发现可用的 MCP 能力
- 过滤特定任务的MCP 工具
- 执行 MCP 工具
- 访问 MCP 提示/资源
- 实现 MCP 客户端功能

## 核心概念

### MCP 架构

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Claude    │────→│ MCP Client│────→│ MCP Server  │
│   (Host)    │←────│             │←────│   (Tools)   │
└─────────────┘     └─────────────┘
```

### 配置文件位置

```bash
# Claude Desktop
~/Library/Application Support/Claude/claude_desktop_config.json  # macOS
%APPDATA%\Claude\claude_desktop_config.json                      # Windows

# Claude Code
.claude/mcp.json  # 项目级别
~/.claude/mcp.json  # 全局级别
```

## 配置示例

### 基础配置

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/dir"]
    },
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_TOKEN": "${GITHUB_TOKEN}"
      }
    }
  }
}
```

### 多服务器配置

```json
{
  "mcpServers": {
    "database": {
      "command": "python",
      "args": ["-m", "mcp_server_sqlite", "database.db"]
    },
    "web": {
      "command": "node",
      "args": ["./mcp-servers/web-server.js"]
    },
    "custom": {
      "command": "uvx",
      "args": ["my-custom-mcp-server"]
    }
  }
}
```

## 服务器管理

### 发现可用工具

```typescript
// 列出所有 MCP 服务器的工具
async function discoverTools(client: MCPClient) {
  const servers = await client.listServers();
  
  for (const server of servers) {
    const tools = await client.listTools(server.name);
    console.log(`Server: ${server.name}`);
    tools.forEach(tool => {
      console.log(`  - ${tool.name}: ${tool.description}`);
    });
  }
}
```

### 智能工具选择

```typescript
// 根据任务选择合适的工具
function selectToolsForTask(task: string, availableTools: Tool[]): Tool[] {
  const taskKeywords = extractKeywords(task);
  
  return availableTools.filter(tool => {
    const toolKeywords = extractKeywords(tool.description);
    return hasOverlap(taskKeywords, toolKeywords);
  });
}
```

### 执行工具

```typescript
async function executeTool(
  client: MCPClient,
  serverName: string,
  toolName: string,
  args: Record<string, any>
) {
  try {
    const result = await client.callTool(serverName, toolName, args);
    return { success: true, data: result };
  } catch (error) {
    return { success: false, error: error.message };
  }
}
```

## 常用MCP 服务器

| 服务器 | 用途 | 安装命令 |
|--------|------|----------|
| filesystem | 文件操作 | `npx @modelcontextprotocol/server-filesystem` |
| github | GitHub API | `npx @modelcontextprotocol/server-github` |
| sqlite | SQLite 数据库 | `uvx mcp-server-sqlite` |
| postgres | PostgreSQL | `npx @modelcontextprotocol/server-postgres` |
| puppeteer | 浏览器自动化 | `npx @modelcontextprotocol/server-puppeteer` |
| slack | Slack 集成 | `npx @modelcontextprotocol/server-slack` |

## 调试技巧

### 检查服务器状态

```bash
# 查看 MCP 日志
tail -f ~/Library/Logs/Claude/mcp*.log

# 测试服务器连接
npx @modelcontextprotocol/inspector<server-command>
```

### 常见问题

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 服务器无响应 | 命令路径错误 | 检查 command 和 args |
| 权限错误 | 环境变量未设置 | 检查 env 配置 |
| 工具执行失败 | 参数格式错误 | 查看工具 schema |

## 最佳实践

### ✅ 推荐

- 使用环境变量存储敏感信息
- 为每个服务器设置合理的超时
- 实现错误重试机制
- 记录工具调用日志

### ❌ 避免

- 硬编码 API 密钥
- 同时启动过多服务器
- 忽略工具返回的错误

## 相关技能

- `@mcp-builder` - 构建 MCP 服务器
- `@api-design` - API 设计原则