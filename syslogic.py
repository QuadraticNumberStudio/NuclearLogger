import requests
#import main
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RESET = "\033[0m"
class Sync:
    def API_check(address):
        response = requests.get(address + "/?variable=game_version")
        print(response.text)
        if "V" in response.text:
            return 0
        else:
            return -1

class Logic:
    def TemperatureCheck(address):
        current_temp = requests.get(address + "/?variable=CORE_TEMP")
        max_temp = requests.get(address + "/?variable=CORE_TEMP_MAX")
        min_temp = requests.get(address + "/?variable=CORE_TEMP_MIN")

        if float(current_temp.text.replace(",", ".")) < float(max_temp.text.replace(",", ".")) and float(current_temp.text.replace(",", ".")) > float(min_temp.text.replace(",", ".")):
            return 2
        elif float(current_temp.text.replace(",", ".")) > float(max_temp.text.replace(",", ".")):
            return 1
        elif float(current_temp.text.replace(",", ".")) < float(min_temp.text.replace(",", ".")):
            return 0
        else:
            return -1
    def Temperature(address):
        current_temp = requests.get(address + "/?variable=CORE_TEMP")
        return float(current_temp.text.replace(",", "."))
    def ActualControlRodsPosition(address):
        CRPos = requests.get(address + "/?variable=RODS_POS_ACTUAL")
        return float(CRPos.text.replace(",", "."))
    def BoronConcentration(address):
        Boron = requests.get(address + "/?variable=CHEM_BORON_PPM")
        return float(Boron.text.replace(",", "."))
    def PowerFromAllTurbines(address):
        a = requests.get(address + "/?variable=GENERATOR_0_KW")
        b = requests.get(address + "/?variable=GENERATOR_1_KW")
        c = requests.get(address + "/?variable=GENERATOR_2_KW")
        return float(a.text.replace(",", ".") + b.text.replace(",", ".") + c.text.replace(",", "."))
    def RawPower(address):
        a = requests.get(address + "/?variable=CORE_FACTOR")
        b = requests.get(address + "/?variable=CORE_TEMP")
        c = requests.get(address + "/?variable=RODS_POS_ACTUAL")
        k = 2.6
        return k * (float(a.text.replace(",", ".")) * float(b.text.replace(",", ".")) * (abs(float(c.text.replace(",", ".")) - 100))/10)
    def PressurizerCheck(address):
        pressure = requests.get(address + "/?variable=PRESSURIZER_PRESSURE").text
        if float(pressure.replace(",", ".")) >= 180.0 and float(pressure.replace(",", ".")) < 256.0:
            return 2
        elif float(pressure.replace(",", ".")) <= 64.0:
            return 0
        elif float(pressure.replace(",", ".")) >= 256.0:
            return 3
        elif float(pressure.replace(",", ".")) <= 140.0 and float(pressure.replace(",", ".")) > 64.0:
            return 1
    def MCPUpdate(address, Mcp0, Mcp1, Mcp2):
        MCP1Speed = requests.get(address + "/?variable=COOLANT_CORE_CIRCULATION_PUMP_0_SPEED").text.replace(",", ".")
        MCP2Speed = requests.get(address + "/?variable=COOLANT_CORE_CIRCULATION_PUMP_1_SPEED").text.replace(",", ".")
        MCP3Speed = requests.get(address + "/?variable=COOLANT_CORE_CIRCULATION_PUMP_2_SPEED").text.replace(",", ".")
        timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
        if float(MCP1Speed) < 10 and Mcp0 == 1:
            print(f"[{timeStamp}] Исключён из работы ГЦН 1 ")
            return -1
        if float(MCP2Speed) < 10 and Mcp1 == 1:
            print(f"[{timeStamp}] Исключён из работы ГЦН 2 ")
            return -2
        if float(MCP3Speed) < 10 and Mcp2 == 1:
            print(f"[{timeStamp}] Исключён из работы ГЦН 3 ")
            return -3


        if float(MCP1Speed) >= 10 and Mcp0 == 0:
            print(f"[{timeStamp}] Включен в работу ГЦН 1 ")
            return 1
        if float(MCP2Speed) >= 10 and Mcp1 == 0:
            print(f"[{timeStamp}] Включен в работу ГЦН 2 ")
            return 2            
        if float(MCP3Speed) >= 10 and Mcp2 == 0:
            print(f"[{timeStamp}] Включен в работу ГЦН 3 ")
            return 3
        return 0
    def SGLevel(address):
        SGLevel1 = float(requests.get(address + "/?variable=COOLANT_SEC_0_LIQUID_VOLUME").text.replace(",", "."))
        SGLevel2 = float(requests.get(address + "/?variable=COOLANT_SEC_1_LIQUID_VOLUME").text.replace(",", "."))
        SGLevel3 = float(requests.get(address + "/?variable=COOLANT_SEC_2_LIQUID_VOLUME").text.replace(",", "."))
        SG1Status = float(requests.get(address + "/?variable=COOLANT_SEC_0_VOLUME").text.replace(",", "."))
        SG2Status = float(requests.get(address + "/?variable=COOLANT_SEC_1_VOLUME").text.replace(",", "."))
        SG3Status = float(requests.get(address + "/?variable=COOLANT_SEC_2_VOLUME").text.replace(",", "."))
        timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
        if SGLevel1 <= 5000.0 and SG1Status != 0:
            print(f"{RED}[{timeStamp}] Уровень в ПГ-1 меньше 5000 литров. Текущий уровень = {SGLevel1} {RESET}")
        if SGLevel2 <= 5000.0 and SG2Status != 0:
            print(f"{RED}[{timeStamp}] Уровень в ПГ-2 меньше 5000 литров. Текущий уровень = {SGLevel2}{RESET}")
        if SGLevel3 <= 5000.0 and SG3Status != 0:
            print(f"{RED}[{timeStamp}] Уровень в ПГ-3 меньше 5000 литров. Текущий уровень = {SGLevel3}{RESET}")
        if SGLevel1 >= 54000.0:
            print(f"{RED}[{timeStamp}] Уровень в ПГ-1 больше 54000 литров. Текущий уровень = {SGLevel1}{RESET}")
        if SGLevel2 >= 54000.0:
            print(f"{RED}[{timeStamp}] Уровень в ПГ-2 больше 54000 литров. Текущий уровень = {SGLevel2}{RESET}")
        if SGLevel3 >= 54000.0:
            print(f"{RED}[{timeStamp}] Уровень в ПГ-3 больше 54000 литров. Текущий уровень = {SGLevel3}{RESET}")
        return 0
        
    def SGPressure(address):
        SG1Pressure = float(requests.get(address + "/?variable=COOLANT_SEC_0_PRESSURE").text.replace(",", "."))
        SG2Pressure = float(requests.get(address + "/?variable=COOLANT_SEC_1_PRESSURE").text.replace(",", "."))
        SG3Pressure = float(requests.get(address + "/?variable=COOLANT_SEC_2_PRESSURE").text.replace(",", "."))
        timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
        if SG1Pressure >= 120:
            print(f"{RED}[{timeStamp}] Превышение давления в ПГ-1. Давление в ПГ-1 = {requests.get(address + "/?variable=COOLANT_SEC_0_PRESSURE").text.replace(",", ".")}{RESET}")
        if SG2Pressure >= 120:
            print(f"{RED}[{timeStamp}] Превышение давления в ПГ-2. Давление в ПГ-2 = {requests.get(address + "/?variable=COOLANT_SEC_1_PRESSURE").text.replace(",", ".")}{RESET}")
        if SG3Pressure >= 120:
            print(f"{RED}[{timeStamp}] Превышение давления в ПГ-3. Давление в ПГ-3 = {requests.get(address + "/?variable=COOLANT_SEC_2_PRESSURE").text.replace(",", ".")}{RESET}")

            return 0       
    def CondenserPressure(address):
        timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
        CondPressure = float(requests.get(address + "/?variable=CONDENSER_PRESSURE").text.replace(",", "."))
        if CondPressure >= 0.9:
            print(f"{RED}[{timeStamp}] Давление в конденсаторе больше 0.9 бара! Повреждение турбины неизбежно. Текущее давление = {CondPressure} {RESET}")
            return 0
        if CondPressure >= 0.6:
            print(f"{YELLOW}[{timeStamp}] Давление в конденсаторе больше 0.6 бара! Возможно повреждение турбины. Текущее давление = {CondPressure} {RESET}")
            return 0
    def SteamDetectedCore(address):
        timeStamp = requests.get(address + "/?variable=TIME_STAMP").text.replace(",", ".")
        HiSteamDetected = requests.get(address + "/?variable=CORE_HIGH_STEAM_PRESENT").text.replace(",", ".")
        LowSteamDetected = requests.get(address + "/?variable=CORE_STEAM_PRESENT").text.replace(",", ".")
        CorePressure = float(requests.get(address + "/?variable=CORE_PRESSURE").text.replace(",", "."))
        if LowSteamDetected != "False":
            print(f"{YELLOW}[{timeStamp}] Пар обнаружен в больших количествах внутри реактора. Возможно повреждение реактора. Текущее давление в реакторе = {CorePressure}{RESET}")
        if HiSteamDetected != "False":
            print(f"{RED}[{timeStamp}] Пар обнаружен в больших количествах внутри реактора. Повреждение реактора неизбежно. Текущее давление в реакторе = {CorePressure} {RESET}")