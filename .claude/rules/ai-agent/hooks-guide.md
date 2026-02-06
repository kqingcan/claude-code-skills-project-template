---
name: hooks-guide
description: Claude Code Hooks 使用指南。当用户需要配置自动化钩子、在Claude 生命周期中执行脚本、或需要自定义 Claude Code 行为时使用此技能。
triggers:
  - hooks- 钩子
  - 自动化钩子
  - lifecycle
  - 生命周期
  - pre-commit
  - post-commit
  - claude hooks
  - 自定义行为
  - 脚本触发
---

# Claude Code Hooks Guide

Hooks 是 Claude Code 的强大 API，允许在 Claude 代理生命周期的不同阶段执行自定义脚本。

## 概述

Hooks 让你可以：
- 在特定事件触发时自动执行命令
- 集成外部工具和服务
- 自定义 Claude Code 的行为
- 实现质量检查和安全防护

## Hook 类型

| Hook | 触发时机 | 常见用途 |
|------|----------|----------|
| `PreToolUse` | 工具执行前 | 验证、拦截危险操作 |
| `PostToolUse` | 工具执行后 | 日志、通知、后处理 |
| `SessionStart` | 会话开始时 | 环境检查、上下文加载 |
| `SessionEnd` | 会话结束时 | 清理、报告生成 |
| `Notification` | 需要通知时 | 桌面通知、消息推送 |

## 配置文件

Hooks 配置在 `~/.claude/settings.json` 或项目级`.claude/settings.json`：

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "npm run lint --fix $CLAUDE_FILE_PATH"
          }
        ]
      }
    ]
  }
}
```

## 常用 Hook 示例

### 1. 自动格式化

文件写入后自动运行 Prettier：

```json
{
  "matcher": "Write",
  "hooks": [{
    "type": "command",
    "command": "npx prettier --write $CLAUDE_FILE_PATH"
  }]
}
```

### 2. 安全检查

阻止危险命令：

```json
{
  "matcher": "Bash",
  "hooks": [{
    "type": "command",
    "command": "echo $CLAUDE_TOOL_INPUT | grep -qE 'rm -rf|sudo' && exit 1 || exit 0"
  }]
}
```

### 3. 桌面通知

任务完成时发送通知：

```json
{
  "hooks": {
    "Notification": [{
      "type": "command",
      "command": "notify-send 'Claude Code' '$CLAUDE_MESSAGE'"
    }]
  }
}
```

### 4. TypeScript 类型检查

编辑 TS 文件后自动检查：

```json
{
  "matcher": "Write|Edit",
  "hooks": [{
    "type": "command",
    "command": "[[ $CLAUDE_FILE_PATH ==*.ts ]] && npx tsc --noEmit || true"
  }]
}
```

## 环境变量

Hook脚本可访问的环境变量：

|变量 | 说明 |
|------|------|
| `CLAUDE_FILE_PATH` | 当前操作的文件路径 |
| `CLAUDE_TOOL_NAME` | 触发的工具名称 |
| `CLAUDE_TOOL_INPUT` | 工具输入参数 |
| `CLAUDE_TOOL_OUTPUT` | 工具输出结果 |
| `CLAUDE_SESSION_ID` | 当前会话 ID |
| `CLAUDE_MESSAGE` | 通知消息内容 |

## 最佳实践

###✅ DO

- 保持 Hook 脚本简短快速
- 使用退出码控制流程 (0=继续, 非0=中止)
- 记录日志便于调试
- 测试 Hook 在各种场景下的行为

### ❌ DON'T

- 不要在 Hook 中执行耗时操作
- 不要忽略错误处理
- 不要硬编码敏感信息
- 不要创建无限循环

## 调试 Hooks

```bash
# 启用调试模式
claude --debug

# 查看 Hook 执行日志
tail -f ~/.claude/logs/hooks.log
```

## 参考资源

- [Claude Code Hooks SDK](https://github.com/johnlindquist/claude-hooks)
- [TypeScript Quality Hooks](https://github.com/bartolli/claude-code-typescript-hooks)