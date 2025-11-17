from sqlalchemy import event
from sqlalchemy.orm import Session
from sqlalchemy.inspection import inspect
from backend.model.Log import Log
from datetime import datetime
from backend.database.DBManager import DBManager
import threading

_audit_context = threading.local()


def set_audit_user(username):
    _audit_context.username = username


def get_audit_user():
    return getattr(_audit_context, "username", "SYSTEM")


def _serialize_object(obj):
    result = {}
    mapper = inspect(obj.__class__)

    for column in mapper.columns:
        value = getattr(obj, column.name)
        if isinstance(value, datetime):
            result[column.name] = value.isoformat()
        elif value is not None:
            result[column.name] = str(value)
        else:
            result[column.name] = None

    return result


def _get_old_values(obj):
    result = {}
    insp = inspect(obj)

    for attr in insp.attrs:
        hist = attr.load_history()
        if hist.has_changes():
            old_value = hist.deleted[0] if hist.deleted else None
            if isinstance(old_value, datetime):
                result[attr.key] = old_value.isoformat()
            elif old_value is not None:
                result[attr.key] = str(old_value)
            else:
                result[attr.key] = None

    return result


@event.listens_for(Session, "before_flush")
def audit_logger(session, flush_context, instances):

    db = DBManager()
    pid = db.get_pid()

    username = get_audit_user()

    logs_to_insert = []

    for obj in session.new:
        if isinstance(obj, Log):
            continue

        tabla = obj.__tablename__
        dato_nuevo = _serialize_object(obj)

        log_entry = Log(
            user=username,
            tabla=tabla,
            operacion="INSERT",
            dato_viejo=None,
            dato_nuevo=dato_nuevo,
            pid=pid,
            fecha_hora=datetime.now(),
        )
        logs_to_insert.append(log_entry)

    for obj in session.dirty:
        if isinstance(obj, Log):
            continue

        insp = inspect(obj)
        if not insp.attrs or not any(attr.history.has_changes() for attr in insp.attrs):
            continue

        tabla = obj.__tablename__
        dato_viejo = _get_old_values(obj)
        dato_nuevo = _serialize_object(obj)

        log_entry = Log(
            user=username,
            tabla=tabla,
            operacion="UPDATE",
            dato_viejo=dato_viejo,
            dato_nuevo=dato_nuevo,
            pid=pid,
            fecha_hora=datetime.now(),
        )
        logs_to_insert.append(log_entry)

    for obj in session.deleted:
        if isinstance(obj, Log):
            continue

        tabla = obj.__tablename__
        dato_viejo = _serialize_object(obj)

        log_entry = Log(
            user=username,
            tabla=tabla,
            operacion="DELETE",
            dato_viejo=dato_viejo,
            dato_nuevo=None,
            pid=pid,
            fecha_hora=datetime.now(),
        )
        logs_to_insert.append(log_entry)

    for log in logs_to_insert:
        session.add(log)

