# My Audi head-up display stays off and the battery goes flat while parked. Could they be linked?

[RNG Research](https://rng-t.com/research/audi-head-up-display-battery-drain/?utm_source=github&utm_medium=referral&utm_campaign=research221)

Yes. Audi describes a case where a frozen head-up display keeps the data bus awake. This may drain the 12 V battery. Note how long the car was parked and what the MMI displayed. Was only the projection missing, or did the instrument cluster also go dark? If essential instruments are unavailable or the car instructs you to stop, do not continue driving. Get assistance.

US bulletin 2069055/3 includes model year 2021–2022 A8 and Q8 cars fitted with a head-up display. Confirm equipment by VIN. Module J794 at address 005F may repeatedly log U131C00, indicating a loss of communication with the display module. The key finding is that test 0019 identifies the head-up display as the reason the bus stays awake.

Why read one module and update another?

J794 reports the communication failure. For a confirmed case, Audi specifies updating the head-up display module J898 at address 0082 if needed. Ask for the sleep test result and software version. Leave fuse checks to the workshop. A 12 V warning alone with a functioning display is insufficient grounds for that update.

Did the image freeze before parking or did the projection disappear only after the battery went flat? Tell the shop which happened first.

Check the result of test 0019. If it names a different module, ask what evidence supports updating the head-up display.

Sources

Audi 2069055/3 · 1–2

---

- <https://static.nhtsa.gov/odi/tsbs/2023/MC-10231072-0001.pdf>

## Further reading

- [My Audi won’t start after a night parked. The shop says the battery is flat. What should I ask before replacing it?](audi-overnight-battery-discharge.md)
- [My Audi won’t start and the instruments stay dark. Is the battery flat?](../../library-306/en/audi-no-start-dark-cluster.md)
