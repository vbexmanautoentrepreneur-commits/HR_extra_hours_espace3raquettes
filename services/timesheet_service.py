from sqlalchemy.orm import joinedload
from database.db import SessionLocal
from database.models import Employee
from database.models import Timesheet
from datetime import datetime


class TimesheetService:

    def get_all(self):
        with SessionLocal() as session:
            return (session.query(Timesheet).options(joinedload(Timesheet.employee)).order_by(Timesheet.date_jour.desc()).all())

    def get_by_id(self, timesheet_id):
        with SessionLocal() as session:
            return (session.query(Timesheet).filter(Timesheet.id == timesheet_id).first())

    def get_employees(self):
        with SessionLocal() as session:
            return (session.query(Employee).order_by(Employee.nom, Employee.prenom).all())

    def add(self, data):
        with SessionLocal() as session:
            existing = (
                session.query(Timesheet)
                .filter(
                    Timesheet.employee_id == data["employee_id"],
                    Timesheet.date_jour == data["date_jour"]
                )
                .first()
            )

            if existing:
                raise ValueError(
                    "Un pointage existe déjà pour cet employé à cette date."
                )
            timesheet = Timesheet(
                employee_id=data["employee_id"],
                date_jour=data["date_jour"],
                heure_debut=data["heure_debut"],
                heure_fin=data["heure_fin"],
                pause_minutes=data["pause_minutes"]
            )
            session.add(timesheet)
            session.commit()
            return timesheet

    def update(self, timesheet_id, data):

        with SessionLocal() as session:
            ts = session.get(Timesheet, timesheet_id)
            if not ts: return None
            ts.employee_id = data["employee_id"]
            ts.date_jour = data["date_jour"]
            ts.heure_debut = data["heure_debut"]
            ts.heure_fin = data["heure_fin"]
            ts.pause_minutes = data["pause_minutes"]
            session.commit()
            return ts

    def delete(self, timesheet_id):

        with SessionLocal() as session:
            ts = session.get(Timesheet, timesheet_id)
            if ts:
                session.delete(ts)
                session.commit()

    def get_for_employee(self, employee_id):

        with SessionLocal() as session:
            return session.query(Timesheet).filter(Timesheet.employee_id == employee_id).order_by(Timesheet.date_jour.desc()).all()

    def calculate_hours(self, timesheet):

        start = datetime.combine(timesheet.date_jour, timesheet.heure_debut)
        end = datetime.combine(timesheet.date_jour, timesheet.heure_fin)
        total = (end - start).total_seconds() / 3600
        total -= timesheet.pause_minutes / 60
        return round(max(total, 0), 2)

    def exists_for_employee_date(self, employee_id, date_jour):

        with SessionLocal() as session:
            return (
                session.query(Timesheet)
                .filter(
                    Timesheet.employee_id == employee_id,
                    Timesheet.date_jour == date_jour
                )
                .first()
            ) is not None