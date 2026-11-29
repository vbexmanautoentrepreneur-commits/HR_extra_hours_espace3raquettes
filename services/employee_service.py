from sqlalchemy.orm import joinedload

from database.db import SessionLocal
from database.models import Employee, Contract


class EmployeeService:

    def get_all(self):
        session = SessionLocal()

        try:
            return (
                session.query(Employee)
                .options(
                    joinedload(Employee.contracts),
                    joinedload(Employee.timesheets)
                )
                .all()
            )

        finally:
            session.close()

    def get_by_id(self, employee_id):
        session = SessionLocal()

        try:
            return (
                session.query(Employee)
                .options(
                    joinedload(Employee.contracts),
                    joinedload(Employee.timesheets)
                )
                .filter(Employee.id == employee_id)
                .first()
            )

        finally:
            session.close()

    def create_employee(
        self,
        nom,
        prenom,
        heures_semaine,
        email="",
        telephone="",
        taux_horaire=0
    ):
        session = SessionLocal()

        try:

            employee = Employee(
                nom=nom,
                prenom=prenom,
                email=email,
                telephone=telephone,
                actif=True
            )

            contract = Contract(
                heures_semaine=heures_semaine,
                taux_horaire=taux_horaire
            )

            employee.contracts.append(contract)

            session.add(employee)

            session.commit()

            session.refresh(employee)

            return employee

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()

    def update_employee(
        self,
        employee_id,
        nom,
        prenom,
        email,
        telephone
    ):
        session = SessionLocal()

        try:

            employee = (
                session.query(Employee)
                .filter(Employee.id == employee_id)
                .first()
            )

            if not employee:
                return None

            employee.nom = nom
            employee.prenom = prenom
            employee.email = email
            employee.telephone = telephone

            session.commit()

            return employee

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()

    def update_contract(
        self,
        employee_id,
        heures_semaine,
        taux_horaire
    ):
        session = SessionLocal()

        try:

            employee = (
                session.query(Employee)
                .options(
                    joinedload(Employee.contracts)
                )
                .filter(Employee.id == employee_id)
                .first()
            )

            if not employee:
                return

            if employee.contracts:

                contract = employee.contracts[0]

                contract.heures_semaine = heures_semaine
                contract.taux_horaire = taux_horaire

            else:

                contract = Contract(
                    heures_semaine=heures_semaine,
                    taux_horaire=taux_horaire
                )

                employee.contracts.append(contract)

            session.commit()

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()

    def deactivate_employee(self, employee_id):
        session = SessionLocal()

        try:

            employee = (
                session.query(Employee)
                .filter(Employee.id == employee_id)
                .first()
            )

            if employee:
                employee.actif = False
                session.commit()

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()

    def activate_employee(self, employee_id):
        session = SessionLocal()

        try:

            employee = (
                session.query(Employee)
                .filter(Employee.id == employee_id)
                .first()
            )

            if employee:
                employee.actif = True
                session.commit()

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()

    def delete_employee(self, employee_id):
        session = SessionLocal()

        try:

            employee = (
                session.query(Employee)
                .filter(Employee.id == employee_id)
                .first()
            )

            if employee:
                session.delete(employee)
                session.commit()

        except Exception as e:
            session.rollback()
            raise e

        finally:
            session.close()

    def employee_count(self):
        session = SessionLocal()

        try:
            return session.query(Employee).count()

        finally:
            session.close()