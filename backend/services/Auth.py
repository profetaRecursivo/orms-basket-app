from backend.database.DBManager import DBManager
from backend.model.UserN import UserN
from backend.model.Sesion import Sesion
from backend.database.AuditLogger import set_audit_user


class Auth:
    def __init__(self):
        self.db = DBManager()

    def login(self, username: str, password: str) -> dict:
        session = self.db.get_session()
        try:
            # Buscar usuario
            user = (
                session.query(UserN).filter_by(user=username, password=password).first()
            )

            if not user:
                return {"success": False, "error": "Credenciales inválidas"}

            # Establecer usuario para auditoría
            set_audit_user(username)

            # Crear sesión en BD
            pid = self.db.get_pid()
            nueva_sesion = Sesion(id_userN=user.id_userN, PID=pid, active=True)
            session.add(nueva_sesion)
            session.commit()

            return {
                "success": True,
                "user_id": user.id_userN,
                "session_id": nueva_sesion.id_sesion,
                "username": username,
            }

        except Exception as e:
            session.rollback()
            return {"success": False, "error": str(e)}
        finally:
            session.close()

    def logout(self, session_id: int) -> dict:
        session = self.db.get_session()
        try:
            sesion = session.query(Sesion).filter_by(id_sesion=session_id).first()
            if sesion:
                sesion.active = False
                session.commit()
                return {"success": True}
            return {"success": False, "error": "Sesión no encontrada"}
        except Exception as e:
            session.rollback()
            return {"success": False, "error": str(e)}
        finally:
            session.close()
