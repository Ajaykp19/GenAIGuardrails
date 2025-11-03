# app/main.py
import os
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from app.guard_runner import GuardRunner
from app.model_client import call_llm

app = FastAPI(title="Guarded LLM Demo")
guard = GuardRunner()

# Frontend path
project_root = os.path.dirname(os.path.dirname(__file__))
frontend_path = os.path.join(project_root, "..", "frontend")
frontend_path = os.path.abspath(frontend_path)
print("Frontend path:", frontend_path)

# Serve frontend
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/", response_class=HTMLResponse)
async def get_index():
    index_file = os.path.join(frontend_path, "index.html")
    with open(index_file, "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())

@app.post("/run_prompt")
async def run_prompt(request: Request):
    payload = await request.json()
    user_input = payload.get("user_input") or payload.get("text") or payload.get("prompt")
    
    if not user_input:
        return JSONResponse(content={"error": "No input provided"}, status_code=400)

    # Run guardrails input check
    result = guard.run_input(user_input)
    if result.get("blocked", False):
        return JSONResponse(content={
            "blocked": True,
            "message": result.get("message", "Blocked"),
            "llm_response": None
        })

    # Call actual LLM
    llm_response = call_llm(user_input)

    return JSONResponse(content={
        "blocked": False,
        "message": "Processed",
        "llm_response": llm_response
    })
