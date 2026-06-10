1. sudo apt update
2. sudo apt install python3 python3-pip 
3. sudo apt install git
4. git clone https://github.com/AaritKumar/project-illuminate
5. cd project-illuminate
6. pip3 install -r requirements.txt
7. sudo usermod -a -G dialout $USER  → log out and back in
8. Install FastLED in Arduino IDE
9. Plug in Arduino, find port with ls /dev/ttyUSB* /dev/ttyACM*
10. Update server.py with your port
11. Upload project_framework.ino via Arduino IDE
12. python3 server.py
13. Open index.html in a browser