# ESP32 Keypad: Projektinfo

## Hardware

| Eigenschaft | Wert |
|---|---|
| Board | MH-ET LIVE ESP32 MiniKit |
| Chip | ESP32 (klassisch, WROOM-32), kein natives USB |

## Arduino IDE Einstellungen

- Board: **ESP32 Dev Module**
- Baudrate Serial: **115200**
- Port (Linux): `/dev/ttyUSB0` (kann variieren, siehe `/dev/serial/by-id/`)
- Beim Upload: Serial Monitor schließen, Port darf nicht belegt sein

## Pinbelegung

| Funktion | GPIO | Hinweis |
|---|---|---|
| LED | 25 | mit Vorwiderstand 220 bis 330 Ω |
| Knopf 1 | 27 | gegen GND, `INPUT_PULLUP`, gedrückt = LOW |

## Pins, die man meiden sollte

- GPIO 6 bis 11: hängen am Flash, nie benutzen
- GPIO 34, 35, 36, 39: nur Eingang, **kein** interner Pull-up
- GPIO 0, 2, 12, 15: Boot-Pins, können den Start stören
- GPIO 1, 3: UART (USB-Seriell)

## Serielles Protokoll (PC <-> ESP32)

| Richtung | Nachricht | Bedeutung |
|---|---|---|
| PC -> ESP32 | `WHO?` | Wer bist du? |
| ESP32 -> PC | `DEVICE:KnopfBox` | Kennung des Geräts |
| ESP32 -> PC | `1` | Knopf wurde gedrückt |

Jede Nachricht endet mit `\n`.

## Stolpersteine

- ESP32 startet neu, wenn der Port geöffnet wird: in Python ca. 2 s warten
- Linux: Benutzer muss in Gruppe `dialout` sein
- Serial Monitor und Python-Skript können nicht gleichzeitig den Port nutzen
- Bei Knöpfen: Flankenerkennung nutzen (`buttonPressed`), sonst kommt die Meldung dauernd

## ToDo

- [ ] `WHO?`-Handshake testen
- [ ] Python-Skript, das das Gerät automatisch findet
- [ ] Mehrere Knöpfe
- [ ] Später: Desktop-Programm (Qt/C++)