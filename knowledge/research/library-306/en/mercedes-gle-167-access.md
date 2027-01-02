# Mercedes-Benz GLE 167 · My GLE wouldn’t unlock this morning. Why check which modules stayed awake?

[Read on RNG](https://rng-t.com/research/mercedes-gle-167-access/)

Ask the shop to save the electrical system history before clearing events. A discharged starter battery does not explain what drained it. Note the parking time, message and whether the spare key worked.

Mercedes document LI54.10-P-071596 version 1 from 2020, filed in the US, lists series 167. For a GLE, check the VIN, options and software versions. The document gives no full model year range and cannot explain every no-start.

What to ask the shop

U116000 in the electronic ignition switch (EZS) points to a module keeping the network awake. Specific software versions for ESP and LED headlamps are among the possibilities. CAN activity lasting at least 40 minutes without U116000 leads to a separate EZS check.

For the headlamp check, the document specifies software A2479026401 and one of the equipment codes 631, 632, 640, 641 or 642. LED lamps alone cannot confirm a match. Ask for the activity log and the software version recorded before repair. The 40 minutes refer to network activity, not how long the car was parked.

Sources

Mercedes-Benz LI54.10-P-071596

- <https://static.nhtsa.gov/odi/tsbs/2020/MC-10179957-9999.pdf>

## Further reading

- [Mercedes-Benz SmartKey · The key is inside. Where is the marked spot the display refers to?](../../library-221/en/mercedes-smartkey-marked-position.md)
