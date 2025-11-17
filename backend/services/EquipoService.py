from backend.database.DBManager import DBManager
from backend.model.Equipo import Equipo
from backend.model.MiembroEquipo import MiembroEquipo
from backend.model.Atleta import Atleta
from backend.model.Persona import Persona
from backend.model.Pais import Pais
from backend.model.Categoria import Categoria


class EquipoService:
    def __init__(self):
        self.db = DBManager()

    def get_all_equipos(self):
        """Obtiene todos los equipos con su categoría (100% ORM)"""
        try:
            session = self.db.get_session()
            equipos = (
                session.query(Equipo, Categoria)
                .join(Categoria, Equipo.id_categoria == Categoria.id_categoria)
                .all()
            )

            resultado = []
            for equipo, categoria in equipos:
                resultado.append(
                    {
                        "id_equipo": equipo.id_equipo,
                        "nombre": equipo.nombre,
                        "categoria": categoria.nombre,
                    }
                )

            return {"success": True, "data": resultado}
        except Exception as e:
            return {"success": False, "error": str(e)}
        finally:
            session.close()

    def get_miembros_equipo(self, id_equipo):
        """Obtiene todos los miembros de un equipo (100% ORM)"""
        try:
            session = self.db.get_session()
            miembros = (
                session.query(MiembroEquipo, Atleta, Persona, Pais)
                .join(Atleta, MiembroEquipo.id_atleta == Atleta.id_persona)
                .join(Persona, Atleta.id_persona == Persona.id_persona)
                .join(Pais, Persona.id_pais == Pais.id_pais)
                .filter(MiembroEquipo.id_equipo == id_equipo)
                .all()
            )

            resultado = []
            for miembro, atleta, persona, pais in miembros:
                resultado.append(
                    {
                        "id_atleta": atleta.id_persona,
                        "nombres": persona.nombres,
                        "apellidos": persona.apellidos,
                        "pais": pais.nombre,
                        "posicion": miembro.posicion,
                        "numero_camiseta": miembro.numero_camiseta,
                    }
                )

            return {"success": True, "data": resultado}
        except Exception as e:
            return {"success": False, "error": str(e)}
        finally:
            session.close()
