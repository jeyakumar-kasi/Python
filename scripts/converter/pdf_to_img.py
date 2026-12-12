# -*- coding: utf-8 -*-
"""
Created on Fri Oct 11 07:53:29 2024

@author: Jeyak
"""

from pdf2image import convert_from_path

dpi = 1000
pdf_filepath = r'./Appa_Death_Certificate_KASI_NADAR.pdf'

pages = convert_from_path(pdf_filepath, dpi, poppler_path=r'C:\poppler-24.07.0\Library\bin')
for idx, page in enumerate(pages, 1):
    page.save(f'page_{idx}.jpg', 'JPEG')
    