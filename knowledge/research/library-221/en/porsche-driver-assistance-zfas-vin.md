# Several Porsche assists are unavailable. Why check the VIN in the camera data?

[RNG Research](https://rng-t.com/research/porsche-driver-assistance-zfas-vin/?utm_source=github&utm_medium=referral&utm_campaign=research221)

Several white assistance warnings have appeared together. Record them when parked. Do not rely on unavailable functions. Follow the vehicle instructions and pull over safely if continuing would be unsafe.

Which entry matters?

US bulletin 37/26 dated 29 April 2026 covers Cayenne 9YA and 9YB and Panamera YAA and YAB from model year 2024. The documented case requires a passive C12B3F3 entry with detail 036015 in the assistance controller ZFAS. Ask for the status and both numbers before the memory is cleared.

One digit changes the meaning

The list in 2503.3 identifies 036015 as an invalid or default VIN in the front camera calibration data. The adjacent C12B3F2 (036014) describes a VIN mismatch. These are separate entries. A dashboard warning alone cannot select the procedure.

What Porsche specifies

For a matching complaint and fault pattern, the workshop recalibrates the front camera to overwrite the incorrect identifier. Component replacement does not resolve this particular pattern. A baseline wheel alignment measurement is outside this procedure. Collision repairs may carry separate requirements, so check the specific operation.

At the end of procedure 37/26 the workshop reads and clears the fault memory. Ask for the original entry and its status before work begins, then keep the calibration result separately.

If the report only names the camera, request the complete assistance controller entry with its fault status.

Sources

Porsche · 2503.3 · 33

Porsche · 37/26 · 1–2

---

- <https://static.nhtsa.gov/odi/tsbs/2025/MC-11026391-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11032436-0001.pdf>

## Further reading

- [One camera view goes black in reverse but the others still work. Is my Porsche recalled?](porsche-rear-camera-partial-image-recall.md)
- [My Porsche driver aids came back after a restart. Do I need a new module?](../../library-306/en/porsche-assistants-offline.md)
