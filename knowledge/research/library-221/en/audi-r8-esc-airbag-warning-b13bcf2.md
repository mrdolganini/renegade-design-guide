# Why is the airbag light still on after the ESC light went out on my Audi R8?

[RNG Research](https://rng-t.com/research/audi-r8-esc-airbag-warning-b13bcf2/?utm_source=github&utm_medium=referral&utm_campaign=research221)

Both lights came on together. The next time you switched on the ignition, only the airbag light stayed on. On a US model year 2017 Audi R8 4S, ask for a prompt scan of both systems. An ABS light alone does not identify this particular case.

Why the lights behave differently

When the ABS/ESC controller J104 detects a relevant fault, it disables automatic braking after an initial collision. Airbag controller J234 records B13BCF2. If the fault was intermittent and does not recur, the ESC light may go out at the next ignition cycle. Multi-collision braking remains unavailable while J234 holds the code. That code alone cannot tell you whether the airbags will deploy.

What to save before the visit

Stop somewhere safe, follow the vehicle’s instructions and contact roadside assistance. Note which light came on first. Avoid clearing codes or cycling the ignition to make the light go out. After 40 ignition cycles without a recurrence, the original ABS record may disappear.

Ask the workshop to save a full ODIS scan with Guided Fault Finding. If there is a relevant underlying fault, the technician addresses it first. Audi also provides a procedure for clearing B13BCF2 when no explanatory code remains. Once cleared, the workshop checks for returning faults on a road test. A repeat warning calls for an immediate rescan. Replacing J234 will not resolve this specific issue.

Ask for both modules’ records before any faults are cleared. Address 0003 identifies ABS/ESC (J104) and 0015 identifies the airbag controller (J234). Report an ABS light on its own separately.

Audi US documents

Audi · 2056406/5 · 1–2

Audi ATU · 22–24

---

- <https://static.nhtsa.gov/odi/tsbs/2024/MC-11002933-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2016/SB-10106088-2280.pdf>

## Further reading

- [Several lights come on when I start my 2019 TT. Is a photo of the ABS warning enough?](audi-tt-2019-warning-lights-j500.md)
- [Both ABS and ESC lights came on in my Audi. Do I need a new sensor?](audi-abs-esc-wheel-speed-signal.md)
