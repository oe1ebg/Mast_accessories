# Mast accessories

by OE1EBG

Printed parts for portable masts and antennas.

| File | Parts |
| --- | --- |
| `Mast_Accessories_OE1EBG.FCStd` | base cup, guy line attachment, spike tip covers (round and square), top hook |
| `MastAdapter.FCStd` | clamp between mast and boom: 15.2 mm square socket, mast holes of 8, 10, 15 and 20 mm |
| `MastFenceHolder.FCStd` | clamps that hold a mast on a fence |

## Use a part in another project

[SOTA_Moxon](https://github.com/oe1ebg/SOTA_Moxon) and [foldable_quad_antenna](https://github.com/oe1ebg/foldable_quad_antenna) use the mast adapter. Clone this repository into the same folder as theirs, under the name `Mast_accessories`.

The antenna file holds the part as a SubShapeBinder, linked to `../Mast_accessories/MastAdapter.FCStd`. The binder stores a copy of the shape. The antenna file therefore opens and exports without this repository, but the copy does not change by itself.

To change the mast adapter:

1. Change it here, by hand in FreeCAD, and commit. Keep the body label and the origin (the centre of the square socket).
2. Refresh the copy in each antenna project: `just model` in the quad, `just refresh-shared` in the Moxon. Commit the antenna file.

`just check-shared` in the antenna projects tells you if a copy is old.

The text on the mast adapter uses the Salma Pro font. A recompute without the font keeps the text, but you need the font to change it.

## Licence

[CC BY-SA 4.0](LICENSE.txt)
