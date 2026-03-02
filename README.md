# Joystick Bomberman

Proyecto que convierte dos joysticks Arduino KY-023 en controles de teclado para un juego de Bomberman en Linux.

---

## Estructura del proyecto

```
joystick-bomberman/
├── arduino/
│   ├── joystick01.ino       # Versión un solo joystick (pruebas)
│   └── joystick02.ino       # Versión dos joysticks (final)
└── py/
    ├── main.py              # Script Python principal
    └── requirements.txt     # Dependencias Python
```

---

## Conexión del hardware

### Joystick 1 (Jugador 1 — flechas)
| Pin KY-023 | Arduino |
|------------|---------|
| VCC        | 5V      |
| GND        | GND     |
| VRX        | A0      |
| VRY        | A1      |
| SW         | Pin 7   |

### Joystick 2 (Jugador 2 — WASD)
| Pin KY-023 | Arduino |
|------------|---------|
| VCC        | 5V      |
| GND        | GND     |
| VRX        | A2      |
| VRY        | A3      |
| SW         | Pin 8   |

> El botón del joystick (SW) ya funciona como pulsador. Si quieres conectar un pulsador externo, conéctalo igual: un lado a GND, el otro al pin correspondiente (7 u 8). No necesitas resistencia, el código usa `INPUT_PULLUP`.

---

## 🎮 Mapeo de controles

| Acción         | Jugador 1  | Jugador 2 |
|----------------|------------|-----------|
| Mover arriba   | ↑          | W         |
| Mover abajo    | ↓          | S         |
| Mover izquierda| ←          | A         |
| Mover derecha  | →          | D         |
| Colocar bomba  | Espacio    | F         |

---

## Requisitos

- Ubuntu 24.04 (Wayland)
- Python 3
- Arduino UNO
- `ydotool` (para simular teclas en Wayland)

---

## Instalación y configuración

### 1. Clonar el repositorio
```bash
git clone <url-del-repo>
cd joystick-bomberman
```

### 2. Instalar ydotool desde el repositorio oficial
> La versión de apt (0.1.8) es muy vieja, hay que compilarlo:

```bash
sudo apt install cmake git libevdev-dev scdoc
git clone https://github.com/ReimuNotMoe/ydotool.git
cd ydotool
mkdir build && cd build
cmake ..
make
sudo make install
cd ../../..
```

### 3. Hacer permanente el permiso de uinput
```bash
sudo nano /etc/udev/rules.d/99-uinput.rules
```
Agregar esta línea:
```
KERNEL=="uinput", MODE="0666"
```
Guardar con `Ctrl+O`, `Enter`, `Ctrl+X`. Luego:
```bash
sudo udevadm control --reload-rules
```

### 4. Agregar usuario al grupo dialout
```bash
sudo usermod -a -G dialout $USER
```
Cerrar sesión y volver a entrar para que tome efecto.

### 5. Configurar entorno Python
```bash
cd py
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Flujo de uso

### Cada vez que quieras usar los controles:

**1. Subir el código al Arduino** (solo la primera vez o si cambias el .ino)
- Abrir `arduino/joystick02.ino` en el IDE de Arduino
- Tools → Port → seleccionar el puerto (ej: `/dev/ttyACM0`)
- Subir el sketch
- Cerrar el Monitor Serial

**2. Iniciar el daemon de ydotool**
```bash
ydotoold &
```

**3. Activar el entorno y correr el script**
```bash
cd py
source venv/bin/activate
python3 main.py
```

**4. Abrir el juego y jugar**

Para detener el script: `Ctrl+C`

---

## Problemas comunes

**"failed to open uinput device: Permission denied"**
```bash
sudo chmod 666 /dev/uinput
```
> Si hiciste el paso de udev rules esto no debería pasar después de reiniciar.

**"device reports readiness to read but returned no data"**
→ El Arduino se desconectó. Reconecta el cable USB y corre el script de nuevo.

**"Port is already in use"**
→ Cierra el Monitor Serial del IDE de Arduino antes de correr el script.

**El daemon ydotoold ya está corriendo**
```bash
killall ydotoold
ydotoold &
```