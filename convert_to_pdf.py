#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from fpdf import FPDF
import re

class PDF(FPDF):
    def __init__(self):
        super().__init__()
        self.add_page()
        # Utiliser une police standard supportant plus de caractères
        self.add_font('DejaVu', '', '/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf', uni=True)
        self.add_font('DejaVu', 'B', '/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf', uni=True)

    def header(self):
        pass

    def footer(self):
        self.set_y(-15)
        self.set_font('DejaVu', '', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def convert_markdown_to_pdf(md_file, pdf_file):
    # Lire le contenu Markdown
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Créer le PDF
    pdf = PDF()

    # Parser le contenu ligne par ligne
    lines = content.split('\n')

    for line in lines:
        line = line.rstrip()

        # Titre principal (# )
        if line.startswith('# '):
            pdf.set_font('DejaVu', 'B', 20)
            pdf.set_text_color(0, 51, 102)  # Bleu foncé
            text = line.replace('# ', '')
            pdf.multi_cell(0, 10, text, align='C')
            pdf.ln(5)

        # Titre niveau 2 (## )
        elif line.startswith('## '):
            pdf.ln(3)
            pdf.set_font('DejaVu', 'B', 16)
            pdf.set_text_color(0, 102, 204)  # Bleu
            text = line.replace('## ', '')
            pdf.multi_cell(0, 8, text)
            pdf.ln(2)

        # Titre niveau 3 (### )
        elif line.startswith('### '):
            pdf.ln(2)
            pdf.set_font('DejaVu', 'B', 14)
            pdf.set_text_color(51, 102, 153)  # Bleu moyen
            text = line.replace('### ', '')
            pdf.multi_cell(0, 7, text)
            pdf.ln(1)

        # Liste à puce (- )
        elif line.startswith('- '):
            pdf.set_font('DejaVu', '', 11)
            pdf.set_text_color(0, 0, 0)
            text = line.replace('- ', '')
            # Retirer le markdown bold **text**
            text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
            pdf.set_x(20)
            pdf.multi_cell(0, 6, f'• {text}')

        # Ligne vide ou séparateur
        elif line == '' or line == '---':
            pdf.ln(3)

        # Texte normal
        elif line.strip():
            pdf.set_font('DejaVu', '', 11)
            pdf.set_text_color(0, 0, 0)
            # Retirer le markdown bold **text**
            text = re.sub(r'\*\*(.*?)\*\*', r'\1', line)
            pdf.multi_cell(0, 6, text)

    # Sauvegarder le PDF
    pdf.output(pdf_file)
    print(f'PDF créé avec succès : {pdf_file}')

if __name__ == '__main__':
    convert_markdown_to_pdf('presentation_cybercriminalite.md', 'presentation_cybercriminalite.pdf')
