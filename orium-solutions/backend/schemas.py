from pydantic import BaseModel, EmailStr

class ContatoCreate(BaseModel):
    nome: str
    email: EmailStr
    telefone: str | None = None
    mensagem: str

class ContatoResponse(BaseModel):
    id: int
    nome: str
    email: str
    mensagem: str

    class Config:
        from_attributes = True