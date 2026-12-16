# What happens when width and offset change together?

[Renegade Design](../README.md) · 2026-12-16

Changing an 8.5-inch ET35 wheel to a 9.5-inch ET30 wheel moves the outer nominal edge 17.7 mm outward and the inner nominal edge 7.7 mm inward. These are illustrative inputs, independent of any RNG vehicle specification.

## Derive both changes

Hold the mounting plane fixed. A wider rim adds half the width difference to each side. Increasing positive offset moves the centre inboard. See [Tire Rack on wheel offset](https://www.tirerack.com/upgrade-garage/what-is-wheel-offset).

    half_change_mm = (new_width_in − old_width_in) × 12.7
    delta_ET_mm = new_ET_mm − old_ET_mm
    outward_mm = half_change_mm − delta_ET_mm
    inward_mm = half_change_mm + delta_ET_mm

For the example above, half the width change is 12.7 mm and the offset change is −5 mm. A negative result means that edge retreats. The sum of both results equals the full width change in millimetres.

## What is missing from this calculation?

Nominal width describes the spacing at the bead seats. Flange shape, tyre bulge, brake clearance, spoke profile, steering travel and suspension movement are outside the calculation. An extension advertised as 30 mm does not establish 30 mm of usable clearance.

Download [the interactive calculator](../index.html) and open it locally. Compare each axle independently. [Request an exact specification](wheels.md).

[Browse projects](../catalog/builds.md) · [Reading a listing](../METHOD.md)
