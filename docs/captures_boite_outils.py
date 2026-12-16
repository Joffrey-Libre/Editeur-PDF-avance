"""Images de la fenêtre « Boîte à outils Dolphin » de l'AppImage (carrousel), en français et en anglais.

Deux illustrations du menu clic droit de Dolphin sont redessinées ici (fichiers fictifs, libellés réels
des menus installés par la Boîte à outils) ; les trois autres reprennent des captures du mode d'emploi
de la Boîte à outils (dossier donné en argument). Usage :
    python3 docs/captures_boite_outils.py <dossier docs de la Boîte à outils> <dossier de sortie>"""
import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PyQt6.QtCore import QPointF, QRectF, Qt
from PyQt6.QtGui import QColor, QFont, QGuiApplication, QImage, QPainter, QPen, QPolygonF

TEXTES = {
    "fr": {
        "dossier": "Documents", "places": ["Accueil", "Bureau", "Documents", "Téléchargements", "Musique", "Vidéos"],
        "pdf": ["Facture-mars.pdf", "Contrat.pdf", "Formulaire.pdf", "Courrier.pdf"],
        "video": ["Vacances.mov", "Anniversaire.mp4", "Concert.avi", "Plage.mov"],
        "menu_pdf": [("Ouvrir avec Okular", 0), ("Ouvrir avec…", 0), None, ("Couper", 0), ("Copier", 0),
                     ("Renommer…", 0), ("Mettre à la corbeille", 0), None,
                     ("PDF : Éditeur avancé...", 1), ("PDF : Assembler dans l'éditeur avancé...", 1),
                     ("Reconnaître le texte du PDF (OCR)", 1), ("Convertir en ODT", 1),
                     ("Générer une empreinte (checksum)", 1), None,
                     ("Propriétés", 0)],
        "menu_video": [("Ouvrir avec Lecteur vidéo", 0), ("Ouvrir avec…", 0), None, ("Copier", 0),
                       ("Renommer…", 0), None, ("Convertir en MP4", 1), ("Convertir en WEBM", 1),
                       ("Convertir en MKV (H.265, meilleure compression)", 1), ("Extraire l'audio", 1),
                       ("Compresser la vidéo", 1), None, ("Propriétés", 0)],
        "elements": "4 fichiers",
    },
    "en": {
        "dossier": "Documents", "places": ["Home", "Desktop", "Documents", "Downloads", "Music", "Videos"],
        "pdf": ["Invoice-march.pdf", "Contract.pdf", "Form.pdf", "Letter.pdf"],
        "video": ["Holidays.mov", "Birthday.mp4", "Concert.avi", "Beach.mov"],
        "menu_pdf": [("Open with Okular", 0), ("Open with…", 0), None, ("Cut", 0), ("Copy", 0),
                     ("Rename…", 0), ("Move to Trash", 0), None,
                     ("PDF: Advanced editor...", 1), ("PDF: Assemble in the advanced editor...", 1),
                     ("Recognize the PDF text (OCR)", 1), ("Convert to ODT", 1),
                     ("Generate a checksum", 1), None,
                     ("Properties", 0)],
        "menu_video": [("Open with Video Player", 0), ("Open with…", 0), None, ("Copy", 0),
                       ("Rename…", 0), None, ("Convert to MP4", 1), ("Convert to WEBM", 1),
                       ("Convert to MKV (H.265, better compression)", 1), ("Extract the audio", 1),
                       ("Compress the video", 1), None, ("Properties", 0)],
        "elements": "4 files",
    },
}
VERT = QColor("#2e8b57")
SEL = QColor("#3daee9")


def icone_fichier(p, x, y, couleur, texte):
    """Petite icône de fichier (feuille cornée et bande de couleur)."""
    p.setPen(QPen(QColor("#9aa4ad"), 1))
    p.setBrush(QColor("white"))
    p.drawPolygon(QPolygonF([QPointF(x, y), QPointF(x + 30, y), QPointF(x + 42, y + 12),
                             QPointF(x + 42, y + 54), QPointF(x, y + 54)]))
    p.setBrush(couleur)
    p.setPen(Qt.PenStyle.NoPen)
    p.drawRect(QRectF(x + 4, y + 34, 34, 13))
    p.setPen(QColor("white"))
    f = QFont(); f.setPixelSize(9); f.setBold(True); p.setFont(f)
    p.drawText(QRectF(x + 4, y + 34, 34, 13), Qt.AlignmentFlag.AlignCenter, texte)


