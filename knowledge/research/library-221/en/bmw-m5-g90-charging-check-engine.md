# The check engine light came on when I plugged in my BMW M5 G90. How can I tell whether it actually charged?

[RNG Research](https://rng-t.com/research/bmw-m5-g90-charging-check-engine/?utm_source=github&utm_medium=referral&utm_campaign=research221)

The engine light appeared after you plugged in. First check whether the car actually received energy. BMW describes cases on the M5 G90 plug-in hybrid sedan where the light comes on while AC charging continues normally. US records cover model years 2025 and 2026. Equipment and software determine whether the guidance applies.

Reconstruct the session

In the US My BMW App, go to Vehicle → Charging → Charging history and choose a completed session. Compare plug-in time, energy delivered and charging duration with the station record. Incomplete vehicle data can leave a session missing. Note the target, actual battery level, stop time and messages on both screens.

Read the workshop report

With charging working normally, 031BFC concerns the charging unit’s capacitor discharge diagnostic. BA0023 can appear alongside BA0008. Bulletins 61 19 25 and 61 22 25 describe a 7.4 or 11 kW CCU-03 with software integration levels from 24-07-500 through 25-11-5xx. The workshop checks the level before considering an update. The separate 0318E2 case in 61 23 25 involves a 7.4 kW CCU-03 and a third-party 120 V Level 1 charger in the US. Other supplies require their own assessment.

If energy delivery really stopped

These three bulletins do not establish the reason. The car may automatically try to resume after an unplanned interruption. BMW USA says you cannot force a restart of that interrupted session from the app. Follow the vehicle message. If it happens again, ask the workshop to compare the station log with CCU memory before considering replacement.

For 0318E2, photograph the charger label. In the case BMW describes, the vehicle was limited to 12 A while the charger allowed 16 A. Do not change the current to try to reproduce the fault.

Sources

BMW USA · 61 19 25 · rev. 2

BMW USA · 61 22 25 · rev. 1

BMW USA · 61 23 25 · rev. 1

My BMW USA · Charging history

My BMW USA · Charging interruption

My BMW USA · Missing data

---

- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11030053-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11030052-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11030051-0001.pdf>
- <https://faq.bmwusa.com/s/article/My-BMW-App-Charging-Charging-history-Information-on-charging-processes-Jp6TX>
- <https://faq.bmwusa.com/s/article/My-BMW-App-Charging-Restart-charging-process-after-charging-interruption-F7AHR>
- <https://faq.bmwusa.com/s/article/My-BMW-App-Charging-Charging-history-No-data-available-FR2dc>

## Further reading

- [My BMW M5 showed a brake warning after programming. What should I check?](bmw-m5-g90-brake-warning-after-update.md)
- [My M5 G90 jerks while parking in electric mode. Does the rating on my home charger establish bulletin coverage?](../../library-306/en/bmw-m5-g90-electric-parking-jerk.md)
