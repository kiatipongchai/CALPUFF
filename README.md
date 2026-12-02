# CALPOST 7.1.0 Windows x64 (MXDREC 25000)

Reproducible GitHub Actions build for CALPOST v7.1.0 Level 141010 with **25,000 discrete receptors**.

The workflow downloads the official public source archive from https://www.calpuff.org/calpuff/download/Mod7_Files/CALPOST_v7.1.0_L141010.zip, checks SHA-256, applies the minimum source edits, and compiles **calpost.exe** using GNU Fortran via MSYS2 UCRT64 on a Windows runner. No Intel compiler installation is required on the user's computer.

Build changes:
- `MXDREC = 25000` (the original 10000).
- Replace three old internal READ `'(f)'` or `'(i)'` format strings with list-directed `*`, for compatibility with recent GNU Fortran.
- `MXSRC=MXDREC` in the original source, so the source array maximum changes accordingly.

Check GitHub **Actions** for the latest build and download artifact `CALPOST-v7.1.0-Windows-x64-MXDREC25000`. It includes `calpost.exe`, a compiler log, an executable format report, and a SHA-256 checksum.

**Validation warning:** A successful compile / Windows PE64 architecture check does not prove binary compatibility with legacy Lahey LF95 `MODEL.DAT` unformatted records. Validate outputs against a reference dataset before environmental reporting.

Only publicly available code is downloaded; project-specific `MODEL.DAT` and input files are not added to this public repository.
