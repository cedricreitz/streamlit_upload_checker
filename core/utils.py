import yaml
from datetime import datetime
from dateutil.relativedelta import relativedelta


def last_24_months():
    now = datetime.now()
    months = []

    for i in range(24):
        dt = now - relativedelta(months=i)
        months.append(dt.strftime("%Y%m"))

    return months


def this_month():
    return datetime.now().strftime("%Y%m")


def load_yaml(path: str) -> dict:
    with open(path, "r", encoding="utf8") as f:
        return yaml.safe_load(f)
