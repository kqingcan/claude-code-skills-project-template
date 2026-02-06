---
name: accessibility
description: 无障碍设计指南。当用户需要实现 Web 无障碍功能、符合 WCAG 标准、优化屏幕阅读器体验或实现键盘导航时使用此技能。
triggers:
  - 无障碍
  - accessibility
  - a11y
  - 屏幕阅读器
  - 键盘导航
  - WCAG
  - ARIA
  - 语义化HTML- screen reader
---

# 无障碍设计指南 (Accessibility)

> ♿ Web 无障碍 (a11y) 设计与实现最佳实践

## 核心原则 (POUR)

| 原则 | 说明 |
|------|------|
| **Perceivable** | 可感知：内容可被所有用户感知 |
| **Operable** | 可操作：界面可通过多种方式操作 |
| **Understandable** | 可理解：内容和操作易于理解 |
| **Robust** | 健壮性：兼容各种辅助技术 |

## 语义化 HTML

```html
<!-- ✅ 正确：使用语义化标签 -->
<header>
  <nav aria-label="主导航">
    <ul>
      <li><a href="/">首页</a></li></ul>
  </nav>
</header>
<main>
  <article>
    <h1>文章标题</h1>
    <p>内容...</p>
  </article>
</main>
<footer>页脚内容</footer>

<!-- ❌ 错误：滥用 div -->
<div class="header">
  <div class="nav">...</div>
</div>
```

## ARIA 属性

### 常用 ARIA 属性

```html
<!-- 标签 -->
<button aria-label="关闭对话框">×</button>

<!-- 描述 -->
<input aria-describedby="hint" />
<span id="hint">密码至少8位</span>

<!-- 状态 -->
<button aria-expanded="false">展开菜单</button>
<div aria-hidden="true">装饰性内容</div>

<!-- 实时区域 -->
<div aria-live="polite">动态更新内容</div>
```

## 键盘导航

```typescript
// 焦点管理
function handleKeyDown(e: KeyboardEvent) {
  switch (e.key) {
    case 'Tab':
      // 默认行为，无需处理
      break;
    case 'Escape':
      closeModal();
      break;
    case 'Enter':
    case ' ':
      activateItem();
      break;
    case 'ArrowDown':
      focusNextItem();
      e.preventDefault();
      break;}
}

// 焦点陷阱 (Modal)
function trapFocus(element: HTMLElement) {
  const focusable = element.querySelectorAll(
    'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
  );
  const first = focusable[0] as HTMLElement;
  const last = focusable[focusable.length - 1] as HTMLElement;

  element.addEventListener('keydown', (e) => {
    if (e.key === 'Tab') {
      if (e.shiftKey && document.activeElement === first) {
        last.focus();
        e.preventDefault();
      } else if (!e.shiftKey && document.activeElement === last) {
        first.focus();
        e.preventDefault();
      }
    }
  });
}
```

## 颜色对比度

```css
/* WCAG AA 标准：4.5:1 (正文), 3:1 (大文本) */
:root {
  --text-primary: #1a1a1a;    /* 对比度 > 4.5:1 */
  --text-secondary: #595959;
  --bg-primary: #ffffff;
}

/* 不仅依赖颜色传达信息 */
.error {
  color: #d32f2f;
  border-left: 4px solid #d32f2f; /* 额外视觉提示 */
}
.error::before {
  content: "⚠ ";/* 图标提示 */
}
```

## 表单无障碍

```html
<form>
  <div>
    <label for="email">邮箱地址 *</label>
    <input 
      id="email" 
      type="email" 
      required
      aria-required="true"
      aria-describedby="email-error"/>
    <span id="email-error" role="alert" aria-live="assertive">
      请输入有效的邮箱地址
    </span>
  </div>
</form>
```

## 检查清单

### 基础要求
- [ ] 所有图片有alt 属性
- [ ] 表单控件有关联 label
- [ ] 颜色对比度符合 WCAG AA
- [ ] 可通过键盘完成所有操作
- [ ] 页面有正确的标题层级

### 进阶要求
- [ ]跳过导航链接
- [ ] 焦点可见且清晰
- [ ] 动态内容使用 aria-live
- [ ] 模态框有焦点陷阱
- [ ] 支持缩放至 200%

## 测试工具

- **axe DevTools**: 浏览器扩展
- **Lighthouse**: Chrome 内置
- **NVDA/VoiceOver**: 屏幕阅读器测试
- **eslint-plugin-jsx-a11y**: 代码检查