#!/usr/bin/env python3
"""Сборка официального реестра Funo.

Для каждого пакета в packages/<id>/ собирает детерминированный ZIP-архив
<id>.funpkg из manifest.json, src/*.fun и README.md, вычисляет его SHA-256
и генерирует index.json в корне репозитория.

Запуск:
    python3 tools/build.py
"""

import hashlib
import json
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKAGES_DIR = os.path.join(ROOT, "packages")
INDEX_PATH = os.path.join(ROOT, "index.json")

OWNER = "vanyachickenganidanya-lgtm"
REPOSITORY = "funo_libsOFFICAL"
BRANCH = "main"

# Фиксированная дата делает ZIP воспроизводимым: повторная сборка
# не меняет SHA-256, пока не изменились исходные файлы.
ZIP_DATE_TIME = (1980, 1, 1, 0, 0, 0)


def collect_files(pkg_dir):
    """Возвращает список (имя_в_архиве, путь_на_диске) в фиксированном порядке."""
    manifest = os.path.join(pkg_dir, "manifest.json")
    if not os.path.isfile(manifest):
        raise FileNotFoundError(f"Нет manifest.json в {pkg_dir}")

    files = [("manifest.json", manifest)]

    src_dir = os.path.join(pkg_dir, "src")
    if os.path.isdir(src_dir):
        for name in sorted(os.listdir(src_dir)):
            path = os.path.join(src_dir, name)
            if os.path.isfile(path) and name.endswith(".fun"):
                files.append((f"src/{name}", path))

    readme = os.path.join(pkg_dir, "README.md")
    if os.path.isfile(readme):
        files.append(("README.md", readme))

    return files


def build_zip(pkg_dir, pkg_id, files):
    out_path = os.path.join(pkg_dir, f"{pkg_id}.funpkg")
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for arcname, path in files:
            info = zipfile.ZipInfo(arcname, date_time=ZIP_DATE_TIME)
            info.create_system = 3  # Unix
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            with open(path, "rb") as handle:
                archive.writestr(info, handle.read())
    return out_path


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    packages = []
    for entry in sorted(os.listdir(PACKAGES_DIR)):
        pkg_dir = os.path.join(PACKAGES_DIR, entry)
        if not os.path.isdir(pkg_dir):
            continue
        manifest_path = os.path.join(pkg_dir, "manifest.json")
        if not os.path.isfile(manifest_path):
            continue

        with open(manifest_path, encoding="utf-8") as handle:
            manifest = json.load(handle)

        pkg_id = manifest["id"]
        files = collect_files(pkg_dir)
        out_path = build_zip(pkg_dir, pkg_id, files)
        digest = sha256(out_path)

        packages.append(
            {
                "id": pkg_id,
                "name": manifest["name"],
                "version": manifest["version"],
                "description": manifest.get("description", ""),
                "kind": manifest["kind"],
                "author": manifest.get("author"),
                "source_url": (
                    f"https://raw.githubusercontent.com/{OWNER}/{REPOSITORY}"
                    f"/{BRANCH}/packages/{pkg_id}/{pkg_id}.funpkg"
                ),
                "sha256": digest,
                "verified": True,
            }
        )
        print(f"{pkg_id}: {os.path.basename(out_path)}  sha256={digest}")

    packages.sort(key=lambda pkg: pkg["id"])
    with open(INDEX_PATH, "w", encoding="utf-8") as handle:
        json.dump({"schema": 1, "packages": packages}, handle, ensure_ascii=False, indent=2)
        handle.write("\n")

    print(f"index.json: {len(packages)} пакетов")


if __name__ == "__main__":
    main()
