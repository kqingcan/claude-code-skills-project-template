---
name: artifacts-builder
description: HTML Artifacts 构建技能。用于创建精美的、多组件的 HTML artifacts，使用现代前端技术（React、Tailwind CSS、shadcn/ui）。当用户需要创建交互式 UI 组件、数据可视化、或独立的 Web 应用片段时使用此技能。
triggers:
  - artifacts
  - html组件
  - react组件
  - 交互式UI
  - 可视化
  - dashboard
  - 仪表盘
  - 数据可视化
  - chart
  - 图表
  - tailwind
  - shadcn
  - web组件
  - UI片段
---

# Artifacts 构建技能 (Artifacts Builder)

## 概述

本技能用于创建高质量的 HTML artifacts，包括交互式 UI 组件、数据可视化、仪表板等。使用现代前端技术栈确保最佳的用户体验。

## 技术栈

### 核心技术
- **React 18**: 组件化开发
- **Tailwind CSS**: 实用优先的样式
- **shadcn/ui**: 高质量 UI 组件库
- **Lucide Icons**: 图标库

### 可选增强
- **Recharts**: 数据可视化
- **Framer Motion**: 动画效果
- **React Hook Form**: 表单处理

## 设计原则

### 1. 视觉层次
- 使用大小、颜色、间距建立层次
- 重要信息突出显示
- 保持视觉平衡

### 2. 响应式设计
- 移动优先
- 使用 Tailwind 断点
- 灵活的布局系统

### 3. 可访问性
- 语义化 HTML
- 适当的 ARIA 标签
- 键盘导航支持

## 组件模板

### 基础卡片组件

```jsx
const Card = ({ title, children, className = "" }) => (
  <div className={`bg-white rounded-lg shadow-md p-6 ${className}`}>
    {title && (
      <h3 className="text-lg font-semibold mb-4">{title}</h3>
    )}
    {children}
  </div>
);
```

### 数据统计卡片

```jsx
const StatCard = ({ label, value, change, icon: Icon }) => (
  <div className="bg-white rounded-lg shadow p-6">
    <div className="flex items-center justify-between">
      <div>
        <p className="text-sm text-gray-500">{label}</p>
        <p className="text-2xl font-bold mt-1">{value}</p>{change && (
          <p className={`text-sm mt-1 ${
            change > 0 ? 'text-green-500' : 'text-red-500'
          }`}>
            {change > 0 ? '↑' : '↓'} {Math.abs(change)}%
          </p>
        )}
      </div>
      {Icon && (
        <div className="p-3 bg-blue-100 rounded-full">
          <Icon className="w-6 h-6 text-blue-600" />
        </div>
      )}
    </div>
  </div>
);
```

### 列表组件

```jsx
const List = ({ items, renderItem }) => (
  <ul className="divide-y divide-gray-200">
    {items.map((item, index) => (
      <li key={index} className="py-3">
        {renderItem(item)}
      </li>
    ))}
  </ul>
);
```

## 布局模式

### 仪表板布局

```jsx
const DashboardLayout = ({ children }) => (
  <div className="min-h-screen bg-gray-100">
    <header className="bg-white shadow">
      <div className="max-w-7xl mx-auto px-4 py-4">
        <h1 className="text-xl font-bold">Dashboard</h1>
      </div>
    </header>
    <main className="max-w-7xl mx-auto px-4 py-6">
      {children}
    </main>
  </div>
);
```

### 网格布局

```jsx
const Grid = ({ cols = 3, gap = 4, children }) => (
  <div className={`grid grid-cols-1 md:grid-cols-${cols} gap-${gap}`}>
    {children}
  </div>
);
```

## 工作流程

### Phase 1: 需求分析
```
1. 确定 artifact 类型和用途
2. 识别核心功能和交互
3. 确定数据结构
4. 选择合适的组件
```

### Phase 2: 结构设计
```
1. 设计组件层次
2. 规划状态管理
3. 定义 props 接口
4. 确定布局方案
```

### Phase 3: 实现
```
1. 创建基础结构
2. 实现核心组件
3. 添加样式
4. 实现交互逻辑
```

### Phase 4: 优化
```
1. 响应式适配
2. 性能优化
3. 可访问性检查
4. 代码清理
```

## 最佳实践

### ✅ DO
- 使用语义化的组件命名
- 保持组件小而专注
- 使用 Tailwind 的设计系统
- 添加适当的加载状态
- 处理空状态和错误状态

### ❌ DON'T
- 不要内联过多样式
- 不要忽略移动端体验
- 不要硬编码颜色值
- 不要忽略边界情况

## 常见 Artifact 类型

### 1. 数据仪表板
- 统计卡片
- 图表组件
- 数据表格

### 2. 表单界面
- 输入组件
- 验证反馈
- 提交状态

### 3. 列表/卡片视图
- 筛选排序
- 分页
- 详情展开

### 4. 交互式工具
- 计算器
- 转换器
- 配置器

## 与其他技能集成

- **@frontend-design**: UI/UX 设计原则
- **@test-writer**: 组件测试
- **@doc-generator**: 组件文档

---

> 💡 **提示**: 创建 artifact 时，先从最小可用版本开始，逐步添加功能和优化。