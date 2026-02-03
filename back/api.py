from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from model_language import ask_deepseek, ProfileManager

app = FastAPI()

# Inicializar ProfileManager
profile_manager = ProfileManager()
profile_manager.load_profiles()

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # URL de tu frontend Vue
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    prompt: str

class ChatResponse(BaseModel):
    response: str

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    response = ask_deepseek(request.prompt, profile_manager)
    return ChatResponse(response=response)

# Endpoint para listar perfiles
@app.get("/profiles")
async def list_profiles():
    profiles = profile_manager.profiles
    return {"profiles": profiles}

@app.get("/")
async def root():
    return {"message": "API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)