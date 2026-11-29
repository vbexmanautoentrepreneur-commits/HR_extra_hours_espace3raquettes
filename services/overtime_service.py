from sqlalchemy.orm import joinedload

from database.db import SessionLocal
from database.models import Overtime


class OvertimeService:

    def get_all(self):

        session = SessionLocal()

        try:

            return (
                session.query(Overtime)
                .options(
                    joinedload(Overtime.employee)
                )
                .all()
            )

        finally:
            session.close()

    def get_by_id(self, overtime_id):

        session = SessionLocal()

        try:

            return (
                session.query(Overtime)
                .options(
                    joinedload(Overtime.employee)
                )
                .filter(
                    Overtime.id == overtime_id
                )
                .first()
            )

        finally:
            session.close()

    def add_overtime(self, employee_id, annee, semaine, heures_contractuelles, heures_realisees):
        print("Bouton cliqué")
        session = SessionLocal()
        try:
            heures_supplementaires = max(0, heures_realisees - heures_contractuelles)
            overtime = Overtime(
                employee_id=employee_id,
                annee=annee,
                semaine=semaine,
                heures_contractuelles=heures_contractuelles,
                heures_realisees=heures_realisees,
                heures_supplementaires=heures_supplementaires
            )
            print('atatt')

            session.add(overtime)
            session.commit()
            session.refresh(overtime)
            return overtime
        except Exception:

            session.rollback()
            raise
        finally:
            session.close()

    def update_overtime(
            self,
            overtime_id,
            heures_contractuelles,
            heures_realisees):

        session = SessionLocal()

        try:

            overtime = (
                session.query(Overtime)
                .filter(
                    Overtime.id == overtime_id
                )
                .first()
            )

            if not overtime:
                return None

            overtime.heures_contractuelles = (
                heures_contractuelles
            )

            overtime.heures_realisees = (
                heures_realisees
            )

            overtime.heures_supplementaires = max(
                0,
                heures_realisees - heures_contractuelles
            )

            session.commit()

            return overtime

        except Exception:
            session.rollback()
            raise

        finally:
            session.close()

    def delete_overtime(self, overtime_id):

        session = SessionLocal()

        try:

            overtime = (
                session.query(Overtime)
                .filter(
                    Overtime.id == overtime_id
                )
                .first()
            )

            if overtime:

                session.delete(overtime)

                session.commit()

                return True

            return False

        except Exception:
            session.rollback()
            raise

        finally:
            session.close()

    def get_employee_overtimes(
            self,
            employee_id):

        session = SessionLocal()

        try:

            return (
                session.query(Overtime)
                .filter(
                    Overtime.employee_id == employee_id
                )
                .order_by(
                    Overtime.annee.desc(),
                    Overtime.semaine.desc()
                )
                .all()
            )

        finally:
            session.close()

    def get_total_overtime_hours(self):

        session = SessionLocal()

        try:

            overtimes = session.query(
                Overtime
            ).all()

            return sum(
                overtime.heures_supplementaires
                for overtime in overtimes
            )

        finally:
            session.close()