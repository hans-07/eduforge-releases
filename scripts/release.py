"""Prepare official release files locally or upload them to a GitHub draft."""
import argparse
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

REPOSITORY = "hans-07/eduforge-releases"
NUMBER = r"(?:0|[1-9][0-9]*)"
IDENTIFIER = rf"(?:{NUMBER}|[0-9A-Za-z-]*[A-Za-z-][0-9A-Za-z-]*)"
TAG = re.compile(rf"v{NUMBER}\.{NUMBER}\.{NUMBER}(?:-{IDENTIFIER}(?:\.{IDENTIFIER})*)?")


def prepare(tag, installer, notes, folder):
    artifact = folder / f"EduForge-Studio-{tag}-windows-x64-setup.exe"
    shutil.copyfile(installer, artifact)
    with artifact.open("rb") as stream:
        if stream.read(2) != b"MZ":
            raise ValueError("El archivo no tiene una cabecera ejecutable de Windows.")
        stream.seek(0)
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    checksum = artifact.with_suffix(".exe.sha256")
    checksum.write_text(f"{digest}  {artifact.name}\n", encoding="ascii")
    (folder / "RELEASE_NOTES.md").write_text(notes, encoding="utf-8")
    return artifact, checksum


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag")
    parser.add_argument("installer", type=Path)
    parser.add_argument("notes", type=Path)
    parser.add_argument("--prerelease", action="store_true",
                        help="Marca el borrador como pre-release aunque la etiqueta use la versión exacta del instalador.")
    parser.add_argument("--upload-draft", action="store_true")
    args = parser.parse_args()
    if not TAG.fullmatch(args.tag):
        parser.error("Usa vMAJOR.MINOR.PATCH con un sufijo SemVer opcional, sin metadatos de compilación.")
    version = args.tag.removeprefix("v")
    names = {
        f"EduForge Studio_{version}_x64-setup.exe",
        f"EduForge-Studio-{args.tag}-windows-x64-setup.exe",
    }
    if not args.installer.is_file() or args.installer.name not in names:
        parser.error("Selecciona el instalador NSIS x64 de Studio que coincide con la etiqueta.")
    if args.notes.suffix.lower() != ".md" or not args.notes.is_file():
        parser.error("Selecciona un archivo Markdown con las notas revisadas.")
    notes = args.notes.read_text(encoding="utf-8-sig")
    if not notes.strip() or re.search(r"^\s*- \[.+\]\s*$", notes, re.MULTILINE):
        parser.error("Las notas de versión deben estar completas.")

    if args.upload_draft:
        gh = shutil.which("gh")
        if not gh:
            parser.error("GitHub CLI es necesario para subir el borrador.")
        phrase = f"SUBIR BORRADOR {REPOSITORY}@{args.tag}"
        if input(f"Escribe {phrase} para autorizar la subida: ") != phrase:
            parser.exit(1, "Subida cancelada.\n")

    with tempfile.TemporaryDirectory(prefix="eduforge-release-check-") as temporary:
        folder = Path(temporary)
        try:
            artifact, checksum = prepare(args.tag, args.installer, notes, folder)
        except (OSError, ValueError) as error:
            parser.exit(1, f"{error}\n")
        output = Path(tempfile.mkdtemp(prefix="eduforge-release-"))
        for file in (artifact, checksum, folder / "RELEASE_NOTES.md"):
            shutil.move(file, output / file.name)
    print(f"Archivos preparados en {output}", flush=True)
    if args.upload_draft:
        command = [
            gh, "release", "create", args.tag, str(output / artifact.name),
            str(output / checksum.name), "--repo", REPOSITORY, "--draft",
            "--verify-tag", "--title", f"EduForge Studio {args.tag}" + (" Beta" if args.prerelease else ""),
            "--notes-file", str(output / "RELEASE_NOTES.md"),
        ]
        if args.prerelease or "-" in args.tag:
            command.append("--prerelease")
        return subprocess.run(command, check=False).returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
