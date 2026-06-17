import datetime

def parse_and_inspect_date(date_str):
    try:
        valid_date = datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return valid_date
    except ValueError:
        return None