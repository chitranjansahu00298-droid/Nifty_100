import re
from datetime import datetime


def normalize_ticker(ticker):
    if ticker is None:
        return None

    return str(ticker).strip().upper()


def normalize_year(year):

    if year is None:
        return "PARSE_ERROR"

    year = str(year).strip()

    if re.match(r"^\d{4}-\d{2}$", year):
        return year

    if re.match(r"^FY\d{2}$", year):
        y = 2000 + int(year[-2:])
        return f"{y}-03"

    if re.match(r"^\d{4}$", year):
        return f"{year}-03"

    formats = [
        "%b-%y",
        "%B-%Y",
        "%b %y"
    ]

    for fmt in formats:
        try:
            dt = datetime.strptime(year, fmt)
            return dt.strftime("%Y-%m")
        except:
            pass

    return "PARSE_ERROR"