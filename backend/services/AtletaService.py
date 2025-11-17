from backend.database.DBManager import DBManager
import backend.services.PersonaService as Persona_Service
from backend.model.Atleta import Atleta
from backend.model.AsignacionEntrenador import AsignacionEntrenador
from backend.model.Persona import Persona
from backend.model.Pais import Pais
from backend.model.Categoria import Categoria
from datetime import date


class AtletaService:
    def __init__(self):
        self.db = DBManager()

    def create_atleta(
        self,
        nombres: str,
        apellidos: str,
        fecha_nacimiento: str,
        sexo: str,
        id_pais,
        altura: float,
        peso_kg: float,
    ):
        try:
            session = self.db.get_session()
            insercion = Persona_Service.insert_persona(
                nombres, apellidos, fecha_nacimiento, sexo, id_pais
            )
            if insercion["success"]:
                atleta = Atleta(
                    id_persona=insercion["id_persona"], altura=altura, peso_kg=peso_kg
                )
                session.add(atleta)
                session.commit()
                return {"success": True, "id_persona": atleta.id_persona}
            else:
                return {"success": False, "error": insercion["error"]}
        except Exception as e:
            session.rollback()
            return {"success": False, "error": str(e)}
        finally:
            session.close()

    def get_all_atletas(self):
        try:
            session = self.db.get_session()
            atletas = (
                session.query(Atleta, Persona, Pais)
                .join(Persona, Atleta.id_persona == Persona.id_persona)
                .join(Pais, Persona.id_pais == Pais.id_pais)
                .all()
            )

            resultado = []
            for atleta, persona, pais in atletas:
                resultado.append(
                    {
                        "id_persona": atleta.id_persona,
                        "nombres": persona.nombres,
                        "apellidos": persona.apellidos,
                        "fecha_nacimiento": persona.fecha_nacimiento,
                        "sexo": persona.sexo,
                        "pais": pais.nombre,
                        "altura": atleta.altura,
                        "peso_kg": atleta.peso_kg,
                    }
                )

            return {"success": True, "data": resultado}
        except Exception as e:
            return {"success": False, "error": str(e)}
        finally:
            session.close()

    def get_atletas_by_categoria(self, id_categoria):
        try:
            session = self.db.get_session()
            atletas = (
                session.query(Atleta, Persona, Pais, Categoria)
                .join(Persona, Atleta.id_persona == Persona.id_persona)
                .join(Pais, Persona.id_pais == Pais.id_pais)
                .join(Categoria, Atleta.id_categoria == Categoria.id_categoria)
                .filter(Categoria.id_categoria == id_categoria)
                .all()
            )

            resultado = []
            for atleta, persona, pais, categoria in atletas:
                resultado.append(
                    {
                        "id_persona": atleta.id_persona,
                        "nombres": persona.nombres,
                        "apellidos": persona.apellidos,
                        "categoria": categoria.nombre,
                        "pais": pais.nombre,
                        "altura": atleta.altura,
                        "peso_kg": atleta.peso_kg,
                    }
                )

            return {"success": True, "data": resultado}
        except Exception as e:
            return {"success": False, "error": str(e)}
        finally:
            session.close()

    def get_atletas_by_pais(self, id_pais):
        try:
            session = self.db.get_session()
            atletas = (
                session.query(Atleta, Persona, Pais)
                .join(Persona, Atleta.id_persona == Persona.id_persona)
                .join(Pais, Persona.id_pais == Pais.id_pais)
                .filter(Pais.id_pais == id_pais)
                .all()
            )

            resultado = []
            for atleta, persona, pais in atletas:
                resultado.append(
                    {
                        "id_persona": atleta.id_persona,
                        "nombres": persona.nombres,
                        "apellidos": persona.apellidos,
                        "fecha_nacimiento": persona.fecha_nacimiento,
                        "sexo": persona.sexo,
                        "pais": pais.nombre,
                        "altura": atleta.altura,
                        "peso_kg": atleta.peso_kg,
                    }
                )

            return {"success": True, "data": resultado}
        except Exception as e:
            return {"success": False, "error": str(e)}
        finally:
            session.close()

    def asignar_entrenador(self, id_atleta, id_persona_entrenador, fecha_inicio: date):
        try:
            session = self.db.get_session()
            asignacion = AsignacionEntrenador(
                id_atleta=id_atleta,
                id_persona_entrenador=id_persona_entrenador,
                fecha_inicio=fecha_inicio,
            )
            session.add(asignacion)
            session.commit()
            return {"success": True}
        except Exception as e:
            session.rollback()
            return {"success": False, "error": str(e)}
        finally:
            session.close()


def create_atleta(nombres, apellidos, fecha_nacimiento, sexo, id_pais, altura, peso_kg):
    service = AtletaService()
    return service.create_atleta(
        nombres, apellidos, fecha_nacimiento, sexo, id_pais, altura, peso_kg
    )


def asignar_entrenador(id_atleta, id_persona_entrenador, fecha_inicio):
    service = AtletaService()
    return service.asignar_entrenador(id_atleta, id_persona_entrenador, fecha_inicio)
