from flask import Flask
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


@app.route("/play")
def play():
    global running
    running = True
    t = threading.Thread(target=animation_loop, daemon=True)
    t.start()
    return "play"


@app.route("/pause")
def pause():
    global running
    running = False
    return "pause"


if __name__ == "__main__":
    app.run(port=5000)