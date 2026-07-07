from sqlalchemy import String, ForeignKey, Boolean, Date, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
from datetime import date, time

class User(Base):
    __tablename__ = "uzytkownicy"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(20))
    password: Mapped[str] = mapped_column(String(20))
    email: Mapped[str] = mapped_column(String(50))

    tasks: Mapped[list["Task"]] = relationship(back_populates = "user", cascade="all, delete-orphan")

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(String(500), nullable=True)
    is_completed: Mapped[bool] = mapped_column(Boolean, default=False)
    start_time : Mapped[time] = mapped_column(Time)
    end_time: Mapped[time] = mapped_column(Time)
    date: Mapped[date] = mapped_column(Date)

    user_id: Mapped[int] = mapped_column(ForeignKey("uzytkownicy.id"))
    user: Mapped["User"] = relationship(back_populates="tasks")