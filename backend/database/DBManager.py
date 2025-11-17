from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from backend.database.SingletonMeta import SingletonMeta
import tomli


class DBManager(metaclass=SingletonMeta):
    def __init__(self):
        with open("credential.toml", "rb") as f:
            config = tomli.load(f)

        db_config = config["DataBase"]
        connection_string = (
            f"postgresql+psycopg2://{db_config['user']}:{db_config['password']}"
            f"@{db_config['host']}:{db_config['port']}/{db_config['database']}"
        )

        self.engine = create_engine(connection_string, pool_size=5, max_overflow=10)

        session_factory = sessionmaker(bind=self.engine)
        self.Session = scoped_session(session_factory)

    def get_session(self):
        return self.Session()

    def get_pid(self):
        connection = self.engine.raw_connection()
        try:
            return connection.connection.get_backend_pid()
        finally:
            connection.close()

    def close_all(self):
        self.Session.remove()
        self.engine.dispose()
