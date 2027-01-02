# Several camera views on my Urus went blank at once. What should I ask for before approving a control unit replacement?

[RNG Research](https://rng-t.com/research/urus-camera-views-zfas/?utm_source=github&utm_medium=referral&utm_campaign=research221)

A single camera or its video connection can disrupt the entire surround view. Check your surroundings directly while images are missing or distorted. Stop the manoeuvre if you cannot see clearly.

For the Urus bulletin dated 06 May 2019 in the US NHTSA archive, ask for the software version of J1121 at address 00A5. Only 0257, 0259, 0290, 0291 and 0293 are listed. The all-model-years heading at that date does not establish coverage for the later Urus SE.

Which view does the code refer to?

B127C04 points to the front camera, B127D04 to the rear, B127E04 to the left and B127F04 to the right. Note which image dropped out first and whether the lens fogged up. Even an internal B200FFA fault is insufficient grounds to order J1121.

Ask the shop to compare persistent and intermittent faults after full network shutdown and check the camera, video cable, connectors and signs of moisture. If the problem followed a repair, identify what was removed. Calibration requirements depend on the operation and must be checked separately by VIN.

For an isolated camera fault, the shop waits for the ANIMA selector lights to go out. That tells the technician the network has shut down fully. If the fault persists, the next check is that camera’s video connection.

For example, with B127F04 ask whether the right camera fault is still present. Losing the surround view does not mean every camera has failed.

Sources

Lamborghini BI.11.19 rev. 01

---

- <https://static.nhtsa.gov/odi/tsbs/2019/MC-10162708-9999.pdf>

## Further reading

- [My Urus runs rough but the check engine light is off. Can it still be misfiring?](lamborghini-urus-rough-running-no-mil.md)
- [Driver assistance unavailable after an Urus wheel alignment. Was calibration required?](../../library-306/en/urus-assistance-after-alignment.md)
