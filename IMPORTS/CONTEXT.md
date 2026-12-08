# IMPORTS - downloaded models (pipeline step 1)

One job: keep every downloaded model as it arrived, plus an extracted copy to work from.

## Inputs
- Working (this run): the downloaded zip (Thingiverse id in its name)
- Reference (as needed): `../MD/Resin Print Pipeline - Verified Process.md` section 5 (mesh prep; never strip fragments from a presupported model)

Do NOT load: other kits' folders, `../GOO/`.

## Process
1. If the zip is missing or won't open, stop and say so.
2. Put the zip in this folder's root; extract into the right shelf: `Miniatures/`, `Monsters/`, `Accessories/`, `Bases & Trays/` or `Terrain & Scenery/`.
3. Derived files (oriented, split, debris-dropped) go beside the originals with a suffix; never overwrite an original.
4. Lychee scenes (`.lys`) for this model are saved beside it.

## Outputs
- `<kit name>.zip` here, and `<shelf>/<kit name>/` with the extracted files.
- Parts ready to slice can be copied to `Miniatures/_PRINT READY/`.

## Check
The extracted folder opens and its STLs load; the kit's license is noted (many are CC BY-NC-SA: no selling prints of those).
