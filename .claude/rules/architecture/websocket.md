---
name: websocket
description: WebSocket 实时通信指南。当用户需要实现双向通信、实时推送、聊天功能、或使用 Socket.io/ws 等WebSocket 库时使用此技能。
triggers:
  - websocket
  - 实时通信
  - 双向通信
  - socket.io
  - ws
  - 长连接
  - 聊天
  - 推送
  - 实时更新
  - 即时通讯
---

# WebSocket 实时通信指南

> 🔌 WebSocket 双向通信设计与实现最佳实践

## 核心概念

### WebSocket vs HTTP

| 特性 | HTTP | WebSocket |
|------|------|-----------|
| 连接 | 短连接 | 长连接 |
| 方向 | 单向请求 | 双向通信 |
| 开销 | 每次请求头 | 一次握手 |
| 适用 | REST API | 实时应用 |

## 服务端实现

### Node.js (ws 库)

```typescript
import { WebSocketServer, WebSocket } from 'ws';

const wss = new WebSocketServer({ port: 8080 });

// 连接管理
const clients = new Map<string, WebSocket>();

wss.on('connection', (ws, req) => {
  const clientId = generateId();
  clients.set(clientId, ws);

  ws.on('message', (data) => {
    const message = JSON.parse(data.toString());
    handleMessage(clientId, message);
  });

  ws.on('close', () => {
    clients.delete(clientId);
  });

  ws.on('error', (error) => {
    console.error(`Client ${clientId} error:`, error);
  });
});

// 广播消息
function broadcast(message: object) {
  const data = JSON.stringify(message);
  clients.forEach((client) => {
    if (client.readyState === WebSocket.OPEN) {
      client.send(data);
    }
  });
}
```

### Socket.io 服务端

```typescript
import { Server } from 'socket.io';

const io = new Server(3000, {
  cors: { origin: '*' },
});

io.on('connection', (socket) => {
  console.log('Client connected:', socket.id);

  // 加入房间
  socket.on('join-room', (roomId) => {
    socket.join(roomId);
  });

  // 处理消息
  socket.on('message', (data) => {
    // 广播到房间
    socket.to(data.roomId).emit('message', data);
  });

  socket.on('disconnect', () => {
    console.log('Client disconnected:', socket.id);
  });
});
```

## 客户端实现

###原生 WebSocket

```typescript
class WebSocketClient {
  private ws: WebSocket | null = null;
  private reconnectAttempts = 0;
  private maxReconnects = 5;

  connect(url: string) {
    this.ws = new WebSocket(url);

    this.ws.onopen = () => {
      console.log('Connected');this.reconnectAttempts = 0;
    };

    this.ws.onmessage = (event) => {
      const data = JSON.parse(event.data);
      this.handleMessage(data);
    };

    this.ws.onclose = () => {
      this.reconnect(url);
    };
  }

  private reconnect(url: string) {
    if (this.reconnectAttempts < this.maxReconnects) {
      this.reconnectAttempts++;
      const delay = Math.min(1000 * 2 ** this.reconnectAttempts, 30000);
      setTimeout(() => this.connect(url), delay);
    }
  }

  send(message: object) {
    if (this.ws?.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify(message));
    }
  }
}
```

## 消息协议设计

```typescript
interface Message {
  type: 'chat' | 'notification' | 'presence' | 'ping';
  payload: unknown;
  timestamp: number;id: string;
}

// 心跳保活
setInterval(() => {
  ws.send(JSON.stringify({ type: 'ping' }));
}, 30000);
```

## 最佳实践

-✅ 实现心跳机制保持连接
- ✅ 指数退避重连策略
- ✅ 消息确认机制 (ACK)
- ✅ 房间/频道隔离
- ✅ 连接状态管理
- ✅ 错误处理和日志