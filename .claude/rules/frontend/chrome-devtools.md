# Chrome DevTools（浏览器自动化与调试）

> 使用 Puppeteer CLI脚本进行浏览器自动化、调试和性能分析。

## 触发条件

当以下情况时激活此技能：
- 需要自动化浏览器操作
- 截取网页截图
- 分析页面性能
- 监控网络流量
- 网页抓取
- 表单自动化

## 核心能力

### 1. 页面截图

```typescript
import puppeteer from 'puppeteer';

async function screenshot(url: string, outputPath: string) {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  
  await page.setViewport({ width: 1920, height: 1080 });
  await page.goto(url, { waitUntil: 'networkidle0' });
  await page.screenshot({ path: outputPath, fullPage: true });
  
  await browser.close();
}
```

### 2. 性能分析

```typescript
async function analyzePerformance(url: string) {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  
  // 启用性能追踪
  await page.tracing.start({ path: 'trace.json' });
  await page.goto(url);
  await page.tracing.stop();
  
  // 获取性能指标
  const metrics = await page.metrics();
  const performance = await page.evaluate(() => 
    JSON.stringify(window.performance.timing)
  );
  
  await browser.close();
  return { metrics, performance };
}
```

### 3. 网络监控

```typescript
async function monitorNetwork(url: string) {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  
  const requests: any[] = [];
  
  page.on('request', req => {
    requests.push({
      url: req.url(),
      method: req.method(),
      type: req.resourceType()
    });
  });
  
  page.on('response', res => {
    console.log(`${res.status()} ${res.url()}`);
  });
  
  await page.goto(url);
  await browser.close();
  
  return requests;
}
```

### 4. 表单自动化

```typescript
async function fillForm(url: string, formData: Record<string, string>) {
  const browser = await puppeteer.launch({ headless: false });
  const page = await browser.newPage();
  
  await page.goto(url);
  
  for (const [selector, value] of Object.entries(formData)) {
    await page.type(selector, value);
  }
  
  await page.click('button[type="submit"]');
  await page.waitForNavigation();
  
  await browser.close();
}
```

## 常用操作

### 等待策略

```typescript
// 等待元素出现
await page.waitForSelector('.my-element');

// 等待导航完成
await page.waitForNavigation();

// 等待网络空闲
await page.goto(url, { waitUntil: 'networkidle0' });

// 等待特定时间
await page.waitForTimeout(1000);

// 等待函数返回 true
await page.waitForFunction(() => document.title === 'Expected Title');
```

### 元素交互

```typescript
// 点击
await page.click('#button');

// 输入文本
await page.type('#input', 'Hello World');

// 清空并输入
await page.$eval('#input', el => el.value = '');
await page.type('#input', 'New Value');

// 选择下拉框
await page.select('#dropdown', 'option-value');

// 上传文件
const input = await page.$('input[type="file"]');
await input.uploadFile('/path/to/file');
```

### 数据提取

```typescript
// 获取文本
const text = await page.$eval('.element', el => el.textContent);

// 获取属性
const href = await page.$eval('a', el => el.getAttribute('href'));

// 获取多个元素
const items = await page.$$eval('.item', els => 
  els.map(el => el.textContent)
);

// 执行自定义 JS
const data = await page.evaluate(() => {
  return {
    title: document.title,
    url: window.location.href
  };
});
```

## 调试技巧

### 1. 可视化调试

```typescript
const browser = await puppeteer.launch({
  headless: false,  // 显示浏览器
  slowMo: 100,      // 放慢操作
  devtools: true    // 打开开发者工具
});
```

### 2. 控制台日志

```typescript
page.on('console', msg => {
  console.log('PAGE LOG:', msg.text());
});

page.on('pageerror', err => {
  console.log('PAGE ERROR:', err.message);
});
```

### 3. 请求拦截

```typescript
await page.setRequestInterception(true);

page.on('request', req => {
  if (req.resourceType() === 'image') {
    req.abort();  // 阻止图片加载
  } else {
    req.continue();
  }
});
```

## 最佳实践

###✅ 推荐

- 使用 `waitForSelector` 而非固定延时
- 设置合理的超时时间
- 关闭不需要的资源加载
- 使用无头模式提高性能
- 正确处理错误和清理资源

### ❌ 避免

- 硬编码等待时间
- 忽略错误处理
- 不关闭浏览器实例
- 在生产环境使用有头模式

## 依赖安装

```bash
npm install puppeteer
# 或使用轻量版
npm install puppeteer-core
```

## 相关技能

- `@webapp-testing` - Web 应用测试
- `@performance-optimization` - 性能优化