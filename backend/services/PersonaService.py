from backend.database.DBManager import DBManager
from backend.model.Persona import Persona
from datetime import date

def insert_persona(nombres:str, apellidos:str, fecha_nacimiento: date, sexo: str, id_pais):
    try:
        db = DBManager()
        session = db.get_session()
        p = Persona(nombres = nombres, apellidos = apellidos, fecha_nacimiento = fecha_nacimiento, sexo = sexo, id_pais = id_pais)
        session.add(p)
        session.commit()
        return {'success' : True, 'id_persona' : p.id_persona}
    except Exception as e:
        print(e)
        return {'success': False, 'error' : str(e)}
    finally:
        session.close()