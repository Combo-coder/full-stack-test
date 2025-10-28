from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, 
                   allow_origin=["http://localhost:5173/"],
                   allow_method = [""], 
                   allow_headers = ["*"],
                   allow_credentials=True
                   )

@app.get("/")
async def home():
    return {"data": "welcome to the market"}