
from fastapi import FastAPI, Depends, HTTPException, Request, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from models import Article, Message
from database import SessionLocal, init_db

app = FastAPI()

# Initialiser la base de données
init_db()

# Montage des fichiers statiques
app.mount("/static", StaticFiles(directory="../frontend/static"), name="static")
templates = Jinja2Templates(directory="../frontend")

# Dépendance pour la session DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Endpoints pour les articles
@app.get("/api/articles")
async def get_articles(db: Session = Depends(get_db)):
    return db.query(Article).all()

@app.post("/api/articles")
async def create_article(title: str = Form(...), content: str = Form(...), author: str = Form(...), db: Session = Depends(get_db)):
    article = Article(title=title, content=content, author=author)
    db.add(article)
    db.commit()
    db.refresh(article)
    return article

# Endpoint pour les messages de contact
@app.post("/api/contact")
async def send_message(name: str = Form(...), email: str = Form(...), content: str = Form(...), db: Session = Depends(get_db)):
    # TODO : 
    
    return {"status": "Message envoyé avec succès"}

# Routes pour les pages HTML
@app.get("/")
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/articles")
async def read_articles(request: Request, db: Session = Depends(get_db)):
    articles = db.query(Article).all()
    return templates.TemplateResponse("articles.html", {"request": request, "articles": articles})

@app.get("/contact")
async def read_contact(request: Request):
    return templates.TemplateResponse("contact.html", {"request": request})

@app.get("/create_article")
async def create_article_page(request: Request):
    return templates.TemplateResponse("create_article.html", {"request": request})
