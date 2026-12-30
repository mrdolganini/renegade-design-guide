# My Audi MMI restarts as soon as it tries to read the maps. What should I check?

[Read on RNG](https://rng-t.com/research/audi-mmi-loading-error/)

Photograph the error while parked. Note whether it appears before your phone connects and whether the maps were recently updated. A restart only when searching contacts is a separate clue. Do not format the storage yourself. Selecting the wrong partition can disable the unit.

The map recovery procedure here covers US Audi A5 F5 model years 2018–2019 and TT 8S model years 2016–2019 with MIB2 High. Ask the workshop to verify the VIN and hardware. In module J794 at address 005F, B126CF0 indicates a navigation database fault and B126CF1 indicates a missing database. The two codes need not occur together.

Will another map download fix it?

If the workshop confirms database corruption and bulletin 2057052/4 applies, the technician uses ODIS to prepare only the navigation partition and reinstalls the full maps from an SD card. An online update cannot perform that restore after formatting. Ask the workshop to check that navigation loads and the restarts have stopped. MIB3 has a separate procedure even if the code looks familiar.

Check the infotainment designation in the report. Keep the plus sign in MIB2+ High when matching a procedure. It is a different designation from MIB2 High.

Check whether the job was a routine map update or recovery after a read error. For recovery, ask the shop to demonstrate that the map loads and route guidance starts before you collect the car.

What if MMI restarts on the road without a map error?

For US model year 2017 TT and R8 cars with MIB2 High, Audi bulletin 2059383/1 directs the shop to check the Clu10 update first. The TT and R8 have separate entries in the software table. Report whether audio stopped, the instruments remained visible or only the phone interface disappeared. A reboot alone does not establish map corruption. If you cannot see your speed or critical warnings, stop safely and get help.

Sources

Audi 2057052/4 · 1–2, 5–7

Audi 2037809/10

Audi MIB3 · 2062115/14

Audi USA 2059383/1 · 1–2

- <https://static.nhtsa.gov/odi/tsbs/2021/MC-10194377-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2023/MC-10233737-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2025/MC-11017617-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2020/MC-10174555-0001.pdf>
