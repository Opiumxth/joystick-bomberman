import serial
import serial.tools.list_ports
import subprocess

BAUDRATE = 9600

def find_arduino_port():
    ports = serial.tools.list_ports.comports()
    for port in ports:
        if 'Arduino' in port.description or 'ttyUSB' in port.device or 'ttyACM' in port.device:
            return port.device
    return None

KEY_MAP = {
    'J1': {'LEFT': '105', 'RIGHT': '106', 'UP': '103', 'DOWN': '108'},
    'J2': {'LEFT': 'a',   'RIGHT': 'd',   'UP': 'w',   'DOWN': 's'},
}
BTN_MAP = {
    'BTN1': '57',
    'BTN2': 'f'
}

pressed = set()

def press(key):
    if key not in pressed:
        pressed.add(key)
        if key.isdigit():
            subprocess.Popen(
                ['ydotool', 'key', f'{key}:1', f'{key}:0'],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        else:
            subprocess.Popen(
                ['ydotool', 'type', key],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

def release_all():
    pressed.clear()

def parse_line(line):
    try:
        tokens = {}
        parts = line.split('|')
        for part in parts:
            for item in part.split(','):
                k, v = item.split(':')
                tokens[k.strip()] = v.strip()
        return tokens
    except Exception:
        return {}

def main():
    port = find_arduino_port()
    if not port:
        print("Arduino no encontrado. Verifica la conexión USB.")
        for p in serial.tools.list_ports.comports():
            print(f"  {p.device} - {p.description}")
        return

    print(f"Arduino encontrado en {port}")
    print("Leyendo joysticks... (Ctrl+C para salir)\n")

    ser = serial.Serial(port, BAUDRATE, timeout=1)

    try:
        while True:
            raw = ser.readline()
            if not raw:
                continue

            line = raw.decode('utf-8', errors='ignore').strip()
            if not line or line == '===========':
                continue

            print(f"Recibido: {line}")

            tokens = parse_line(line)
            release_all()

            for jname, keymap in KEY_MAP.items():
                direction = tokens.get(jname, 'NONE')
                if direction in keymap:
                    press(keymap[direction])

            for bname, key in BTN_MAP.items():
                if tokens.get(bname) == '1':
                    press(key)

    except KeyboardInterrupt:
        print("\nSaliendo...")
    finally:
        release_all()
        ser.close()

if __name__ == '__main__':
    main()