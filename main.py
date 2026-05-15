from datetime import datetime
from fastapi import FastAPI, HTTPException
# 1. Importar el middleware de CORS
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Servicio de Autenticación")

# 2. Configurar los orígenes permitidos (en este caso, todos para pruebas)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite cualquier origen (HTML local, etc.)
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permite todos los encabezados
)

LOG_FILE = "log_accesos.txt"


class LoginRequest(BaseModel):
    usuario: str
    contrasena: str


def registrar_log(usuario: str):
    ahora = datetime.now()
    fecha_hora_formateada = ahora.strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as archivo:
        archivo.write(
            f"Usuario: {usuario} - Intento de inicio de sesión exitoso a las: {fecha_hora_formateada}\n"
        )


@app.post("/login")
def login(credenciales: LoginRequest):
    if (
        credenciales.usuario == "rolaescobar"
        and credenciales.contrasena == "1234"
    ):
        registrar_log(credenciales.usuario)
        return {
            "estado": "Exitoso",
            "mensaje": f"Bienvenido al sistema, {credenciales.usuario}.",
        }
    raise HTTPException(status_code=401, detail="Credenciales incorrectas")