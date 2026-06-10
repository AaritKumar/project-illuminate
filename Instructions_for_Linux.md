1. sudo apt update
2. sudo apt install python3 python3-pip git
3. git clone https://github.com/AaritKumar/project-illuminate
4. cd project-illuminate
5. pip3 install -r requirements.txt
6. sudo usermod -a -G dialout $USER  → log out and back in
7. Install FastLED in Arduino IDE
8. Plug in Arduino, find port with ls /dev/ttyUSB* /dev/ttyACM*
9. Update server.py with your port
10. Upload project_framework.ino via Arduino IDE
11. python3 server.py
12. Open index.html in a browser