import csv
from datetime import datetime
with open("messyCSV.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        raw_name = row["full_name"]
        clean_name = raw_name.strip().title()

        raw_date = row["registration_date"]
        pre_clean_date = raw_date.replace(".", "/").replace("-", "/")
        clean_date = None
        formats = [
            # ISO / Standard
            "%Y-%m-%d",        # 2026-03-01
            "%Y/%m/%d",        # 2026/03/01
            "%Y.%m.%d",        # 2026.03.01

            # Day-Month-Year (European)
            "%d-%m-%Y",        # 01-03-2026
            "%d/%m/%Y",        # 01/03/2026
            "%d.%m.%Y",        # 01.03.2026

            # Month-Day-Year (American)
            "%m/%d/%Y",        # 03/01/2026
            "%m-%d-%Y",        # 03-01-2026
            "%m.%d.%Y",        # 03.01.2026

            # With 2-digit year
            "%d/%m/%y",        # 01/03/26
            "%m/%d/%y",        # 03/01/26
            "%y-%m-%d",        # 26-03-01

            # With month name
            "%d %B %Y",        # 01 March 2026
            "%B %d, %Y",       # March 01, 2026
            "%d %b %Y",        # 01 Mar 2026
            "%b %d, %Y",       # Mar 01, 2026

            # With time
            "%Y-%m-%d %H:%M:%S",   # 2026-03-01 14:30:00
            "%Y-%m-%dT%H:%M:%S",   # 2026-03-01T14:30:00  (ISO 8601)
            "%d/%m/%Y %H:%M",      # 01/03/2026 14:30
]

        for format in formats:
            try:
                clean_date = datetime.strptime(pre_clean_date, format).strftime("%Y-%m-%d")
                break
            except ValueError:
                continue
        raw_age = row["age"]
        try:
            clean_age = int(raw_age)
        except ValueError:
            clean_age = None
        print("raw name: ", raw_name, "clean name: ", clean_name, "raw date: ", raw_date, "clean date: ", clean_date, "raw age: ", raw_age, "clean age: ", clean_age)

