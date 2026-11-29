from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Date,
    Time,
    Boolean,
    ForeignKey
)

from sqlalchemy.orm import (
    declarative_base,
    relationship
)

Base = declarative_base()


class Employee(Base):

    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)

    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)

    email = Column(String(200))
    telephone = Column(String(50))

    actif = Column(Boolean, default=True)

    contracts = relationship(
        "Contract",
        back_populates="employee",
        cascade="all, delete-orphan",
        lazy="joined"
    )

    timesheets = relationship(
        "Timesheet",
        back_populates="employee",
        cascade="all, delete-orphan",
        lazy="joined"
    )

    overtimes = relationship(
        "Overtime",
        back_populates="employee",
        cascade="all, delete-orphan",
        lazy="joined"
    )

    leaves = relationship(
        "Leave",
        back_populates="employee",
        cascade="all, delete-orphan",
        lazy="joined"
    )

    def __repr__(self):
        return f"{self.prenom} {self.nom}"


class Contract(Base):

    __tablename__ = "contracts"

    id = Column(Integer, primary_key=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    date_debut = Column(Date)

    date_fin = Column(Date)

    heures_semaine = Column(
        Float,
        nullable=False
    )

    taux_horaire = Column(
        Float,
        default=0
    )

    employee = relationship(
        "Employee",
        back_populates="contracts"
    )

    def __repr__(self):
        return (
            f"Contrat {self.heures_semaine}h"
        )


class Timesheet(Base):

    __tablename__ = "timesheets"

    id = Column(Integer, primary_key=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    date_jour = Column(
        Date,
        nullable=False
    )

    heure_debut = Column(
        Time,
        nullable=False
    )

    heure_fin = Column(
        Time,
        nullable=False
    )

    pause_minutes = Column(
        Integer,
        default=0
    )

    employee = relationship(
        "Employee",
        back_populates="timesheets"
    )


class Overtime(Base):

    __tablename__ = "overtimes"

    id = Column(Integer, primary_key=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    annee = Column(Integer)
    semaine = Column(Integer)

    heures_contractuelles = Column(Float)

    heures_realisees = Column(Float)

    heures_supplementaires = Column(Float)

    employee = relationship(
        "Employee",
        back_populates="overtimes"
    )


class Leave(Base):

    __tablename__ = "leaves"

    id = Column(Integer, primary_key=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.id"),
        nullable=False
    )

    date_debut = Column(Date)

    date_fin = Column(Date)

    motif = Column(String(100))

    employee = relationship(
        "Employee",
        back_populates="leaves"
    )