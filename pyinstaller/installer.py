import os,sys,sqlalchemy
import platform
import shutil
import subprocess
from pathlib import Path
import zipfile

APP_NAME = "Espace_3_raquettes_manage_heures_supp"

ICON_PATH = Path("assets/icons/hr.ico")
MAIN_FILE = "../main.py"
DEBUG = False
def clean():
    for folder in ("build", "dist"):
        path = Path(folder)
        if path.exists():
            shutil.rmtree(path)
    for spec in Path("..").glob("*.spec"):
        spec.unlink()

def get_add_data():
    separator = ";" if platform.system() == "Windows" else ":"
    data = []
    if Path("assets").exists():
        data.extend(["--add-data", f"assets{separator}assets"])
    # if Path("employees.db").exists():
    #     data.extend(["--add-data", f"employees.db{separator}."])
    return data

def build():
    # Chemin absolu vers le python.exe de votre .venv2
    VENV_PYTHON = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".venv", "Scripts", "python.exe"))
    VENV_PYTHON="C:/Users/braud/AppData/Local/Programs/Python/Python313/python.exe"
    # Récupère automatiquement le dossier site-packages où se trouve sqlalchemy
    site_packages = os.path.dirname(os.path.dirname(sqlalchemy.__file__))
    cmd = [ VENV_PYTHON, "-m","PyInstaller", "--clean", "--onefile", "--name", APP_NAME,"--distpath", "release","--add-data", "../icons;icons",
           "--paths", site_packages, "--collect-all", "sqlalchemy"]

    if DEBUG:
        cmd.extend(["--console", "--debug=all"])
    else:
        cmd.append("--windowed")
    if ICON_PATH.exists():
        cmd.extend(["--icon", str(ICON_PATH)])
    cmd.extend(get_add_data())
    cmd.append(MAIN_FILE)
    print("\nCommand:")
    print(" ".join(cmd))
    subprocess.run(cmd, check=True)
    # Suppression du dossier build
    build_dir = Path("build")
    if build_dir.exists():
        shutil.rmtree(build_dir)

def main():
    print(f"OS       : {platform.system()}")
    print(f"Python   : {platform.python_version()}")
    clean()
    build()
    exe_name = f"{APP_NAME}.exe" if platform.system() == "Windows" else APP_NAME
    print("\n" + "=" * 50)
    print("BUILD SUCCESS")
    print(f"Output : dist/{exe_name}")
    print("=" * 50)

def upfilerelease_vis_github():
    version = "v1_0_1"
    fichier = "release/Espace_3_raquettes_manage_heures_supp.exe"
    zip_name = "release/Espace_3_raquettes_manage_heures_supp_"+version+".zip"
    with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as zipf:
        zipf.write(fichier, arcname="Espace_3_raquettes_manage_heures_supp.exe")
    print("ZIP créé :", zip_name)
    zip_file = "C:/Users/braud/PycharmProjects/HR_extra_hours_espace3raquettes/pyinstaller/release/"+zip_name
    print(["gh", "release", "create", version, zip_file, "--title", f"Version {version}", "--notes", "New version"])
    subprocess.run(["gh", "release", "create", version, zip_file, "--title", f"Version {version}", "--notes", "New version"])

if __name__ == "__main__":
    main()
    upfilerelease_vis_github()