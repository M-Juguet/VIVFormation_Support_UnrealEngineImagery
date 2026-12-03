"""Exécute un script Python dans l'éditeur Unreal Engine ouvert (exécution à distance).

Le projet doit avoir « Enable Remote Execution » actif (plugin Python), lié à 127.0.0.1.
Le client est celui d'Epic, remote_execution.py, livré avec le moteur.

Usage :
    python -I tool/production/ue_python.py script.py
    python -I tool/production/ue_python.py -c "import unreal; print(unreal.SystemLibrary.get_engine_version())"
"""
import argparse
import os
import pathlib
import sys
import tempfile
import time

MOTEUR = pathlib.Path(r"C:\Program Files\Epic Games\UE_5.8")
sys.path.insert(0, str(MOTEUR / "Engine/Plugins/Experimental/PythonScriptPlugin/Content/Python"))
import remote_execution as rx  # noqa: E402


def executer(code, delai_decouverte=10.0, projet="TRL01_Imagerie"):
    config = rx.RemoteExecutionConfig()
    config.multicast_bind_address = "127.0.0.1"
    distant = rx.RemoteExecution(config)
    distant.start()
    try:
        fin = time.time() + delai_decouverte
        noeud = None
        while time.time() < fin and noeud is None:
            for n in distant.remote_nodes:
                if n.get("project_name") == projet:
                    noeud = n
            time.sleep(0.2)
        if noeud is None:
            raise RuntimeError(f"Aucun éditeur trouvé pour {projet} : {distant.remote_nodes}")
        distant.open_command_connection(noeud["node_id"])
        # Le code passe par un fichier temporaire : en mode « fichier », l'éditeur peut sinon
        # prendre un code littéral pour un chemin et échouer (« resolved from ... »).
        fichier = pathlib.Path(tempfile.gettempdir()) / f"ue_python_{os.getpid()}.py"
        fichier.write_text(code, encoding="utf-8")
        try:
            return distant.run_command(str(fichier), unattended=True, exec_mode=rx.MODE_EXEC_FILE, raise_on_failure=False)
        finally:
            fichier.unlink(missing_ok=True)
    finally:
        distant.stop()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script", nargs="?", help="fichier Python à exécuter dans l'éditeur")
    ap.add_argument("-c", dest="code", help="code Python à exécuter")
    ap.add_argument("--projet", default="TRL01_Imagerie", help="nom du projet ouvert dans l'éditeur visé")
    args = ap.parse_args()
    code = args.code if args.code is not None else pathlib.Path(args.script).read_text(encoding="utf-8")
    res = executer(code, projet=args.projet)
    for ligne in res.get("output", []):
        print(ligne.get("output", "").rstrip())
    if not res.get("success"):
        print(f"[échec] {res.get('result')}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
