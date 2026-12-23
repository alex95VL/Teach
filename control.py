import csv
import sys
from datetime import date

def parse(value):
    day = date.fromisoformat(value)
    if day.isoformat() != value:
        raise ValueError(value)
    return day

def status(due, done, day):
    if done and done <= day:
        return ("Закрыто поздно" if done > due else "Закрыто в срок", max(0, (done-due).days))
    if day > due:
        return "Просрочено", (day-due).days
    return ("Срок сегодня" if day == due else "В работе", 0)

def report(rows, day):
    seen = set()
    result = []
    for row in rows:
        key, contract, owner, due, done = (x.strip() for x in row)
        if not all([key,contract,owner]) or key in seen:
            raise ValueError("Недопустимый код или неполная запись: " + key)
        seen.add(key)
        label, days = status(parse(due), parse(done) if done else None, day)
        result.append((key,contract,owner,label,days))
    return result

if __name__ == "__main__":
    with open("demo.csv", encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream)
        if next(rows, []) != ["id","contract","owner","due","done"]:
            sys.exit("Проверьте заголовок CSV")
        data = report(rows, parse(sys.argv[1]) if len(sys.argv)>1 else date.today())
    for item in data:
        print("%s  %s  %-10s %-16s %d дн." % item)
    print("Открытых просрочек:", sum(r[3]=="Просрочено" for r in data))
