import dataclasses
import re
import uuid

from src.models.ticket import Ticket


@dataclasses
class MapperOcr:


    def toEntity(text:str , self) -> Ticket :
        fecha = self.extract_fecha(text)
        monto = self.extract_monto(text)
        descripcion = self.exctract_descripcion(text)
        expense =  self.inger

        return Ticket(
            id = uuid.uuid4(),
            date = fecha,
            descption = descripcion,
            amount = monto,
            expenseType = expense
        )

    def extract_fecha(text : str , self) -> Optional[datetime]:
        if not text:
            return None

        texto_limpio = text.strip()

        month_map = {
            "enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6,
            "julio": 7, "agosto": 8, "septiembre": 9, "setiembre": 9, "octubre": 10,
            "noviembre": 11, "diciembre": 12,
            "january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
            "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12
        }
        regex_patterns = [
            # dd/mm/yyyy or d-m-yyyy (permite espacios/guiones/\/)
            r'(?P<day>\d{1,2})[\/\-\s](?P<month>\d{1,2})[\/\-\s](?P<year>\d{2,4})',
            # yyyy/mm/dd o yyyy-mm-dd
            r'(?P<year>\d{4})[\/\-\s](?P<month>\d{1,2})[\/\-\s](?P<day>\d{1,2})',
            # 12 de marzo de 2023  (nombre del mes)
            r'(?P<day>\d{1,2})\s+de\s+(?P<month_name>[A-Za-zñÑ]+)\s+de\s+(?P<year>\d{4})',
            # 12 March 2023 (sin "de")
            r'(?P<day>\d{1,2})\s+(?P<month_name>[A-Za-zñÑ]+)\s+(?P<year>\d{4})',
        ]

        for regex_pattern in regex_patterns:
            match = re.search(regex_pattern, texto_limpio, re.IGNORECASE)
            if not match:
                continue
