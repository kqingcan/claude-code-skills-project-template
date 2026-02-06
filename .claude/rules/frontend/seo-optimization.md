---
name: seo-optimization
description: SEO 优化指南。当用户需要进行搜索引擎优化、配置 Meta 标签、实现结构化数据、提升网站排名或优化收录时使用此技能。
triggers:
  - SEO
  - 搜索引擎优化
  - meta标签
  - 结构化数据
  - 网站排名
  - 收录优化
  - sitemap
  - robots.txt
  - open graph
  - schema.org
---

# SEO 优化指南

> 🔍 搜索引擎优化最佳实践

## 核心要素

### 1. Meta 标签

```html
<head>
  <title>页面标题 - 网站名称</title>
  <meta name="description" content="页面描述，150字符以内" />
  <meta name="keywords" content="关键词1,关键词2" />
  <link rel="canonical" href="https://example.com/page" />
</head>
```

### 2. Open Graph

```html
<meta property="og:title" content="分享标题" />
<meta property="og:description" content="分享描述" />
<meta property="og:image" content="https://example.com/image.jpg" />
<meta property="og:url" content="https://example.com/page" />
<meta property="og:type" content="website" />
```

### 3. 结构化数据

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "文章标题",
  "author": {
    "@type": "Person",
    "name": "作者名"
  },
  "datePublished": "2024-01-01"
}
</script>
```

## 技术 SEO

### URL 结构
-✅ `/products/blue-shoes`
- ❌ `/p?id=123`

### 性能优化
- 首屏加载 < 2.5s (LCP)
- 交互延迟 < 100ms (FID)
- 布局稳定 < 0.1(CLS)

### Sitemap

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://example.com/</loc>
    <lastmod>2024-01-01</lastmod>
    <priority>1.0</priority>
  </url>
</urlset>
```

## 检查清单

- [ ] 每页有唯一 title和 description
- [ ] 图片有 alt 属性
- [ ] 使用语义化 HTML
- [ ] 移动端友好
- [ ] HTTPS 启用
- [ ] 提交sitemap