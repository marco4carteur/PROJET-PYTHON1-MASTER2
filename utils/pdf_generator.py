from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime
import os


class PDFGenerator:

    @staticmethod
    def generate_invoice(vente, details, output_dir="factures"):
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        filename = f"{output_dir}/{vente['numero_facture']}.pdf"
        c = canvas.Canvas(filename, pagesize=A4)

        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, 800, "FACTURE")

        c.setFont("Helvetica", 10)
        c.drawString(50, 770, f"N° : {vente['numero_facture']}")
        c.drawString(50, 755, f"Client : {vente['client']}")
        c.drawString(50, 740, f"Date : {datetime.now().strftime('%d/%m/%Y')}")

        y = 700
        c.drawString(50, y, "Produit")
        c.drawString(300, y, "Qté")
        c.drawString(350, y, "Prix")
        c.drawString(430, y, "Total")

        y -= 20
        total = 0

        for d in details:
            line_total = d["quantite"] * d["prix_unitaire"]
            total += line_total

            c.drawString(50, y, d["nom"])
            c.drawString(300, y, str(d["quantite"]))
            c.drawString(350, y, str(d["prix_unitaire"]))
            c.drawString(430, y, str(line_total))
            y -= 20

        c.drawString(350, y - 20, "TOTAL :")
        c.drawString(430, y - 20, str(total))

        c.save()
        return filename

