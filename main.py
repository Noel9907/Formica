from fastapi import FastAPI,Request
import requests
import uvicorn

app = FastAPI()
backendurl="http://127.0.0.1:8000"

@app.middleware("http")
async def logReq(request:Request,call_next):
        print("method : ",request.method)
        print("path : ",request.url.path)
        print("Host: ",request.headers.get("host"))
        print("user-agent :",request.headers.get("user-agent"))
        print("Accept :",request.headers.get("accept"))


        response = await call_next(request)
        print(f"Completed with status: {response.status_code}")
        return response
        

@app.get("/")
async def forward():
      try:
        response = requests.get(backendurl)
        res = response.text
      except Exception as e:
            print(e)
      return res

if __name__=="__main__":
       uvicorn.run("main:app",host="0.0.0.0",port=8001,reload=True)