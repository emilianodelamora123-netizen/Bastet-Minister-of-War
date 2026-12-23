#!/bin/bash
cd /workspace/bastet-book
python3 build_html.py >/dev/null
google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf=src_html/test.pdf --virtual-time-budget=30000 file:///workspace/bastet-book/src_html/book.html >/dev/null 2>&1
pdfinfo src_html/test.pdf | grep Pages
