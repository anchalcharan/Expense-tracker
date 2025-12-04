"""
ORM models for the expense tracker.

The design is intentionally minimal:
- `Category`: named group such as "Food" or "Transport".
- `Budget`: per-category, per-month budget amount.
- `Expense`: individual spending entries linked to a category.
"""

from datetime import date

from sqlalchemy import Date, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from db import Base


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    expenses: Mapped[list["Expense"]] = relationship("Expense", back_populates="category")
    budgets: Mapped[list["Budget"]] = relationship("Budget", back_populates="category")

    def __repr__(self) -> str:  # pragma: no cover - representation helper
        return f"Category(id={self.id}, name={self.name!r})"


class Budget(Base):
    __tablename__ = "budgets"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)
    year: Mapped[int] = mapped_column(Integer, nullable=False)
    month: Mapped[int] = mapped_column(Integer, nullable=False)
    amount: Mapped[float] = mapped_column(Float, nullable=False)

    category: Mapped[Category] = relationship("Category", back_populates="budgets")

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"Budget(category={self.category.name!r}, "
            f"year={self.year}, month={self.month}, amount={self.amount})"
        )


class Expense(Base):
    __tablename__ = "expenses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)
    amount: Mapped[float] = mapped_column(Float, nullable=False)
    spending_date: Mapped[date] = mapped_column(Date, nullable=False)
    note: Mapped[str | None] = mapped_column(String(255), nullable=True)

    category: Mapped[Category] = relationship("Category", back_populates="expenses")

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"Expense(category={self.category.name!r}, amount={self.amount}, "
            f"spending_date={self.spending_date})"
        )


