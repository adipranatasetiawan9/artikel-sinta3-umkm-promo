import zipfile, html, re

with open("Artikel_UMKM_Promo_Raden_Adi.md", "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

paras = []
for line in lines:
    clean = line.strip()
    if not clean or clean == "---":
        continue
    clean_text = re.sub(r"\*\*(.*?)\*\*", r"\1", clean)
    clean_text = re.sub(r"\*(.*?)\*", r"\1", clean_text)
    clean_text = clean_text.replace("`", "")
    esc = html.escape(clean_text)
    if clean.startswith("# "):
        paras.append(f'<w:p><w:r><w:rPr><w:b/><w:sz w:val="28"/></w:rPr><w:t>{esc[2:]}</w:t></w:r></w:p>')
    elif clean.startswith("## "):
        paras.append(f'<w:p><w:r><w:rPr><w:b/><w:sz w:val="24"/></w:rPr><w:t>{esc[3:]}</w:t></w:r></w:p>')
    elif clean.startswith("### "):
        paras.append(f'<w:p><w:r><w:rPr><w:b/><w:sz w:val="22"/></w:rPr><w:t>{esc[4:]}</w:t></w:r></w:p>')
    else:
        paras.append(f'<w:p><w:r><w:rPr><w:sz w:val="22"/></w:rPr><w:t xml:space="preserve">{esc}</w:t></w:r></w:p>')

doc_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>{"".join(paras)}</w:body>
</w:document>'''

content_types = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>'''

rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>'''

with zipfile.ZipFile("Artikel_UMKM_Promo_Raden_Adi.docx", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", content_types)
    z.writestr("_rels/.rels", rels)
    z.writestr("word/document.xml", doc_xml)

print("Berhasil membuat: Artikel_UMKM_Promo_Raden_Adi.docx")
