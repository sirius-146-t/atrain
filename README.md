# atrain

## 本地运行

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

健康检查：<http://127.0.0.1:8000/health>，应返回 `{"status":"ok"}`。

接口文档：<http://127.0.0.1:8000/docs>。