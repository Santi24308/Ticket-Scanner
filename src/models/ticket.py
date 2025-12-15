from datetime import datetime
from uuid import UUID
from dataclasses import dataclass, field
from src.models.ExpenseType import ExpenseType


@dataclass
class Ticket:
    id : UUID
    tipo_gasto : str
    date : datetime
    description: str
    amount : float
    expenseType : ExpenseType
    creation_date: datetime = field(default_factory=datetime.utcnow)



def update_description(self , nuevo : str) -> None :
    self.description = " ".join(nuevo.strip().split())


