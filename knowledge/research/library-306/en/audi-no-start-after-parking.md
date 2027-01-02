# My Audi won’t start after parking. Does U300100 mean I need a new control unit?

[Read on RNG](https://rng-t.com/research/audi-no-start-after-parking/)

If the check engine light comes on or the engine won’t start, note whether the instrument cluster lights up and whether the starter turns the engine over. Avoid repeated start attempts. Call for assistance if the car won’t start. Save the scan report before any codes are cleared.

Audi’s US bulletin 2060565/1 from September 2020 covers model year 2019 A6, A7, A8 and Q8 cars with the 3.0 TFSI. The engine control module J623 at address 0001 stores a static U300100 that cannot be cleared. It indicates an improper shutdown. Audi links this case to a low voltage event. The reason for the voltage drop needs separate investigation. The engine may still start with the warning light on.

What if the instrument cluster stays dark?

If the cluster stays dark after the car has gone to sleep, the engine does not crank and the workshop cannot communicate with the vehicle, bulletin 2054355/1 describes a different case involving gateway J533. Ask which modules responded and whether the code was static. When the U300100 conditions match, the technician checks the VIN, module number and software against the table on page 2 and updates J623 through SVM if needed. The code alone does not justify replacing the module or the battery.

Ask whether the scan tool could reach gateway J533 at address 0019 during the failure. This distinguishes a loss of communication from a stored engine fault.

Ask if the fault in J623 remained after the workshop tried to clear it. In this case it cannot be cleared.

Sources

Audi 2060565/1

Audi 2054355/1 · J533

- <https://static.nhtsa.gov/odi/tsbs/2020/MC-10180109-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2019/MC-10156501-0001.pdf>

## Further reading

- [My Audi won’t start after a night parked. The shop says the battery is flat. What should I ask before replacing it?](../../library-221/en/audi-overnight-battery-discharge.md)
