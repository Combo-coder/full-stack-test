from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, 
                   allow_origins=["http://localhost:5173"],
                   allow_methods = ["*"], 
                   allow_headers = ["*"],
                   allow_credentials=True
                   )


@app.get("/")
async def home():
    return {"brand": "welcome to the market", "slogan" : "retrouvez tous vos désirs ici" }