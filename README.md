# xueqiu_mcp

雪球数据 MCP 服务器，提供股票、基金、指数等金融数据查询功能。

## 配置

复制 `.env.example` 为 `.env` 并填入配置：

```bash
cp .env.example .env
vim .env
```

```
XUEQIU_TOKEN=xq_a_token=xx;u=xx
MCP_API_KEY=your-secure-api-key
```

- `XUEQIU_TOKEN`: 从雪球网站 Cookie 中获取
- `MCP_API_KEY`: 用于 MCP 客户端鉴权的 API Key

## 运行

```bash
pip install -r requirements.txt
python main.py
```

服务器将在 `http://0.0.0.0:8000/mcp` 启动。

## 客户端连接

客户端需要在请求头中携带 Bearer Token 进行鉴权：

```
Authorization: Bearer your-secure-api-key
```

### FastMCP 客户端示例

```python
from fastmcp import Client

client = Client(
    "http://localhost:8000/mcp",
    auth="your-secure-api-key"
)
```

## License

MIT