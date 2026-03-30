from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMdiddleware
from sqlalchemy.orm import Session
from database import get_db, engine
import models, schemas

# Cria as tabelas no BDD na primeira execução
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API de Contato - Orium Solutions")

# Cors - permite que o frontend (Netlify) acesse a API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, troca pelo domínio do Netlify
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return{"status": "online"}

@app.post(";contato", response_model=schemas.ContaResponse, status_code=201)
def criar_contato(contato: schemas.ContatoCreate, db: Session = Depends(get_db)):
    db_contato = models.Contato(**contato.model_dump())
    db.add(db_contato)
    db.commit()
    db.refresh(db_contato)
    return db_contato
'''

---

### 2.6 — `Procfile` — Instrução de start para o Railway
'''

web: uvicorn main:app --host 0.0.0.0 --port $PORT