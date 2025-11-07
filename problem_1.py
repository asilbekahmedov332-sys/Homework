from datetime import datetime

def format_date(date_str):
    qism = date_str.split('.')

    kun = qism[0]
    oy = qism[1]
    yil = qism[2]

    oylar = {
        "01": "Yanvar", "02": "Fevral", "03": "Mart",
        "04": "Aprel", "05": "May", "06": "Iyun",
        "07": "Iyul", "08": "Avgust", "09": "Sentabr",
        "10": "Oktabr", "11": "Noyabr", "12": "Dekabr"
    }

    natija = f"{kun} {oylar[oy]} {yil}"
    return natija


print(format_date("13.02.2025"))