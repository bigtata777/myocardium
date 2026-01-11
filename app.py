from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from controller import predict_from_request

app = FastAPI(title="CardioGuard AI")

templates = Jinja2Templates(directory="templates")


# Vista principal
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# Endpoint de predicción
@app.post("/predict")
async def predict(payload: dict):
    try:
        result = predict_from_request(payload)
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(
            status_code=400,
            content={"error": str(e)}
        )
