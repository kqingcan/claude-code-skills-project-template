---
description: 为指定功能编写测试用例
---

# 测试编写命令

为指定的功能或模块编写全面的测试用例。

## 使用方式

```
/test [功能描述或文件路径]
```

## 测试策略

### 1. 分析目标

- 理解功能的核心逻辑
- 识别输入输出边界
- 确定依赖关系

### 2. 测试用例设计

#### 必测场景

| 类型 | 说明 |
|------|------|
|✅ Happy Path | 正常流程测试 |
| ❌ Error Path | 异常流程测试 |
| 🔲 Edge Cases | 边界条件测试 |
| 🔒 Security | 安全相关测试 |

#### 边界值分析

-最小值、最大值
- 空值、零值
- 边界值 ±1

### 3. 测试结构 (AAA 模式)

```javascript
test('功能_场景_预期结果', () => {
  // Arrange - 准备测试数据
  const input = ...;
  
  // Act - 执行被测方法
  const result = functionUnderTest(input);
  
  // Assert - 验证结果
  expect(result).toBe(expected);
});
```

## 输出格式

```markdown
## 测试计划

### 目标功能
[功能描述]

### 测试用例

#### 1. 正常流程
- test_xxx_withValidInput_returnsExpected

#### 2. 异常流程
- test_xxx_withInvalidInput_throwsError

#### 3. 边界条件
- test_xxx_withEmptyInput_returnsEmpty

### 测试代码
[完整的测试代码]
```

## 注意事项

- 先写测试，后写实现（TDD）
- 每个测试只验证一个行为
- 测试命名要清晰描述场景
- 避免测试实现细节，测试行为