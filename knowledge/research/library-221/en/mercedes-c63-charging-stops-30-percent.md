# Why did my C 63 stop charging at exactly 30%?

[RNG Research](https://rng-t.com/research/mercedes-c63-charging-stops-30-percent/?utm_source=github&utm_medium=referral&utm_campaign=research221)

You plugged in last night and the app still shows 30%. Is a departure time set, and does the station report a pause? A useful clue is whether charging later resumed without reconnecting the cable.

What the departure time changes

US filing LI47.70-P-078339 describes an AC charging pause on series 206 plug-in hybrids. Charging resumes later with the aim of reaching 100% by departure. If you do not need a schedule, clear the departure time or select “Quick charging” in MBUX or the app where available. This is an AC session setting.

Before changing the schedule, save a screenshot showing departure time, current charge, target and pause status.

What if the indicator turns red?

Note where the red indication appeared. In the 2024 US C-Class sedan manual, a flashing red charging indicator at the vehicle socket means a vehicle malfunction is preventing charging. Do not treat it as the on-screen status described below.

LI47.70-P-077900 describes a red MBUX status in hot conditions while charging continues, with P0E5F97 in N83. Power may temporarily fall. This does not explain a terminated session or a different red warning.

If AC charging never starts and the target changes to 50% on its own, save screenshots from MBUX and the app. Check schedules, pauses and any third-party charging app access. LI54.10-P-080880 does not prescribe hardware replacement for this scenario.

If there is no schedule or charging fails to resume, save the exact message, time, charge level and station details. Follow the vehicle instructions and ask the workshop to check VIN, market and software. Never override a stop-charging warning.

Sources

Mercedes-Benz LI47.70-P-078339 v1

Mercedes-Benz LI47.70-P-077900 v1

Mercedes-Benz LI54.10-P-080880 v1

Mercedes-Benz · C Sedan MY24 · 208

---

- <https://static.nhtsa.gov/odi/tsbs/2024/MC-11007749-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2024/MC-11000706-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11036192-0001.pdf>
- <https://www.mbusa.com/content/dam/mb-nafta/us/owners/manuals/2024/2024-owners-manuals/MY24_C%20Sedan%20Owners%20Manual.pdf#page=210>

## Further reading

- [Why does the ESP light flash or stay on in my Mercedes-AMG C 63?](mercedes-amg-c63-w206-esp-light.md)
- [My C 63 E Performance won’t start. Can it still move on electric power?](../../library-306/en/mercedes-c63-e-performance-start.md)
