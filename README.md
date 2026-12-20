<img src="Images/3d.png" alt="3d render" width="600">

# Mornigong_display
Welcome all to my project mornigong, and this part of it: Mornigong display.
This project uses a cheap aliexpress eink raw screen (Image below), a raspberry pi zero 2 w, and a custom made driver board for the screen.
<img src="Images/screen.png" alt="Screen" width="600">
## The board I made
<img src="Images/schematic.png" alt="Schematic" width="600">
This is the schematic of my board. The connector is an FPC 24 pin cable, carrying SPI data, and power for the screen. As the screen has no power onboard, I had to make the power boost circuit too. It is largely based on the official Waveshare esp32 driver board V3.(Source: https://files.waveshare.com/wiki/E-Paper-ESP32-Driver-Board/E-Paper_ESP32_Driver_Board_V3.pdf?)
<img src="Images/pcb.png" alt="PCB" width="600">
This is the final PCB layout, and routing. Everything is close to the components it needs to be. (Or I hope so...)
<img src="Images/table.png" alt="Table of resistors" width="600">
This is a help table for the resistor voltages with the reference numbers.

## How it works
The InkyPi software runs on the Raspberry Pi zero 2w, and outputs SPI data and 5v to the hat. The hat passes the SPI on towards the screen through the 24 pin ribbon cable. As the screen I chosse stays cheap due to the fact that it does not have on board power regulation, I had to integrate that into the hat. The hat converts the 5v prodced by the Pi to the needed voltages, and also passes it on through the ribbon cable. (The screen needs 20v, and biig power boosts when triggering a change, as E-ink screeens only need power when changing the displayed stuff.)
## Software
The software I used, is as open-source project, called Inkypi, made by Faith Ak. (https://github.com/fatihak/InkyPi)
### Installation guide
- Write an image of an official Raspberry pi OS lite 64bit on your sdcard/usb drive.
- Clone the repository: ```git clone https://github.com/fatihak/InkyPi.git```
- Navigate to the project directory: ```cd InkyPi```
- Run the installation script with sudo: ```sudo bash install/install.sh -W epd7in5b_HD``` (as the screen I am using is an exact copy of the Waveshare 7.5 in model.)
- Restart your pi
- Head to https://<your_pi_ip> for configuration and first time setup.

### Example software
There is a copy of an example software in this repo, called "ex_software.bin" which is an image of the directory of Inkypi on my RPI with my screen model.

# Important
- This project is not tested yet, it only works in theory.
- All the credits go to Faith ak, for the Inkypi software.
- There are two 0 resistors tied to US B1 pin. This is due to the fact that some screen models need that tied to Gnd, and others to 3.3v. ONLY ONE NEEDS TO BE CONNECTED, WITHOUT RESISTOR! In this project it needs to be TIED TO GND!
# BOM
| Reference number | Description | LCSC part number | Needed number | Minimum order number | Price of minimal order number/needed number ($) | Link |
|---|---|---:|---:|---:|---:|---|
| C7, C8, C10, C12, C13, C14, C15, C16, C17, C18, C19 | 1 uF 50 V X7R 0805 MLCC, Kyocera AVX 08055C105KAT2A | C2167382 | 11 | 15 | 2.5 | [LCSC](https://www.lcsc.com/product-detail/C2167382.html) |
| C20 | 10 uF 25 V X5R 0805 MLCC, Samsung CL21A106KAYNNNE | C15850 | 1 | 20 | 0.88 | [LCSC](https://www.lcsc.com/product-detail/C15850.html) |
| C21 | 100 nF 50 V X7R 0805 MLCC, Samsung CL21B104KBCNNNC | C1711 | 1 | 20 | 0.28 | [LCSC](https://www.lcsc.com/product-detail/C1711.html) |
| D1, D2, D3 | Schottky diode 30 V 0.5 A SOD-123, onsemi MBR0530T1G | C82046 | 3 | 10 | 0.63 | [LCSC](https://www.lcsc.com/product-detail/C82046.html) |
| L1 | 47 uH shielded inductor 4.8x4.8x2.8 mm, Bourns SRR4028-470Y | C2041925 | 1 | 1 | 0.43 | [LCSC](https://www.lcsc.com/product-detail/C2041925.html) |
| Q1 | N-MOSFET 30 V SOT-323, Vishay Si1308EDL-T1-GE3 (Si1304BDL helyett) | C469327 | 1 | 5 | 1.31 | [LCSC](https://www.lcsc.com/product-detail/C469327.html) |
| R1 | 0.47 ohm 1% 0805, Yageo RL0805FR-070R47L | C705493 | 1 | 50 | 0.73 | [LCSC](https://www.lcsc.com/product-detail/C705493.html) |
| R2 | 100 kohm 1% 0805, Yageo RC0805FR-07100KL | C96346 | 1 | 100 | 0.47 | [LCSC](https://www.lcsc.com/product-detail/C96346.html) |
| R3 | 10 kohm 1% 0805, Yageo CFR-25JT-52-10K | C3494467 | 1 | 50 | 0.64 | [LCSC](https://www.lcsc.com/product-detail/C3494467.html) |
| R5 | 3 ohm 1% 0805, Yageo RC0805FR-073RL | C137528 | 1 | 50 | 0.94 | [LCSC](https://www.lcsc.com/product-detail/C137528.html) |
| U1 | FPC connector 24 pin 0.5 mm, SHOU HAN FPC 0.5-24P | C6364666 | 1 | 5 | 0.86 | [LCSC](https://www.lcsc.com/product-detail/C6364666.html) |
| J1 | 2x20 pin 2.54 mm pin header | C2977589 | 1 | 5 | 1.62 | [LCSC](https://www.lcsc.com/product-detail/C2977589.html) |
| — | Screen | — | 1 | 1 | 15 | [AliExpress](https://www.aliexpress.com/item/1005006901112592.html) |
| — | Raspberry Pi Zero 2 W | — | 1 | 1 | 20 | [Pi-Shop](https://www.pi-shop.hu/raspberry-pi-zero-2-w?) |
| — | PCB manufactured by JLCPCB | — | 1 | 1 | 4 | Cannot link quote; proof of cost can be found in pics |
|  |  |  |  | **Total cost:** | **50.29** |  |
