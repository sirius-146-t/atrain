from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="atrain")


class EchoRequest(BaseModel):
    message: str
    repeat: int = Field(default=1, ge=1, le=5)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/echo")
def echo(req: EchoRequest) -> dict[str, str]:
    parts = []
    for _ in range(req.repeat):
        parts.append(req.message)
    return {"reply": "".join(parts)}
