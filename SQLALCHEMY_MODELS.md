# SQLAlchemy Models Structure


Recommended structure:


backend/app/models/

user.py

income.py

category.py

transaction.py

budget.py

goal.py

insight.py

snapshot.py


Use:

- SQLAlchemy 2.0 style
- DeclarativeBase
- Mapped annotations
- relationships


Example:

User -> Transactions

one-to-many


Goal -> GoalContribution

one-to-many
