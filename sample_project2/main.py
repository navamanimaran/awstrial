from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import random

app = FastAPI()
templates = Jinja2Templates(directory=".")

SECRET_NUMBER = random.randint(1, 10)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )
@app.get("/game", response_class=HTMLResponse)
def game_home(request: Request):
    return templates.TemplateResponse(
        "game.html",
        {"request": request}
    )
@app.get("/tic", response_class=HTMLResponse)
def tictactoe_game(request: Request):
    return templates.TemplateResponse(
        "tic.html",
        {"request": request}
    )

@app.post("/game", response_class=HTMLResponse)
def guess_number(request: Request, guess: int = Form(...)):
    if guess == SECRET_NUMBER:
        result = "🎉 Correct! You won!"
    else:
        result = "❌ Wrong! Try again."

    return templates.TemplateResponse(
        "game.html",
        {"request": request, "result": result}
    )
