from backend.database.DBManager import DBManager
from backend.model.Rol_Funcion import Rol_Funcion
from backend.model.UserN_RolDB import UserN_RolDB
from backend.model.Funcion_UI import Funcion_UI


class UIService:
    def __init__(self, id_userN):
        self.db = DBManager()
        self.id_userN = id_userN

    def get_ui_ids(self) -> dict:
        session = self.db.get_session()
        try:
            uis = (
                session.query(Funcion_UI.id_UI)
                .join(Rol_Funcion, Funcion_UI.id_funcion == Rol_Funcion.id_funcion)
                .join(UserN_RolDB, UserN_RolDB.id_rol == Rol_Funcion.id_rol)
                .filter(
                    Funcion_UI.active,
                    Rol_Funcion.active,
                    UserN_RolDB.active,
                    self.id_userN == UserN_RolDB.id_userN,
                )
                .distinct()
                .all()
            )
            print(uis)
            return {"success": True, "ui_ids": [dato[0] for dato in uis]}
        except Exception as e:
            print(e)
            session.rollback()
            return {"success": False, "ui_ids": []}
        finally:
            session.close()
