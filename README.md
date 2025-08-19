# The Setup
This project uses the OKdo LD06 Lidar sensor plugged into a raspberry pi pico to read the data, which then sends that data over serial to a computer to visualise.

The pico is running MicroPython with the LD06 hooked up to a set of UART pins and an independent 5v power supply as the pico cannot supply 5v.

## Why bother?
It is evident from this set up that the pico isn't necessary and makes this setup worse, since the data is then sent to the pc at a slower rate than it is gathered from the lidar sensor. It would be better to replace it with a serial to usb converter and read it directly, but this project is my first time using the pico and MicroPython so why not mess around a bit

# The Pico
Using this [datasheet](https://docs.rs-online.com/c099/A700000007824693.pdf) connect the uart pins from the LD06 sensor (pin 1 and pin 2) to a set of uart pins on the pico using this [pinout](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf)

Edit the uart pins in pico/main.py, and save the contents of the pico folder to the pico

Ensure the LD06 is powered up before or at the same time as the pico, other the program will crash.

# Computer
Connect the pico via USB and find the serial port name it is connected under. Edit the serial port name in pc/viz.py to match, then run it so visualise the data from the LD06. 