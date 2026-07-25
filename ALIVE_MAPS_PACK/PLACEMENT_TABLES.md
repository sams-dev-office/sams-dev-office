# ALIVE MAPS — TOP-DOWN PLACEMENT TABLES (2026-07-18)

One grid map per track (`map_<id>_topdown.png`, same folder). North is up. Columns A-J west->east, rows 1-10 north->south. Cell sizes differ per track (listed below). The black line is the road (from the BAKED elevation centerlines - true build geometry), red square = START/finish + travel direction, blue dots = numbered corners C1, C2... in driving order.

**How to direct placement:** write rows into the track's table below (or just tell me in chat): `cell | item filename | note`. I translate cells to world coordinates and wire them into the landmarks config. Items OUTSIDE the path cells = safe background; items in path cells go on the verge/backdrop, never the racing corridor.

## grand_meadow — sunlit farm country
![map](map_grand_meadow_topdown.png)
- Cell size ~82x64 m | START at **D2** | corners: C1=C4, C2=D5, C3=B5, C4=B7, C5=A9, C6=C9, C7=C6, C8=D7, C9=C8, C10=F8, C11=I9, C12=G9
- Road passes through: D2 C2 C3 C4 D4 D5 D6 C5 B5 B6 B7 B8 A8 A9 B9 C9 C8 C7 C6 D6 D7 D8 C8 C9 D9 E9 F9 F8 G7 H8 I9 H9 H10 G9 G8 H8 I8 I7 J7 J6 ...

| Cell | Item (filename from prompt pack) | Direction note |
|---|---|---|
| | | |

## starlight — night city waterfront promenade
![map](map_starlight_topdown.png)
- Cell size ~53x59 m | START at **F1** | corners: C1=I6, C2=I8, C3=G9, C4=E9, C5=D10, C6=A7, C7=B6, C8=B4
- Road passes through: F1 G1 H1 H2 I2 I3 J3 J4 J5 I5 I6 I7 I8 I9 H9 G9 F9 E9 D9 D10 C10 C9 B9 B8 A8 A7 B7 B6 B5 B4 B3 C3 C2 D2 E2 E1 F1

| Cell | Item (filename from prompt pack) | Direction note |
|---|---|---|
| (example) B4 | `starlight/bldg_tower_block_a.glb` | skyline row behind the west straight |
| | | |

## speedrome — night stadium bowl
![map](map_speedrome_topdown.png)
- Cell size ~47x37 m | START at **F2** | corners: C1=H1, C2=H8, C3=G8, C4=F10, C5=E7, C6=D8, C7=C8, C8=C1
- Road passes through: F2 G2 G1 H1 H2 I2 I3 J3 J4 J5 J6 I6 I7 I8 H8 G8 G9 F9 F10 F9 E9 E8 E7 E8 D8 C8 B8 B7 B6 A6 A5 A4 A3 B3 B2 C2 C1 D1 D2 E2

| Cell | Item (filename from prompt pack) | Direction note |
|---|---|---|
| | | |

## canyon_coil — red-rock desert canyon (red road)
![map](map_canyon_coil_topdown.png)
- Cell size ~70x52 m | START at **I6** | corners: C1=B8, C2=B5, C3=D7, C4=B3, C5=G4, C6=D3, C7=C3, C8=G2, C9=J3, C10=H5
- Road passes through: I6 H6 H7 G8 G9 F9 E9 D10 C10 B9 B8 C8 D8 E8 E7 F7 F6 F5 E5 D5 C5 B4 B5 B6 C6 D6 D7 C7 B7 B6 A6 A5 A4 B4 B3 C4 D4 E4 F4 G4 ...

| Cell | Item (filename from prompt pack) | Direction note |
|---|---|---|
| | | |

## frostfang — alpine snow pass
![map](map_frostfang_topdown.png)
- Cell size ~55x51 m | START at **E1** | corners: C1=I6, C2=J8, C3=H9, C4=G9, C5=F10, C6=D9, C7=C10, C8=B9, C9=C7
- Road passes through: E1 F1 G1 H1 H2 I2 I3 J3 J4 J5 I5 I6 I7 J7 J8 I8 I9 H9 G9 F9 F10 E10 E9 D9 D10 C10 C9 B9 B8 C8 C7 B7 B6 A6 A5 A4 B4 B3 C3 C2 ...

| Cell | Item (filename from prompt pack) | Direction note |
|---|---|---|
| | | |

## shores — beach resort coast
![map](map_shores_topdown.png)
- Cell size ~49x43 m | START at **E2** | corners: C1=I3, C2=I6, C3=J7, C4=F10, C5=E8, C6=D10, C7=A7, C8=B5, C9=A3
- Road passes through: E2 F2 G2 H2 I2 I3 I4 I5 I6 I7 J7 J8 I8 I9 H9 H10 G10 F10 F9 E9 E8 E9 D9 D10 C10 C9 B9 A8 A7 A6 B6 B5 B4 B3 A3 B2 C2 C1 D1 E1 ...

| Cell | Item (filename from prompt pack) | Direction note |
|---|---|---|
| (example) D2 | `shores/bldg_resort_hotel.glb` | face the sea, behind C1 outside |
| (example) F5 | `shores/prop_beach_umbrella_set.glb` | cluster of 5 on the inside beach |
| (example) E2 | `shores/prop_lifeguard_tower.glb` | near START, watches the straight |
| | | |

## bramble — foggy overgrown forest
![map](map_bramble_topdown.png)
- Cell size ~45x50 m | START at **E1** | corners: C1=J2, C2=I4, C3=J5, C4=H6, C5=J8, C6=H9, C7=F9, C8=D10, C9=B9, C10=C8, C11=A7, C12=B5
- Road passes through: E1 F1 G1 H1 I2 J3 I3 I4 I5 J5 I6 H6 H7 I7 I8 J8 I8 I9 H9 G9 F9 E9 E10 D10 C10 C9 B9 C8 C7 B7 A7 B6 B5 B4 A4 B3 C3 C2 D2 E2 ...

| Cell | Item (filename from prompt pack) | Direction note |
|---|---|---|
| | | |

## pinwheel — seaside funfair
![map](map_pinwheel_topdown.png)
- Cell size ~49x47 m | START at **E1** | corners: C1=I3, C2=I5, C3=J6, C4=I8, C5=G8, C6=F9, C7=D9, C8=D10, C9=A7, C10=B6, C11=A4
- Road passes through: E1 F1 G1 H1 H2 I2 I3 I4 I5 I6 J6 J7 I7 I8 H8 G8 F8 F9 E9 E8 D9 D10 C10 B9 B8 A8 A7 B7 B6 B5 A5 A4 A3 B3 B2 C2 C1 D1 E1

| Cell | Item (filename from prompt pack) | Direction note |
|---|---|---|
| | | |

## ember — volcanic ashfield
![map](map_ember_topdown.png)
- Cell size ~40x41 m | START at **E1** | corners: C1=J4, C2=H5, C3=J6, C4=H8, C5=J9, C6=F9, C7=B9, C8=B7, C9=A6, C10=B5, C11=A4
- Road passes through: E1 F1 G1 H1 I1 I2 J2 J3 J4 J5 I5 H5 I5 I6 J6 J7 I7 H8 I8 I9 J9 I9 I10 H10 G10 G9 F9 E9 D10 C10 B10 B9 B8 B7 A7 A6 B6 B5 B4 A4 ...

| Cell | Item (filename from prompt pack) | Direction note |
|---|---|---|
| | | |
