from database.db import SessionLocal


class Repository:

    @staticmethod
    def get_session():
        return SessionLocal()