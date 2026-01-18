# API 规范文档

> 📡 本文档定义项目的 API 设计规范和接口标准

## 基础信息

- **Base URL**: `https://api.example.com/v1`
- **协议**: HTTPS
- **格式**: JSON
- **编码**: UTF-8

## 认证方式

### Bearer Token

```
Authorization: Bearer <token>
```

### API Key

```
X-API-Key: <api_key>
```

## 通用响应格式

### 成功响应

```json
{
  "data": {
    // 响应数据
  },
  "meta": {
    "timestamp": "2024-01-15T10:30:00Z",
    "request_id": "req-123456"
  }
}
```

### 错误响应

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "人类可读的错误信息",
    "details": [
      {"field": "email", "message": "格式不正确"}
    ]
  }
}
```

## HTTP 状态码

| 状态码 | 含义 | 使用场景 |
|--------|------|----------|
| 200 | OK | GET/PUT/PATCH 成功 |
| 201 | Created | POST 创建成功 |
| 204 | No Content | DELETE 成功 |
| 400 | Bad Request | 请求参数错误 |
| 401 | Unauthorized | 未认证 |
| 403 | Forbidden | 无权限 |
| 404 | Not Found | 资源不存在 |
| 422 | Unprocessable | 业务验证失败 |
| 429 | Too Many Requests | 请求频率超限 |
| 500 | Server Error | 服务器错误 |

## 分页规范

### 请求参数

```
GET /users?page=1&per_page=20
```

### 响应格式

```json
{
  "data": [...],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 100,
    "total_pages": 5
  }
}
```

## 接口示例

### 用户模块

#### 获取用户列表

```
GET /users
```

**参数**:

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| page | int | 否 | 页码，默认 1 |
| per_page | int | 否 | 每页数量，默认 20 |
| status | string | 否 | 状态过滤 |

**响应**:

```json
{
  "data": [
    {
      "id": "123",
      "name": "张三",
      "email": "zhang@example.com",
      "created_at": "2024-01-15T10:30:00Z"
    }
  ],
  "pagination": {...}
}
```

#### 创建用户

```
POST /users
```

**请求体**:

```json
{
  "name": "张三",
  "email": "zhang@example.com",
  "password": "secure_password"
}
```

**响应**: `201 Created`

---

> 💡 **提示**: 根据项目实际 API 更新此文档