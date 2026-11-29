import time
import serial
import serial.tools.list_ports

ports = serial.tools.list_ports.comports() #holt sich eine luste mit allen Geräten

# p ist eine Liste von Infos von einem Gerät, p.device ist nur das Gerät:
# p.device          /dev/ttyUSB0
# p.description     CP2102 USB to UART Bridge Controller
# p.manufacturer    Silicon Labs
# p.vid             4292 (= 0x10C4)
# p.pid             60000 (= 0xEA60)
# p.serial_number   Seriennummer

def find_keypad_port():
    for i in ports:
        print("frage", i.device, "...") 
        try:
            port = serial.Serial(i.device, 115200, timeout=1)
            time.sleep(2)
            port.reset_input_buffer() #setzt alles zurück / ignoriert, was das Gerät bisher gesendet hat, was der skritp nicht gelesen hat
            port.write(b"WHO?\n") #port.write erwartet bytes keinen string, das b vor dem String sorgt dafür das dieser in bytes umgewandelt wird
            antwort = port.readline().decode(errors="ignore").strip()
            # antowrt = was der port zurückgibt das wird an .decode gegeben, welches es von bytes zu einem string ändert und kaputte zeichen
            # ignoriert (errors="ignore") welcher an .strip gegeben wird, das unsichtbare zeichen wie \r \n oder Leerzeichen entfernt
            print(" Antwort:", antwort)
            port.close()
            if antwort == "DEVICE:JaneksKeypad":
                return i.device
        except(serial.SerialException, OSError):
            print(" nicht nutzbar")

keypad_port = find_keypad_port()
    
port = serial.Serial(keypad_port, 115200, timeout=1)
time.sleep(2)
port.reset_input_buffer()

while True:
    linie = port.readline().decode(errors="ignore").strip()
    if linie == "1":
        print("Knopf wurde gedrückt!")