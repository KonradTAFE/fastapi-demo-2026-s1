from pathlib import Path

from fastapi import FastAPI
from fastapi import Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="FastAPI Demo")

BASE_PATH = Path(__file__).resolve().parent

app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/css", StaticFiles(directory="static/css"), name="css")
app.mount("/js", StaticFiles(directory="static/js"), name="js")

TEMPLATES = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return TEMPLATES.TemplateResponse(
        request=request,
        name="pages/home.html" )

@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return TEMPLATES.TemplateResponse(
        request=request,
        name="pages/about.html" )

@app.get("/alerts", response_class=HTMLResponse)
async def alerts(request: Request):
    statuses = [
        {
            'name': 'DANGER', 'colour': 'zinc', 'bg': 'red',
            'logo': 'skull-crossbones', 'url': 'home',
            'heading': "Alert Type: Danger",
            'details': "It's dead Jim! Yep, we've had a major error!",
        },
        {
            'name': 'WARNING', 'colour': 'zinc', 'bg': 'amber',
            'logo': 'exclamation', 'url': 'home',
            'heading': "Alert Type: Warning",
            'details': "When something isn't quite broken, it's a warning.",
        },
        {
            'name': 'SUCCESS', 'colour': 'zinc', 'bg': 'green',
            'logo': 'check', 'url': 'home',
            'heading': "Alert Type: Success",
            'details': "The task completed successfully.",
        },
        {
            'name': 'QUESTION', 'colour': 'zinc', 'bg': 'teal',
            'logo': 'question', 'url': 'home',
            'heading': "Alert Type: Question",
            'details': "Want the user to answer a question, you may use this alert.",
        },
        {
            'name': 'INFO', 'colour': 'zinc', 'bg': 'sky',
            'logo': 'info', 'url': 'home',
            'heading': "Alert Type: Information",
            'details': "When you just want to tell the user something that is not an alert.",
        },
        {
            'name': 'PRIMARY', 'colour': 'zinc', 'bg': 'blue',
            'logo': 'thumbs-up', 'url': 'home',
            'heading': "Alert Type: Primary",
            'details': "A general primary alert message with details.",
        },
        {
            'name': 'DIRECTIVE', 'colour': 'zinc', 'bg': 'indigo',
            'logo': 'traffic-light', 'url': 'home',
            'heading': "Alert Type: Directive",
            'details': "When you need the user to do something, you could use this alert.",
        },
        {
            'name': 'SECONDARY', 'colour': 'zinc', 'bg': 'zinc',
            'logo': 'pencil', 'url': 'home',
            'heading': "Alert Type: Secondary",
            'details': "This is a general secondary alert and details.",
        },
    ]

    return TEMPLATES.TemplateResponse(
        request=request,
        name="pages/alerts.html",
        context={
            'user': [],
            'statuses': statuses
        }
    )

@app.get("/colours", response_class=HTMLResponse)
async def colours(request: Request):
    return TEMPLATES.TemplateResponse(
        request=request,
        name="pages/colours.html" )


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
