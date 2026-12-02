from sqlalchemy.orm import joinedload
from database.db import SessionLocal
from database.models import Overtime
from datetime import datetime
from database.models import Employee

class OvertimeService:

    def get_all(self):

        with SessionLocal() as session:
            return (
                session.query(Overtime)
                .options(
                    joinedload(Overtime.employee)
                )
                .order_by(
                    Overtime.annee.desc(),
                    Overtime.semaine.desc()
                )
                .all()
            )

    def recalculate(self, annee=None, semaine=None):

        if annee is None: annee = datetime.now().year
        if semaine is None: semaine = datetime.now().isocalendar().week
        with SessionLocal() as session:
            employees = (session.query(Employee).options(joinedload(Employee.contracts), joinedload(Employee.timesheets)).all())
            for employee in employees:
                self._recalculate_employee(session, employee, annee, semaine)
            session.commit()

    def _recalculate_employee(self, session, employee, annee, semaine):

        heures_contrat = 0

        if employee.contracts:
            heures_contrat = (employee.contracts[0].heures_semaine)

        heures_realisees = 0

        for ts in employee.timesheets:

            iso = ts.date_jour.isocalendar()

            if (iso.year == annee and iso.week == semaine):
                debut = datetime.combine(ts.date_jour, ts.heure_debut)
                fin = datetime.combine(ts.date_jour, ts.heure_fin)
                heures = (fin - debut).total_seconds() / 3600
                heures -= ts.pause_minutes / 60
                heures_realisees += heures

        heures_realisees = round(heures_realisees, 2)

        heures_supplementaires = round(max(0, heures_realisees - heures_contrat), 2)

        overtime = (
            session.query(Overtime)
            .filter(
                Overtime.employee_id == employee.id,
                Overtime.annee == annee,
                Overtime.semaine == semaine
            )
            .first()
        )

        if overtime is None:

            overtime = Overtime(
                employee_id=employee.id,
                annee=annee,
                semaine=semaine,
                heures_contractuelles=heures_contrat,
                heures_realisees=heures_realisees,
                heures_supplementaires=heures_supplementaires
            )

            session.add(overtime)

        else:

            overtime.heures_contractuelles = heures_contrat
            overtime.heures_realisees = heures_realisees
            overtime.heures_supplementaires = (
                heures_supplementaires
            )

    def delete(self, overtime_id):

        with SessionLocal() as session:
            overtime = session.get(Overtime, overtime_id)

            if overtime:
                session.delete(overtime)
                session.commit()

    def get_by_id(self, overtime_id):

        session = SessionLocal()
        try:
            return session.query(Overtime).options(joinedload(Overtime.employee)).filter(Overtime.id == overtime_id).first()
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

            session.add(overtime)
            session.commit()
            session.refresh(overtime)
            return overtime
        except Exception:

            session.rollback()
            raise
        finally:
            session.close()

    def update_overtime(self, overtime_id, heures_contractuelles, heures_realisees):

        session = SessionLocal()
        try:
            overtime = (session.query(Overtime).filter(Overtime.id == overtime_id).first())
            if not overtime:
                return None

            overtime.heures_contractuelles = heures_contractuelles
            overtime.heures_realisees = heures_realisees
            overtime.heures_supplementaires = max(0, heures_realisees - heures_contractuelles)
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
            overtime = (session.query(Overtime).filter(Overtime.id == overtime_id).first())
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

    def get_employee_overtimes(self, employee_id):

        session = SessionLocal()
        try:
            return session.query(Overtime).filter(Overtime.employee_id == employee_id).order_by(Overtime.annee.desc(), Overtime.semaine.desc()).all()

        finally:
            session.close()

    def get_total_overtime_hours(self):

        session = SessionLocal()
        try:
            overtimes = session.query(Overtime).all()
            return sum(overtime.heures_supplementaires for overtime in overtimes)

        finally:
            session.close()