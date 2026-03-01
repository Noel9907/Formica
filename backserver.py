from fastapi import FastAPI,Request

app = FastAPI()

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
async def hell():
    print("repplied hellow")
    return "hellow from backend"

