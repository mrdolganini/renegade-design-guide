# The liftgate module on my 2024 Durango shows up red on the scan. Does that confirm it needs a software update?

[RNG Research](https://rng-t.com/research/durango-2024-power-liftgate-plgm/?utm_source=github&utm_medium=referral&utm_campaign=research221)

Listen for a click. Does the latch release while the gate stays down, or is there no response at all? Note which controls work, whether the dash shows the gate as open and whether it latches securely. If it won’t latch, don’t drive.

On a US 2024 Dodge Durango WD with factory power liftgate option JRC, the first question for the shop is whether the scan tool can reach the power liftgate module (PLGM). If it can’t, ask for the No Response From ECU test. In case S2623000023, returned modules tested in working order. The test result determines whether replacement is warranted.

When does a software update make sense?

Bulletin 08-448-26 covers a PLGM software issue that can prevent opening, closing or latching on this configuration. Ask the shop to check the VIN, option code and module communication. Mention separately if only one switch fails or the gate sits unevenly and is hard to close. Those details alone don’t establish a software fault.

Ask what the scan actually showed. A module reporting no stored faults and one that never responds call for different checks.

Ask whether JRC appears on the build sheet. The broader no-communication case does not list that option as a requirement.

Sources

Stellantis · S2623000023

Stellantis · 08-448-26

---

- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11031337-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11041111-0001.pdf>

## Further reading

- [Why won’t my LX 600 liftgate rise after the battery was reconnected?](lexus-lx600-liftgate-battery-reconnection.md)
- [My Durango says ACC is unavailable after bumper work. What does C14A4-00 mean?](../../library-306/en/durango-bumper-repair-assistants.md)
