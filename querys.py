from backend.database.DBManager import DBManager
from backend.model import AsignacionEntrenador, Atleta, Categoria, Entrenador, Equipo, Funcion_UI, Funcion, Log, MiembroEquipo, Pais, Partido, Persona, Rol_Funcion, Rol, RolDB, Sesion, UI, UserN, UserN_RolDB
db = DBManager()
session = db.get_session()