def fenetre(langue, fichiers, couleur, ext, choisi):
    t = TEXTES[langue]
    img = QImage(780, 470, QImage.Format.Format_ARGB32)
    img.fill(QColor("#eff0f1"))
    p = QPainter(img)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    f = QFont(); f.setPixelSize(12)
    p.setFont(f)
    # barre du haut
    p.fillRect(QRectF(0, 0, 780, 40), QColor("#e3e5e7"))
    p.setPen(QColor("#31363b"))
    p.drawText(QRectF(14, 0, 500, 40), Qt.AlignmentFlag.AlignVCenter, "‹  ›   🏠  ›  " + t["dossier"])
    # panneau des emplacements
    p.fillRect(QRectF(0, 40, 160, 430), QColor("#f7f7f8"))
    for i, nom in enumerate(t["places"]):
        r = QRectF(8, 54 + i * 30, 144, 26)
        if nom == t["dossier"]:
            p.setBrush(QColor(61, 174, 233, 60)); p.setPen(Qt.PenStyle.NoPen); p.drawRoundedRect(r, 4, 4)
        p.setPen(QColor("#31363b")); p.drawText(r.adjusted(10, 0, 0, 0), Qt.AlignmentFlag.AlignVCenter, "📁  " + nom)
    # fichiers
    p.fillRect(QRectF(160, 40, 620, 430), QColor("white"))
    for i, nom in enumerate(fichiers):
        x, y = 190 + (i % 4) * 140, 70
        if i == choisi:
            p.setBrush(QColor(61, 174, 233, 70)); p.setPen(QPen(SEL, 1)); p.drawRoundedRect(QRectF(x - 14, y - 8, 120, 104), 5, 5)
        icone_fichier(p, x + 33, y, couleur, ext)
        p.setPen(QColor("#31363b")); f.setPixelSize(11); p.setFont(f)
        p.drawText(QRectF(x - 12, y + 62, 116, 30), Qt.AlignmentFlag.AlignHCenter | Qt.TextFlag.TextWordWrap, nom)
    f.setPixelSize(11); p.setFont(f); p.setPen(QColor("#6e757c"))
    p.drawText(QRectF(170, 440, 400, 24), Qt.AlignmentFlag.AlignVCenter, t["elements"])
    return img, p


def menu(p, x, y, entrees, largeur, police=12):
    """Menu contextuel dessiné à la façon de Plasma (Breeze). Entrées de la Boîte à outils : pastille verte."""
    f = QFont(); f.setPixelSize(police); p.setFont(f)
    h = sum(9 if e is None else 26 for e in entrees) + 10
    p.setPen(QPen(QColor("#bcc0c4"), 1)); p.setBrush(QColor("#fcfcfc"))
    p.drawRoundedRect(QRectF(x, y, largeur, h), 4, 4)
    yy = y + 5
    rects = {}
    for e in entrees:
        if e is None:
            p.setPen(QColor("#dfe1e3")); p.drawLine(QPointF(x + 8, yy + 4.5), QPointF(x + largeur - 8, yy + 4.5)); yy += 9
            continue
        nom, kind = e
        r = QRectF(x + 4, yy, largeur - 8, 26)
        rects[nom] = r
        if kind == 2:
            p.setBrush(QColor(61, 174, 233, 70)); p.setPen(Qt.PenStyle.NoPen); p.drawRoundedRect(r, 3, 3)
        if kind in (1, 2):
            p.setBrush(VERT); p.setPen(Qt.PenStyle.NoPen); p.drawRoundedRect(QRectF(x + 10, yy + 7, 12, 12), 3, 3)
        p.setPen(QColor("#232629"))
        p.drawText(r.adjusted(26, 0, 0, 0), Qt.AlignmentFlag.AlignVCenter, nom)
        if kind == 2:
            p.drawText(r.adjusted(0, 0, -8, 0), Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight, "›")
        yy += 26
    return rects


def illustrations(langue, sortie):
    t = TEXTES[langue]
    img, p = fenetre(langue, t["pdf"], QColor("#d9453b"), "PDF", 2)
    menu(p, 410, 112, t["menu_pdf"], 330)
    p.end()
    if langue == "fr" and os.path.isfile(os.path.join(sortie, "boite-menu-pdf-fr.jpg")):
        pass        # en français : vraie capture du menu clic droit (fournie par l'auteur), gardée telle quelle
    else:
        img.save(os.path.join(sortie, f"boite-menu-pdf-{langue}.jpg"), "JPG", 88)
    img, p = fenetre(langue, t["video"], QColor("#7a5cc4"), "VID", 1)
    menu(p, 270, 112, t["menu_video"], 340)
    p.end()
    img.save(os.path.join(sortie, f"boite-menu-video-{langue}.jpg"), "JPG", 88)


def reprendre(docs, sortie):
    from PyQt6.QtGui import QImage as I
    for langue, dossier in (("fr", "captures"), ("en", "captures_en")):
        for nom, cible in (("21-resume-ia", "boite-ia"), ("45-extraction-cd", "boite-cd"),
                           ("48-installeur-sans-lecteur", "boite-installeur")):
            src = os.path.join(docs, dossier, nom + ".png")
            if not os.path.isfile(src):
                src = os.path.join(docs, "captures", nom + ".png")
            im = I(src)
            if im.width() > 900:
                im = im.scaledToWidth(900, Qt.TransformationMode.SmoothTransformation)
            im.save(os.path.join(sortie, f"{cible}-{langue}.jpg"), "JPG", 86)


if __name__ == "__main__":
    app = QGuiApplication(sys.argv)
    docs, sortie = sys.argv[1], sys.argv[2]
    os.makedirs(sortie, exist_ok=True)
    for lg in ("fr", "en"):
        illustrations(lg, sortie)
    reprendre(docs, sortie)
    print("images :", sorted(os.listdir(sortie)))
