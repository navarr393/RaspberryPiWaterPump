from gpiozero import OutputDevice
from time import sleep

# relay pin
RELAY_PIN = 17

#Start the relay in off even though it says high = true
relay = OutputDevice(RELAY_PIN, active_high=True, initial_value=True)


for i in range(5):
    print(i)
    print("relay off")
    relay.off()
    sleep(2)

    print("relay on")
    relay.on()
    sleep(5)
    

print("relay off")
relay.off()

