import serial.tools.list_ports
import utils.transport
import utils.session
ports = serial.tools.list_ports.comports()
for port, desc, hwid in sorted(ports):
    print(f"Port: {port}, Description: {desc}, HWID: {hwid}")