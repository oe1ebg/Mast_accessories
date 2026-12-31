"""Compare the shared parts in an antenna file with their source files.

An antenna file holds a shared part as a SubShapeBinder. The binder stores a copy of the shape, so
the file also works without this repository. After a change here, that copy is old until the antenna
file is recomputed, and an export then uses the old shape without an error. This check finds that.

Run it from the antenna repository, with this repository cloned beside it:

Check:    FCSTD=Moxon_OE1EBG.FCStd freecadcmd ../Mast_accessories/scripts/check_shared_parts.py
Refresh:  FCSTD=Moxon_OE1EBG.FCStd SHARED=update FreeCAD ../Mast_accessories/scripts/check_shared_parts.py

The check ends with 0 if all copies are current, 1 if one is old, 2 if it could not compare them.
Refresh recomputes only the binders and saves the file. It needs the GUI program, because freecadcmd
would save the file without its colours and visibility.
"""
import os
import sys
import traceback

import FreeCAD as App


def say(text):
    # The GUI program shows print() only in its report view
    os.write(1, (text + "\n").encode())


def difference(a, b):
    """Volume in mm3 that only one of the two shapes has. The boolean cut is slow, so equal shapes skip it."""
    if abs(a.Volume - b.Volume) < 0.01 and len(a.Faces) == len(b.Faces) and all(
            (f.CenterOfMass - g.CenterOfMass).Length < 1e-4 and abs(f.Area - g.Area) < 1e-3 for f, g in zip(a.Faces, b.Faces)):
        return 0.0
    return a.cut(b).Volume + b.cut(a).Volume


def main():
    path = os.path.abspath(os.environ["FCSTD"])
    update = os.environ.get("SHARED") == "update"
    if update and not App.GuiUp:
        say("Refresh needs the FreeCAD GUI program, not freecadcmd.")
        return 2
    doc = App.openDocument(path)
    found = old = missing = 0
    for binder in doc.findObjects("PartDesign::SubShapeBinder"):
        # A binder whose source file is missing has no Support left, only its stored shape.
        sources = [obj for obj, _ in binder.Support if obj.Document != doc]
        if not sources:
            if "Invalid" in binder.State:
                say(f"{binder.Label}: the source file is missing (clone Mast_accessories beside this repository)")
                missing += 1
            continue
        found += 1
        before = binder.Shape.copy()
        binder.touch()
        binder.recompute()
        after = binder.Shape
        change = difference(before, after)
        name = os.path.relpath(sources[0].Document.FileName, os.path.dirname(path))
        if change < 0.01:
            say(f"{binder.Label}: same as {name}")
        else:
            old += 1
            say(f"{binder.Label}: differs from {name} by {change:.1f} mm3")
    if not found and not missing:
        say("No shared part found.")
        return 2
    if update and old:
        doc.save()
        say(f"Saved {path}")
        old = 0
    return 2 if missing else 1 if old else 0


try:
    code = main()
except Exception:
    say(traceback.format_exc())
    code = 2
sys.stdout.flush()
os._exit(code)      # FreeCAD would stay open, or return 0 after an error
