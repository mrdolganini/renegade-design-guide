# My Cybertruck missed its charge limit. Did charging stop or never start?

[RNG Research](https://rng-t.com/research/cybertruck-charge-limit-not-reached/?utm_source=github&utm_medium=referral&utm_campaign=research221)

Did the display show incoming power from the charger? If it showed charging power and the range gained during the session increased before charging stopped, the session had started. An unchanged battery percentage alone cannot tell you that.

Why the port is blue

In the US manual, steady blue means connected without charging. Check the schedule. Blinking blue means the vehicle is communicating before power transfer begins. With Powershare, blinking green can also mean the truck is supplying power. Check the direction on the display.

Two alerts that distinguish the events

With CP_a053, the truck detects the handle but the station is not communicating, so charging cannot begin. With CP_a046, charging stopped when communication with the equipment was lost. Red indicates charging has stopped due to a fault. Colour alone cannot identify a failed part.

Check Supercharging history or ask the operator for start and end times and energy delivered, if available. Save the alert, charge limit and station ID. A plug-in timestamp alone does not establish that charging began. Never use damaged equipment.

No receipt does not mean charging never started. If the station shows more than zero kWh delivered for that session, energy did flow. If no station record is available, note the time and the alert on the screen.

Tesla US sources

Tesla · Charging Instructions · Charge Port Light

Tesla · Troubleshooting Alerts · CP_a053 / CP_a046

Tesla · Supercharging · Charging History

---

- <https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-06CC33AC-2D99-4E39-8E8A-B4248FA1FD9C.html>
- <https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-9A3F0F72-71F4-433D-B68B-0A472A9359DF.html>
- <https://www.tesla.com/support/charging/supercharging>

## Further reading

- [Why is my Tesla slower to accelerate and taking longer to charge?](tesla-reduced-acceleration-slow-charging.md)
- [A temperature reading in my Cybertruck’s Off-Road Vitals turned yellow or red. Is it a motor or the battery?](cybertruck-off-road-vitals-temperature.md)
- [My Cybertruck screen restarted after an update. How can I check the timing?](cybertruck-display-restart-after-update.md)
