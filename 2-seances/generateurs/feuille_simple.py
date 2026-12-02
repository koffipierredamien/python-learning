# -*- coding: utf-8 -*-
"""Une feuille autonome : HTML -> PDF (chromium) -> PNG (poppler).

   Pour les feuilles QUI NE SONT PAS IMPRIMEES : elles partent en image
   et se lisent sur un telephone. Donc jamais de cadre a remplir, jamais
   de date, jamais de numero de seance.
"""
import os, subprocess

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = "/opt/pw-browsers/chromium"


def construire(dossier, nom, page):
    os.makedirs(os.path.join(dossier, "sources"), exist_ok=True)
    src = os.path.join(dossier, "sources", nom + ".html")
    open(src, "w", encoding="utf-8").write(page)

    pdf = os.path.join(dossier, nom + ".pdf")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-sandbox",
                    "--no-pdf-header-footer", "--print-to-pdf=" + pdf, "file://" + src],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
    pages = int([l for l in info.splitlines() if l.startswith("Pages:")][0].split()[1])
    subprocess.run(["pdftoppm", "-png", "-r", "150", pdf, os.path.join(dossier, nom)], check=True)
    for i in range(1, pages + 1):
        brut = os.path.join(dossier, "%s-%0*d.png" % (nom, len(str(pages)), i))
        voulu = os.path.join(dossier, "%s-%d.png" % (nom, i))
        if brut != voulu and os.path.exists(brut):
            os.replace(brut, voulu)
    #  une page en moins qu'au tirage precedent : on nettoie l'image orpheline
    i = pages + 1
    while os.path.exists(os.path.join(dossier, "%s-%d.png" % (nom, i))):
        os.remove(os.path.join(dossier, "%s-%d.png" % (nom, i)))
        i += 1

    bbox = subprocess.run(["pdftotext", "-bbox", pdf, "-"], capture_output=True, text=True).stdout
    taux = []
    for bloc in bbox.split("<page ")[1:]:
        h = float(bloc.split('height="')[1].split('"')[0])
        ys = [float(x.split('"')[0]) for x in bloc.split('yMax="')[1:]]
        taux.append(round(100 * max(ys) / h) if ys else 0)
    print("%-26s %d page(s)  remplissage %s" % (nom, pages, taux))
    return pdf


STYLE = """
 html,*{-webkit-print-color-adjust:exact;print-color-adjust:exact;box-sizing:border-box}
 @page{size:A4 portrait;margin:0}
 body{margin:0;padding:7mm 8mm;font-family:"Trebuchet MS",Verdana,sans-serif;
      font-size:10.4pt;color:#14142b;background:#fff;line-height:1.4}
 .saut{page-break-before:always}
 .mono{font-family:"Courier New",monospace;font-weight:bold;background:#f0f0f6;
       padding:.3mm 1mm;border-radius:1mm}
 .band{background:#12122a;color:#fff;border-radius:3mm;padding:3.4mm 5mm;margin-bottom:3.2mm}
 .band h1{font-size:21pt;margin:0 0 1.4mm}
 .band .s{font-size:10.4pt;color:#b8b8d0;line-height:1.42}
 h2{font-size:11.6pt;background:#6b2d8f;color:#fff;padding:1.4mm 4mm;margin:0 0 2.6mm;
    border-radius:2mm}
 h2.v{background:#2e9e52} h2.o{background:#d79a00}
 .q{border:.5mm solid #14142b;border-radius:2.6mm;margin-bottom:2.8mm;overflow:hidden;
    page-break-inside:avoid}
 .q .h{background:#14142b;color:#fff;padding:1.2mm 3.4mm;font-size:10.6pt;font-weight:bold;
       display:flex;gap:2.8mm;align-items:center}
 .q .h .n{background:#ffb74d;color:#14142b;border-radius:50%;width:6.2mm;height:6.2mm;
          line-height:6.2mm;text-align:center;font-size:10.4pt;display:inline-block}
 .q .c{padding:2.2mm 3.4mm}
 .q .c p{margin:0 0 1.4mm}
 .q .c p:last-child{margin-bottom:0}
 .code{font-family:"Courier New",monospace;font-size:9.4pt;background:#12122a;color:#4fc3f7;
       padding:2mm 3mm;border-radius:1.8mm;white-space:pre;line-height:1.34;margin:1.4mm 0}
 .code i{color:#ffb74d;font-style:normal}
 .demande{color:#6b2d8f;font-weight:bold}
 .ctx{background:#f3f3f8;border-left:3mm solid #6b2d8f;border-radius:2mm;
      padding:2.4mm 3.4mm;margin-bottom:2.8mm}
 .row{display:flex;gap:3mm;margin-bottom:2.8mm}
 .bareme{flex:1.05;border:.6mm solid #d79a00;border-radius:2.6mm;overflow:hidden;background:#fffaf0}
 .bareme .t{background:#d79a00;color:#fff;font-weight:bold;padding:1.2mm 3mm;font-size:10pt}
 .bareme table{width:100%;border-collapse:collapse;font-size:9.6pt}
 .bareme td{padding:1.1mm 3mm;border-bottom:.2mm solid #e8d6a8}
 .bareme tr:last-child td{border-bottom:0}
 .bareme td.n{font-weight:bold;white-space:nowrap;width:40%}
 .ecran{flex:1;border:.6mm solid #2fb765;border-radius:2.6mm;overflow:hidden}
 .ecran .t{background:#2fb765;color:#fff;font-weight:bold;padding:1.2mm 3mm;font-size:10pt}
 .ecran pre{margin:0;padding:2.2mm 3mm;font-family:"Courier New",monospace;font-size:8.4pt;
            line-height:1.34;background:#f2faf5;white-space:pre}
 .ecran b{color:#0c5c29}
 .essais{border:.5mm solid #14142b;border-radius:2.6mm;overflow:hidden;margin-bottom:2.8mm}
 .essais .t{background:#14142b;color:#fff;font-weight:bold;padding:1.2mm 3.4mm;font-size:10.4pt}
 .essais table{width:100%;border-collapse:collapse;font-size:9.8pt}
 .essais td,.essais th{padding:1.1mm 3.4mm;border-bottom:.2mm solid #ddd;text-align:left}
 .essais tr:last-child td{border-bottom:0}
 .essais th{background:#f3f3f8;font-size:9pt}
 .essais td.n{font-family:"Courier New",monospace;font-weight:bold;width:14%;text-align:right}
 .fin{background:#fffaf0;border:.6mm solid #d79a00;border-radius:2.6mm;padding:2.4mm 3.4mm;
      font-size:10pt}
 .fin b{color:#a65d00}
 .methode{border:.6mm solid #6b2d8f;border-radius:2.6mm;overflow:hidden;margin-bottom:2.8mm}
 .methode .t{background:#6b2d8f;color:#fff;font-weight:bold;padding:1.3mm 3.4mm;font-size:10.4pt}
 .methode ol{margin:0;padding:2.2mm 3.4mm 2.2mm 9mm}
 .methode li{margin-bottom:1.3mm}
 .methode li:last-child{margin-bottom:0}
"""
