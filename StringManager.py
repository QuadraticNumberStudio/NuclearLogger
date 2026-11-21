import requests
import time
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RESET = "\033[0m"

def TemperatureResult(address, data):
    timeStamp = requests.get(address + "/?variable=TIME_STAMP")
    if data == 1:
        print(f"[{RED}{timeStamp.text}] Температура больше максимума! Текущая температура = {requests.get(address + "/?variable=CORE_TEMP").text} {RESET}")
def TimePer1H(address, FromTurbine, AVGPower, CRPos, Boron):
    timeDay = requests.get(address + "/?variable=TIME_DAY")
    timeStamp = requests.get(address + "/?variable=TIME_STAMP")
    timeH = requests.get(address + "/?variable=TIME")
    c = 1
    d = 2026
    if int(timeDay.text) > 30:
        c = c + 1
        if c < 10:
            if c >= 12:
                d = d + 1
                print(f"[{timeStamp.text}] {timeDay.text}.0{c}.{d} {timeH.text}. Блок на мощности Э(т) = {round(AVGPower, 2)} МВт, Э(Э) = {FromTurbine} КВт. ОЗР(РР) = {CRPos}%, ОЗР(Бор) = {Boron} ppm")
            else:
                print(f"[{timeStamp.text}] {timeDay.text}.0{c}.{d} {timeH.text}. Блок на мощности Э(т) = {round(AVGPower, 2)} МВт, Э(Э) = {FromTurbine} КВт. ОЗР(РР) = {CRPos}%, ОЗР(Бор) = {Boron} ppm")
        else:
            print(f"[{timeStamp.text}] {timeDay.text}.{c}.{d} {timeH.text}. Блок на мощности Э(т) = {round(AVGPower, 2)} МВт, Э(Э) = {FromTurbine} КВт. ОЗР(РР) = {CRPos}%, ОЗР(Бор) = {Boron} ppm")
    else:
        print(f"[{timeStamp.text}] {timeDay.text}.0{c}.{d} {timeH.text}. Блок на мощности Э(т) = {round(AVGPower, 2)} МВт, Э(Э) = {FromTurbine} КВт. ОЗР(РР) = {CRPos}%, ОЗР(Бор) = {Boron} ppm")
def Danger_RodsNotReachPos(address):
    timeStamp = requests.get(address + "/?variable=TIME_STAMP")
    order = requests.get(address + "/?variable=ROD_BANK_POS_0_ORDERED").text.replace(",", ".")
    result = requests.get(address + "/?variable=RODS_POS_ACTUAL").text.replace(",", ".")
    delta = float(order) - float(result)
    time.sleep(1.5)
    delta2 = float(order) - float(result)
    if delta != delta2:
        print(f"{RED}[{timeStamp.text}] Стержни не достигли заданной позиции. Команда = {requests.get(address + "/?variable=ROD_BANK_POS_0_ORDERED").text} текущая = {requests.get(address + "/?variable=RODS_POS_ACTUAL").text} {RESET} дельта = {delta2}")
def DangerWarning_PressurizerPressure(address, data):
    timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
    pressure = requests.get(address + "/?variable=PRESSURIZER_PRESSURE").text.replace(",", ".")
    if data == 2:
        print(f"{YELLOW}[{timeStamp}] Давление в КД больше 180 бар! Рекомендуется снизить давление. Текущее давление = {pressure} {RESET}")
    if data == 1:
        print(f"{YELLOW}[{timeStamp}] Давление в КД меньше 140 бар! Возможно образование пара в 1К. Текущее давление = {pressure} {RESET}")
    if data == 3:
        print(f"{RED}[{timeStamp}] Давление в КД больше 256 бар. Дальнейшая работа при таком давлении приведёт к нарушению штатной работы. Текущее давление = {pressure} {RESET}")
    if data == 0:
        print(f"{RED}[{timeStamp}] Давление в КД меньше 64 бар. Образование пара в 1К неизбежно! Текущее давление = {pressure} {RESET}")
def ModeCheck(address):
    Mode = requests.get(address + "/?variable=CORE_OPERATION_MODE").text.replace(",", ".")
    return Mode
def Per3Hour(address, AVGPower):
    timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
    timeH = requests.get(address + "/?variable=TIME").text.replace(",", ".")
    if timeH == "03:00" or timeH == "06:00" or timeH == "09:00" or timeH == "12:00" or timeH == "15:00" or timeH == "18:00" or timeH == "21:00" or timeH == "23:55":
        print(f"[{timeStamp}] Тепловая мощность реактора {round(AVGPower, 2)} МВт ")
def TurbineBreaker(address, VCG):
    gen0 = requests.get(address + "/?variable=GENERATOR_0_V").text.replace(",", ".")
    gen1 = requests.get(address + "/?variable=GENERATOR_1_V").text.replace(",", ".")
    gen2 = requests.get(address + "/?variable=GENERATOR_2_V").text.replace(",", ".")
    timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
    sg2 = requests.get(address + "/?variable=STEAM_GEN_2_OUTLET").text.replace(",", ".")
    sg1 = requests.get(address + "/?variable=STEAM_GEN_1_OUTLET").text.replace(",", ".")
    sg0 = requests.get(address + "/?variable=STEAM_GEN_0_OUTLET").text.replace(",", ".")
    try:
        if not(float(sg2) <= 30):
            if float(gen2) < 22000:
                print(f"[{timeStamp}] V ТГ-3 Меньше 22000 V. Текущий вольтаж = {gen2}")
    except:
        pass
    try:
        if not(float(sg1) <= 30):
            if float(gen1) < 22000:
                print(f"[{timeStamp}] V ТГ-2 Меньше 22000 V. Текущий вольтаж = {gen1}")    
    except:
        pass    
    try:
        if not(float(sg0) <= 30):
            if float(gen0) < 22000:
                print(f"[{timeStamp}] V ТГ-1 Меньше 22000 V. Текущий вольтаж = {gen0}")       
    except:
        pass         

def MCPCheck(address, data):
    timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
    if data == 3:
        print(f"[{timeStamp}] Включен в работу ГЦН 3 ")
    if data == 2:
        print(f"[{timeStamp}] Включен в работу ГЦН 2 ")
    if data == 1:
        print(f"[{timeStamp}] Включен в работу ГЦН 1 ")
    if data == -1:
        print(f"[{timeStamp}] Исключён из работы ГЦН 1 ")
    if data == -2:
        print(f"[{timeStamp}] Исключён из работы ГЦН 2 ")
    if data == -3:
        print(f"[{timeStamp}] Исключён из работы ГЦН 3 ")
def SGPressureHi(address, data): #DON'T USE IT!
    timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
    if data == 1:
        print(f"[{timeStamp}] Превышение давления в ПГ-1. Давление в ПГ-1 = {requests.get(address + "/?variable=COOLANT_SEC_0_PRESSURE").text.replace(",", ".")}")
    if data == 2:
        print(f"[{timeStamp}] Превышение давления в ПГ-2. Давление в ПГ-2 = {requests.get(address + "/?variable=COOLANT_SEC_1_PRESSURE").text.replace(",", ".")}")
    if data == 3:
        print(f"[{timeStamp}] Превышение давления в ПГ-3. Давление в ПГ-3 = {requests.get(address + "/?variable=COOLANT_SEC_2_PRESSURE").text.replace(",", ".")}")
def SGLevel(address, data): #DON'T USE IT!
    timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
    if data == 1:
        print(f"[{timeStamp}]")


