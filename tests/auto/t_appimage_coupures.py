"""Éditeur seul (AppImage) : plus de mise à jour intégrée, plus d'installation de polices par dnf, assistant IA seulement si présent."""
import os, sys, tempfile
os.environ["QT_QPA_PLATFORM"] = "offscreen"; os.environ["HOME"] = tempfile.mkdtemp()
ICI = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(ICI, "..", "..", "scripts"); sys.path.insert(0, S)
from PyQt6.QtWidgets import QApplication
app = QApplication([])
ok = lambda c, t: print(("OK  " if c else "ÉCHEC"), t)
import miseajour, pdf_fixtext, pdf_ai
ok(miseajour.actif() is False, "mise à jour intégrée : inactive")
appels = []
miseajour.interroger = lambda *a, **k: appels.append(1) or ("9.9.9", "http://x", "")
ok(miseajour.verifier("0.1.0") is None and miseajour.verifier("0.1.0", force=True) is None and not appels, "aucune requête réseau, même en forçant")
ok(miseajour.lancer_mise_a_jour.__doc__ is not None, "fonction conservée mais jamais proposée")
os.environ["APPIMAGE"] = "/tmp/x.AppImage"
ok(pdf_fixtext.can_install_fonts() is False, "installation de polices (dnf) : coupée dans l'AppImage")
os.environ.pop("APPIMAGE")
src = open(os.path.join(S, "pdf_dialogs.py"), encoding="utf-8").read()
ok("miseajour.MISE_A_JOUR_INTEGREE and projet.DEPOT_GITHUB" in src, "boutons de mise à jour masqués dans « À propos »")
os.environ.pop("DOLPHIN_AI", None)
ok(pdf_ai.ai_enabled() is False, "assistant IA : absent par défaut (pas de drapeau de l'installeur)")
print("fin")
