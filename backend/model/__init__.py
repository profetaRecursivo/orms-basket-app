from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

# Importar todos los modelos para que SQLAlchemy los registre
from backend.model.Pais import Pais
from backend.model.Categoria import Categoria
from backend.model.Rol import Rol
from backend.model.Persona import Persona
from backend.model.Atleta import Atleta
from backend.model.Entrenador import Entrenador
from backend.model.Equipo import Equipo
from backend.model.AsignacionEntrenador import AsignacionEntrenador
from backend.model.MiembroEquipo import MiembroEquipo
from backend.model.Partido import Partido
from backend.model.UserN import UserN
from backend.model.RolDB import RolDB
from backend.model.Funcion import Funcion
from backend.model.UI import UI
from backend.model.UserN_RolDB import UserN_RolDB
from backend.model.Rol_Funcion import Rol_Funcion
from backend.model.Funcion_UI import Funcion_UI
from backend.model.Sesion import Sesion
from backend.model.Log import Log

__all__ = [
    "Base",
    "Pais",
    "Categoria",
    "Rol",
    "Persona",
    "Atleta",
    "Entrenador",
    "Equipo",
    "AsignacionEntrenador",
    "MiembroEquipo",
    "Partido",
    "UserN",
    "RolDB",
    "Funcion",
    "UI",
    "UserN_RolDB",
    "Rol_Funcion",
    "Funcion_UI",
    "Sesion",
    "Log",
]
