from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

from app.database import init_db, get_connection

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "llama3.2:1b"


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Local AI CRUD API", lifespan=lifespan)
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AskRequest(BaseModel):
    prompt: str


class UpdateRequest(BaseModel):
    prompt: str
    response: str


class HistoryItem(BaseModel):
    id: int
    prompt: str
    response: str


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "online"}


# CREATE: Ask Ollama and save to SQLite
@app.post("/ai/ask", response_model=HistoryItem)
async def ask_ai(request: AskRequest):
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            res = await client.post(
                OLLAMA_URL,
                json={
                    "model": MODEL_NAME,
                    "prompt": request.prompt,
                    "stream": False,
                },
            )
            res.raise_for_status()
            ai_reply = res.json().get("response", "").strip()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ollama error: {str(e)}")

    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO history (prompt, response) VALUES (?, ?)",
        (request.prompt, ai_reply),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return HistoryItem(id=new_id, prompt=request.prompt, response=ai_reply)


# READ ALL: Get all saved chats
@app.get("/history", response_model=list[HistoryItem])
def get_all_history():
    conn = get_connection()
    rows = conn.execute("SELECT id, prompt, response FROM history ORDER BY id DESC").fetchall()
    conn.close()
    return [HistoryItem(id=r["id"], prompt=r["prompt"], response=r["response"]) for r in rows]


# READ ONE: Get a single chat by ID
@app.get("/history/{item_id}", response_model=HistoryItem)
def get_history_item(item_id: int):
    conn = get_connection()
    row = conn.execute("SELECT id, prompt, response FROM history WHERE id = ?", (item_id,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Item not found")
    return HistoryItem(id=row["id"], prompt=row["prompt"], response=row["response"])


# UPDATE: Edit a saved chat
@app.put("/history/{item_id}", response_model=HistoryItem)
def update_history_item(item_id: int, request: UpdateRequest):
    conn = get_connection()
    cursor = conn.execute(
        "UPDATE history SET prompt = ?, response = ? WHERE id = ?",
        (request.prompt, request.response, item_id),
    )
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return HistoryItem(id=item_id, prompt=request.prompt, response=request.response)


# DELETE: Remove a saved chat
@app.delete("/history/{item_id}")
def delete_history_item(item_id: int):
    conn = get_connection()
    cursor = conn.execute("DELETE FROM history WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": f"Deleted item {item_id}"}
