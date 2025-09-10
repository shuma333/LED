from flask import Flask //fの小文字大文字注意
import RPi.GPIO as GPIO

app = Flask(__name__)

LED_PIN = 18
GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)

@app.route("/")　//基本UI（最初の画面）
def index():
    return """
        <h1>LED Control</h1>
        <a href="/on"><button>LED ON</button></a>
        <a href="/off"><button>LED OFF</button></a>
    """

@app.route("/on") //オン押したときの処理
def led_on():
    GPIO.output(LED_PIN, GPIO.HIGH)
    return "LED is ON"

@app.route("/off")　//オフ押したときの処理
def led_off():
    GPIO.output(LED_PIN, GPIO.LOW)
    return "LED is OFF"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
