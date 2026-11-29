# Academy module 2: Python essentials
# A café transforming daily sales files into a reliable report
import csv, io
from dataclasses import dataclass
@dataclass
class Sale:
    item: str
    amount: float
def summarize(text):
    sales, errors = [], []
    for line,row in enumerate(csv.DictReader(io.StringIO(text)), 2):
        try:
            value = float(row['amount'])
            if value < 0: raise ValueError('negative amount')
            sales.append(Sale(row['item'], value))
        except (ValueError, KeyError) as exc:
            errors.append((line, str(exc)))
    total = sum(s.amount for s in sales)
    return total, total/len(sales) if sales else None, errors
result = summarize('item,amount\ncoffee,12\ntea,18\ncake,30\nbad,oops')
assert result[:2] == (60.0, 20.0)
print(result)
assert summarize('item,amount')[1] is None
