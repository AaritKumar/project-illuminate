from flask import Flask, request
from flask_cors import CORS
import serial
import random
import threading
import time


app = Flask(__name__)
CORS(app)


arduino = serial.Serial("COM5", 9600, timeout=1)
time.sleep(2)


COMMANDS = ['r', 'l', 'L', 'R', 'd', 'u', 'U', 'D', 'c', 'h']
running = False

#Function to make Stick Man dance
def animation_loop():
    global running
    print("Dancing")
    while running:
        print("Randoming")
        cmd = random.choice(COMMANDS)
        print(cmd)
        arduino.write(cmd.encode())
        print(cmd.encode())
        time.sleep(0.5347)

#Function for if video is played
@app.route("/play")
def play():
    global running
    running = True
    t = threading.Thread(target=animation_loop, daemon=True)
    t.start()
    return "play"

#Function for if video is paused
@app.route("/pause")
def pause():
    global running
    running = False
    return "pause"

#Function for using ML Model to identify moves
@app.route("/identify", methods=["POST"])
def identify():
    data = request.get_json()
    command = data.get("command")
    if command in ["L", "R"]:
        arduino.write(command.encode())
    return "Identified", 204


if __name__ == "__main__":
    app.run(port=5000)