#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import re

def convert_markdown_to_pdf(md_file, pdf_file):
    # Lire le contenu Markdown
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Créer le document PDF
    doc = SimpleDocTemplate(pdf_file, pagesize=A4,
                            rightMargin=72, leftMargin=72,
                            topMargin=72, bottomMargin=18)

    # Styles
    styles = getSampleStyleSheet()

    # Style pour le titre principal
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='#003366',
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )

    # Style pour les titres niveau 2
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=16,
        textColor='#0066CC',
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )

    # Style pour les titres niveau 3
    heading3_style = ParagraphStyle(
        'CustomHeading3',
        parent=styles['Heading3'],
        fontSize=14,
        textColor='#336699',
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )

    # Style pour le texte normal
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=6,
        fontName='Helvetica'
    )

    # Style pour les listes
    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['Normal'],
        fontSize=11,
        leftIndent=20,
        spaceAfter=6,
        fontName='Helvetica'
    )

    # Parser le contenu
    story = []
    lines = content.split('\n')

    for line in lines:
        line = line.rstrip()

        # Titre principal (# )
        if line.startswith('# '):
            text = line.replace('# ', '')
            # Remplacer les caractères spéciaux
            text = escape_xml(text)
            story.append(Paragraph(text, title_style))

        # Titre niveau 2 (## )
        elif line.startswith('## '):
            text = line.replace('## ', '')
            text = escape_xml(text)
            story.append(Spacer(1, 0.2*inch))
            story.append(Paragraph(text, heading2_style))

        # Titre niveau 3 (### )
        elif line.startswith('### '):
            text = line.replace('### ', '')
            text = escape_xml(text)
            story.append(Paragraph(text, heading3_style))

        # Liste à puce (- )
        elif line.startswith('- '):
            text = line.replace('- ', '')
            # Retirer le markdown bold **text**
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            text = escape_xml_except_tags(text)
            story.append(Paragraph(f'• {text}', bullet_style))

        # Ligne vide ou séparateur
        elif line == '' or line == '---':
            story.append(Spacer(1, 0.15*inch))

        # Texte normal
        elif line.strip():
            text = line
            # Retirer le markdown bold **text**
            text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
            text = escape_xml_except_tags(text)
            story.append(Paragraph(text, normal_style))

    # Générer le PDF
    doc.build(story)
    print(f'✅ PDF créé avec succès : {pdf_file}')

def escape_xml(text):
    """Échapper les caractères XML spéciaux"""
    text = text.replace('&', '&amp;')
    text = text.replace('<', '&lt;')
    text = text.replace('>', '&gt;')
    text = text.replace('"', '&quot;')
    text = text.replace("'", '&apos;')
    return text

def escape_xml_except_tags(text):
    """Échapper les caractères XML sauf les balises autorisées"""
    # Sauvegarder les balises autorisées
    text = text.replace('<b>', '<!B!>')
    text = text.replace('</b>', '<!/B!>')

    # Échapper tous les caractères spéciaux
    text = escape_xml(text)

    # Restaurer les balises
    text = text.replace('<!B!>', '<b>')
    text = text.replace('<!/B!>', '</b>')

    return text

if __name__ == '__main__':
    convert_markdown_to_pdf('presentation_cybercriminalite.md', 'presentation_cybercriminalite.pdf')
