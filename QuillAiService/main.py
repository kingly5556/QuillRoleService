from fastapi import FastAPI
from routers import analys_rout
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # หรือใส่ ["http://localhost:xxxx"] ให้จำกัด origin
    allow_credentials=True,
    allow_methods=["*"],  # ต้องรวม OPTIONS
    allow_headers=["*"],
)

app.include_router(analys_rout.router, prefix="/api")
