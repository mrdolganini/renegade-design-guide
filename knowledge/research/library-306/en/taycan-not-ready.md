# My Taycan won’t go into drive. Was it the charger?

[Read on RNG](https://rng-t.com/research/taycan-not-ready/)

Did charging never start, did the session finish before the 12 V battery went flat overnight, or is the car unable to enter drive readiness? Save the session end time and dashboard message. If the car is not ready to drive, contact roadside assistance and leave the high-voltage system alone.

For US Taycan Y1A cars from model years 2020–2021, Porsche describes two distinct cases. In 209/20, continued communication with a charger could increase the draw on the 12 V battery. In 215/20, a bootloader error in the high-voltage battery controller (BMC) could cause discharge or prevent drive readiness. Neither document establishes why a session would fail to start.

Which records point to the BMC?

Ask the workshop to check the Gateway section of the VAL for all four combinations, U112100 (FF0047, FF004A) and U011200 (FF0004, FF0071). Porsche rules out this particular bootloader error if any are missing. With a full match, the workshop can check programming history and the current BMC update procedure by VIN. On 2020 cars, E870 could still appear after the bootloader update. The 12 V battery itself needs a separate assessment.

The two main codes alone are insufficient. Ask for the details in brackets for each entry.

Keep the end time of the charging session and the first time the car failed to become ready. If the session never started, say so instead.

Sources

Porsche 215/20

Porsche 209/20

- <https://static.nhtsa.gov/odi/tsbs/2021/MC-10186362-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2020/MC-10185117-0001.pdf>

## Further reading

- [Why did my Taycan shift into N or P by itself as I stopped?](../../library-221/en/taycan-shifts-to-neutral-at-stop.md)
