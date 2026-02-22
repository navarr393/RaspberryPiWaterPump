from gpiozero import OutputDevice
from time import sleep

# relay pin
RELAY_PIN = 17
relay = OutputDevice(RELAY_PIN, active_high=False, initial_value=False)


for i in range(50):
    print(i)
    print("relay off")
    relay.off()
    sleep(0.25)

    print("relay on")
    relay.on()
    sleep(0.25)
    

print("relay off")
relay.off()

