"""
Zabeyda — Travel Agency Web App
FastAPI + Jinja2
"""
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = FastAPI(title="Zabeyda")

# Статика и шаблоны
os.makedirs(os.path.join(BASE_DIR, "static"), exist_ok=True)
os.makedirs(os.path.join(BASE_DIR, "templates"), exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Заглушка туров — потом заменим на реальный парсинг
MOCK_TOURS = [
    {
        "hotel": "Jaz Neo Sharks Bay (4*)",
        "destination": "Хургада",
        "price": 414,
        "nights": 7,
        "meal_plan": "All Inclusive",
        "rating": 8.4,
        "departure_date": "02.04",
        "return_date": "09.04",
        "image": "https://www.delfiin.ee/h/5e/irhsb9/01.jpg",
        "url": "#",
    },
    {
        "hotel": "Rixos Premium Seagate (5*)",
        "destination": "Шарм-эль-Шейх",
        "price": 890,
        "nights": 7,
        "meal_plan": "Ultra All Inclusive",
        "rating": 9.0,
        "departure_date": "05.04",
        "return_date": "12.04",
        "image": "https://www.delfiin.ee/h/1a/abc123/01.jpg",
        "url": "#",
    },
    {
        "hotel": "Sunrise Royal Makadi (5*)",
        "destination": "Хургада",
        "price": 567,
        "nights": 7,
        "meal_plan": "All Inclusive",
        "rating": 9.0,
        "departure_date": "07.04",
        "return_date": "14.04",
        "image": "https://www.delfiin.ee/h/2b/def456/01.jpg",
        "url": "#",
    },
]


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "tours": MOCK_TOURS,
    })


@app.get("/tours", response_class=HTMLResponse)
async def tours(request: Request, destination: str = "all", nights: int = 0):
    filtered = MOCK_TOURS
    if destination != "all":
        filtered = [t for t in filtered if destination.lower() in t["destination"].lower()]
    if nights > 0:
        filtered = [t for t in filtered if t["nights"] == nights]
    return templates.TemplateResponse("index.html", {
        "request": request,
        "tours": filtered,
    })


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
