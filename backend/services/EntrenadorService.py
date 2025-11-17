from backend.database.DBManager import DBManager
from backend.model.Entrenador import Entrenador
from backend.model.Persona import Persona
from backend.model.Pais import Pais
import backend.services.PersonaService as PersonaService
from datetime import date


class EntrenadorService:
    def __init__(self):
        self.db = DBManager()

    def create_entrenador(
        self, nombres: str, apellidos: str, fecha_nacimiento: date, sexo: str, id_pais
    ):
        """Crea un nuevo entrenador (100% ORM)"""
        try:
            session = self.db.get_session()
            insersion = PersonaService.insert_persona(
                nombres=nombres,
                apellidos=apellidos,
                fecha_nacimiento=fecha_nacimiento,
                sexo=sexo,
                id_pais=id_pais,
            )
            if insersion["success"]:
                entrenador = Entrenador(id_persona_entrenador=insersion["id_persona"])
                session.add(entrenador)
                session.commit()
                return {
                    "success": True,
                    "id_persona_entrenador": entrenador.id_persona_entrenador,
                }
        except Exception as e:
            session.rollback()
            return {"success": False, "error": str(e)}
        finally:
            session.close()

    def get_all_entrenadores(self):
        """Obtiene todos los entrenadores con sus datos personales (100% ORM)"""
        try:
            session = self.db.get_session()
            entrenadores = (
                session.query(Entrenador, Persona, Pais)
                .join(Persona, Entrenador.id_persona_entrenador == Persona.id_persona)
                .join(Pais, Persona.id_pais == Pais.id_pais)
                .all()
            )

            resultado = []
            for entrenador, persona, pais in entrenadores:
                resultado.append(
                    {
                        "id_persona_entrenador": entrenador.id_persona_entrenador,
                        "nombres": persona.nombres,
                        "apellidos": persona.apellidos,
                        "fecha_nacimiento": persona.fecha_nacimiento,
                        "sexo": persona.sexo,
                        "pais": pais.nombre,
                    }
                )

            return {"success": True, "data": resultado}
        except Exception as e:
            return {"success": False, "error": str(e)}
        finally:
            session.close()


# Mantener compatibilidad con código existente
def create_entrenador(nombres, apellidos, fecha_nacimiento, sexo, id_pais):
    service = EntrenadorService()
    return service.create_entrenador(
        nombres, apellidos, fecha_nacimiento, sexo, id_pais
    )
