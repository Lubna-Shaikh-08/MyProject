from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.routes import router
from app.db.init_db import init_db

app = FastAPI(title="Employee Management System")

@app.on_event("startup")
def startup():
    init_db()   # ✅ auto-create table

app.include_router(router)

# ✅ Serve frontend files
app.mount("/", StaticFiles(directory="app/frontend", html=True), name="frontend")