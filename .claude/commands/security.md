---
name: security
description: 执行安全扫描和漏洞检查
arguments:
  - name: scope
    description: 扫描范围 (deps/code/all)
    required: falsedefault: all
---

# 安全扫描

对项目进行全面的安全检查，范围：`$ARGUMENTS.scope`

## 执行步骤

### 1. 依赖漏洞扫描

```bash
# npm 审计
npm audit

# 详细报告
npm audit --json > security-report.json
```

检查项：
- [ ] 无高危漏洞 (high/critical)
- [ ] 中危漏洞已评估
- [ ] 过时依赖已更新

### 2. 代码安全检查

- [ ] 无硬编码密钥/密码
- [ ] 无SQL 注入风险
- [ ] 无 XSS 漏洞
- [ ] 输入验证完整
- [ ] 认证授权正确

### 3. 配置安全

- [ ] .env 文件已忽略
- [ ] 敏感配置使用环境变量
- [ ] 生产环境禁用调试模式
- [ ] CORS 配置正确

### 4. 常见漏洞模式

搜索以下危险模式：
- `eval(` - 代码注入
- `innerHTML` - XSS 风险
- `dangerouslySetInnerHTML` - React XSS
- 硬编码 API Key/Token

## 修复建议

发现问题后：
1. 评估风险等级
2. 制定修复计划
3. 更新依赖或修改代码
4. 重新扫描验证