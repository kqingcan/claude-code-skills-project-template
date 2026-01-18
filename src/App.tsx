import { useState } from 'react';

function App() {
  const [count, setCount] = useState(0);

  return (
    <div className="app">
      <header className="app-header">
        <h1>🚀 Vibe Coding Template</h1>
        <p>AI辅助开发项目模板</p>
      </header>

      <main className="app-main">
        <section className="demo-section">
          <h2>快速开始</h2>
          <p>编辑 <code>src/App.tsx</code> 并保存以查看更改。</p>

          <div className="counter">
            <button onClick={() => setCount((c) => c - 1)}>-</button>
            <span>{count}</span>
            <button onClick={() => setCount((c) => c + 1)}>+</button>
          </div>
        </section>

        <section className="features">
          <h2>特性</h2>
          <ul>
            <li>✅ TypeScript 严格模式</li>
            <li>✅ React 18 + Vite</li>
            <li>✅ ESLint + Prettier</li>
            <li>✅ Claude AI 配置集成</li>
          </ul>
        </section>
      </main>

      <footer className="app-footer">
        <p>Powered by Vibe Coding Template</p>
      </footer>
    </div>
  );
}

export default App;
