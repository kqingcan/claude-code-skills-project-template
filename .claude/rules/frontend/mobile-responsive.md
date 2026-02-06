---
name: mobile-responsive
description: 移动端适配指南。当用户需要实现响应式设计、移动端优化、Media Query 断点设计或触摸交互时使用此技能。
triggers:
  - 移动端适配
  - 响应式设计
  - responsive
  - media query
  - 断点设计
  - 移动优先
  - mobile first
  - 触摸交互
  - 自适应布局
---

# 移动端适配指南

> 📱 响应式设计与移动端优化最佳实践

## 核心原则

### 1. 移动优先 (Mobile First)

```css
/* 基础样式 - 移动端*/
.container {
  padding: 1rem;
}

/* 平板 */
@media (min-width: 768px) {
  .container {
    padding: 2rem;
  }
}

/* 桌面 */
@media (min-width: 1024px) {
  .container {
    padding: 3rem;
    max-width: 1200px;
  }
}
```

### 2. 断点设计

```css
:root {
  --breakpoint-sm: 640px;
  --breakpoint-md: 768px;
  --breakpoint-lg: 1024px;
  --breakpoint-xl: 1280px;
}
```

## 视口配置

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
```

## 响应式布局

### Flexbox

```css
.flex-container {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}

.flex-item {
  flex: 1 1 100%; /* 移动端全宽 */
}

@media (min-width: 768px) {
  .flex-item {
    flex: 1 1 calc(50% - 0.5rem);
  }
}
```

### Grid

```css
.grid {
  display: grid;
  gap: 1rem;
  grid-template-columns: 1fr;
}

@media (min-width: 768px) {
  .grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 1024px) {
  .grid {
    grid-template-columns: repeat(3, 1fr);
  }
}
```

## 触摸交互

```css
/* 触摸目标最小 44x44px */
.touch-target {
  min-width: 44px;
  min-height: 44px;
  padding: 12px;
}

/* 禁用 hover 效果在触摸设备 */
@media (hover: none) {
  .button:hover {
    background: inherit;
  }
}
```

## 图片响应式

```html
<picture>
  <source media="(min-width: 1024px)" srcset="large.jpg" />
  <source media="(min-width: 768px)" srcset="medium.jpg" />
  <img src="small.jpg" alt="描述" loading="lazy" />
</picture>
```

## 检查清单

- [ ] 设置正确的 viewport meta
- [ ] 使用相对单位 (rem, %, vw)
- [ ] 触摸目标足够大
- [ ] 文字可读 (最小 16px)
- [ ] 测试主流设备尺寸
- [ ] 横屏模式适配