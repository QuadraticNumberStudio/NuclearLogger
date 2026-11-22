import requests
import syslogic
import StringManager
import time
address = "http://localhost:8785"

data = {"Reactor" : {
    "Boron" : syslogic.Logic.BoronConcentration(address),
    "AVGRods" : syslogic.Logic.ActualControlRodsPosition(address),
    "TemperatureCheck" : syslogic.Logic.TemperatureCheck(address),
    "Temperature" : syslogic.Logic.Temperature(address),
    "AVGPower" : syslogic.Logic.RawPower(address),
    "PZRPressureCheck" : syslogic.Logic.PressurizerCheck(address),
    "Mcp0" : 0,
    "Mcp1" : 0,
    "Mcp2" : 0,
    "MCPData" : 0
    },
    "SG" : {
        "SGHiPressureAlarm" : syslogic.Logic.SGPressure(address),
        "SHLo-HiLevelAlarm" : syslogic.Logic.SGLevel(address)
    },
    "Turbine": {
        "All" : syslogic.Logic.PowerFromAllTurbines(address)
    },
    "Condenser": {
        "PressureAlarm" : syslogic.Logic.CondenserPressure(address)
    }
}
StringManager.TimePer1H(address, data["Turbine"]["All"], data["Reactor"]["AVGPower"], data["Reactor"]["AVGRods"], data["Reactor"]["Boron"])

if StringManager.ModeCheck(address) == "NOMINAL" or StringManager.ModeCheck(address) == "MAXIMUM":
    StringManager.Danger_RodsNotReachPos(address)
    StringManager.DangerWarning_PressurizerPressure(address, data["Reactor"]["PZRPressureCheck"])
StringManager.Per3Hour(address, data["Reactor"]["AVGPower"])
StringManager.TurbineBreaker(address, 0)

res = syslogic.Logic.MCPUpdate(address, data["Reactor"]["Mcp0"], data["Reactor"]["Mcp1"], data["Reactor"]["Mcp2"])
if res == 1:
    data["Reactor"]["Mcp0"] = 1
    data["Reactor"]["MCPData"] = 1
if res == -1:
    data["Reactor"]["Mcp0"] = 0
    data["Reactor"]["MCPData"] = -1
if res == 2:
    data["Reactor"]["Mcp1"] = 1
    data["Reactor"]["MCPData"] = 2
if res == -2:
    data["Reactor"]["Mcp1"] = 0
    data["Reactor"]["MCPData"] = -2
if res == 3:
    data["Reactor"]["Mcp2"] = 1
    data["Reactor"]["MCPData"] = 3
if res == -3:
    data["Reactor"]["Mcp2"] = 0
    data["Reactor"]["MCPData"] = -3
data["Reactor"]["MCPData"] = 0


time.sleep(1)