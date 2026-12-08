import os
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from PIL import Image, ImageDraw, ImageFont

# Buat 5 folder wajib sesuai instruksi kelas TI A-23
folders = [
    "01_Referensi",
    "02_Project_Aplikasi",
    "03_Panduan_Penulisan",
    "04_File_Artikel",
    "05_Template_Jurnal",
    "assets_jurnal"
]
for fld in folders:
    os.makedirs(fld, exist_ok=True)

def get_font(sz):
    try:
        return ImageFont.load_default(size=sz)
    except TypeError:
        return ImageFont.load_default()

f_title = get_font(26)
f_bold = get_font(20)
f_reg = get_font(18)

# Gambar 1: Diagram Alur Penelitian (1500x760 px)
img1 = Image.new("RGB", (1500, 760), "white")
d1 = ImageDraw.Draw(img1)
d1.text((430, 25), "DIAGRAM ALUR PENELITIAN SISTEM INFORMASI UMKM", fill="#1F4E79", font=f_title)

boxes = [
    (60, 100, 460, 260, ["1. Analisis Kebutuhan", "& Kajian Literatur", "(Gap Fitur Promosi)"], "#E8F1FA", "#1F4E79"),
    (550, 100, 950, 260, ["2. Perancangan Sistem", "(Web Mobile-First &", "Cloud Firestore)"], "#E8F1FA", "#1F4E79"),
    (1040, 100, 1440, 260, ["3. Implementasi Aplikasi", "(Katalog, Generator", "Promosi, QRIS & Retur)"], "#E8F1FA", "#1F4E79"),
    (220, 360, 680, 520, ["4a. Pengujian Alpha", "(Black-Box Testing:", "16 Skenario Lintas Peran)"], "#EEF7EE", "#2E6B3E"),
    (820, 360, 1280, 520, ["4b. Pengujian Beta", "(UAT Skala Likert, N=10,", "5 Dimensi Kegunaan)"], "#EEF7EE", "#2E6B3E"),
    (430, 600, 1070, 720, ["5. Evaluasi Kelayakan (72,15%) &", "Rekomendasi Pengembangan Sistem"], "#FFF6E5", "#8A5A00"),
]
for x1, y1, x2, y2, lines_txt, fc, ec in boxes:
    d1.rectangle([x1, y1, x2, y2], fill=fc, outline=ec, width=4)
    cy = y1 + 28
    for line in lines_txt:
        d1.text((x1 + 25, cy), line, fill="#111111", font=f_bold)
        cy += 34

# Garis penghubung antar tahap
lines_conn = [
    ((460, 180), (550, 180)),
    ((950, 180), (1040, 180)),
    ((1240, 260), (1050, 360)),
    ((1240, 260), (450, 360)),
    ((450, 520), (650, 600)),
    ((1050, 520), (850, 600)),
]
for p1, p2 in lines_conn:
    d1.line([p1, p2], fill="#333333", width=4)

img1.save("assets_jurnal/Gambar_1_Diagram_Penelitian.png")

# Fungsi pembuat grafik batang 300 DPI
def draw_bar_chart(filename, title, labels, values, colors, avg_line=None):
    W, H = 1500, 780
    im = Image.new("RGB", (W, H), "white")
    dr = ImageDraw.Draw(im)
    dr.text((180, 28), title, fill="#111111", font=f_title)

    x0, y0, x1, y1 = 180, 120, 1400, 640
    dr.line([(x0, y0), (x0, y1), (x1, y1)], fill="#222222", width=4)

    for pct in range(0, 101, 20):
        yy = y1 - int((pct / 100.0) * (y1 - y0))
        dr.line([(x0, yy), (x1, yy)], fill="#DDDDDD", width=2)
        dr.text((105, yy - 12), f"{pct}%", fill="#333333", font=f_reg)

    if avg_line is not None:
        y_avg = y1 - int((avg_line / 100.0) * (y1 - y0))
        for xx in range(x0, x1, 24):
            dr.line([(xx, y_avg), (min(xx + 12, x1), y_avg)], fill="#B22222", width=3)
        dr.text((x1 - 310, y_avg - 30), f"Rata-rata: {str(avg_line).replace('.', ',')}%", fill="#B22222", font=f_bold)

    n = len(labels)
    slot = (x1 - x0) // n
    bar_w = int(slot * 0.48)
    for i, (lbl, val, col) in enumerate(zip(labels, values, colors)):
        bx1 = x0 + i * slot + (slot - bar_w) // 2
        bx2 = bx1 + bar_w
        by1 = y1 - int((val / 100.0) * (y1 - y0))
        dr.rectangle([bx1, by1, bx2, y1], fill=col, outline="#222222", width=2)
        val_txt = f"{val:.2f}%".replace(".", ",")
        dr.text((bx1 + 12, by1 - 32), val_txt, fill="#111111", font=f_bold)
        for idx_l, part in enumerate(lbl.split("\n")):
            dr.text((bx1 - 10, y1 + 16 + idx_l * 26), part, fill="#111111", font=f_reg)

    im.save(filename)

draw_bar_chart(
    "assets_jurnal/Gambar_2_Grafik_UAT.png",
    "Hasil Pengujian User Acceptance Testing (UAT) pada Lima Dimensi Kegunaan",
    ["Learnability", "Efficiency", "Memorability", "Errors", "Satisfaction"],
    [74.00, 72.00, 71.50, 70.25, 73.00],
    ["#2B5C8F", "#3B75AF", "#4B8EC9", "#D97B29", "#2E7D5B"],
    avg_line=72.15
)

draw_bar_chart(
    "assets_jurnal/Gambar_3_Komparasi_UAT.png",
    "Perbandingan Skor Penerimaan Pengguna (UAT) dengan Studi Terdahulu",
    ["Penelitian Ini\n(UMKM + Promo)", "Romadiana dkk.\n(2020)", "Syahputri & Anggoro\n(2020)", "Yakub dkk.\n(2024)"],
    [72.15, 83.86, 85.40, 92.30],
    ["#D97B29", "#5B84B1", "#3B6998", "#1F4E79"]
)

# Susun Dokumen DOCX berformat Resmi JSITIK
doc = docx.Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.85)
sec.bottom_margin = Inches(0.85)
sec.left_margin = Inches(0.9)
sec.right_margin = Inches(0.9)

hp = sec.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
hrun = hp.add_run("JSITIK, Vol. X No. X Desember 2026\nISSN: 2986-0458 (Print) / 2986-044X (Online)")
hrun.font.name = "Times New Roman"
hrun.font.size = Pt(8.5)
hrun.font.color.rgb = RGBColor(80, 80, 80)

fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
frun = fp.add_run("JSITIK: Jurnal Sistem Informasi dan Teknologi Informasi Komputer | Universitas Islam Madura")
frun.font.name = "Times New Roman"
frun.font.size = Pt(8.5)
frun.font.color.rgb = RGBColor(80, 80, 80)

doc.styles["Normal"].font.name = "Times New Roman"
doc.styles["Normal"].font.size = Pt(10.5)

def add_p(text, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, size=10.5, space_after=4):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    return p

add_p("Rancang Bangun Sistem Informasi Pemasaran Produk UMKM Berbasis Website dengan Fitur Rekomendasi Konten Promosi",
      bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=14, space_after=6)
add_p("1*Raden Adi Pranata Setiawan", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_after=2)
add_p("1Program Studi Teknik Informatika, Fakultas Teknik, Universitas Islam Madura, Pamekasan, Indonesia\nEmail: adipranatasetiawan9@gmail.com",
      align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, space_after=8)

with open("Artikel_UMKM_Promo_Raden_Adi.md", "r", encoding="utf-8") as f:
    lines = f.readlines()

in_table = False
table_rows = []

def flush_table(rows):
    if not rows:
        return
    clean = [r for r in rows if not set(r.replace("|", "").replace(":", "").replace("-", "").strip()) == set()]
    if not clean:
        return
    parsed = [[c.strip().replace("*", "") for c in r.strip().strip("|").split("|")] for r in clean]
    cols = max(len(r) for r in parsed)
    tbl = doc.add_table(rows=len(parsed), cols=cols)
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(parsed):
        for j in range(cols):
            val = row[j] if j < len(row) else ""
            cell = tbl.cell(i, j)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(9)
            if i == 0:
                run.bold = True
    add_p("", space_after=4)

skip_header = True
for line in lines:
    s = line.strip()
    if s.startswith("## Abstrak"):
        skip_header = False
    if skip_header:
        continue

    if s.startswith("|"):
        in_table = True
        table_rows.append(s)
        continue
    elif in_table:
        flush_table(table_rows)
        table_rows = []
        in_table = False

    if not s or s == "---":
        continue
    if s.startswith("## "):
        add_p(s.replace("## ", ""), bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_after=4)
    elif s.startswith("### "):
        add_p(s.replace("### ", ""), bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, size=10.5, space_after=3)
    elif s.startswith("$$"):
        add_p(s.replace("$$", "").replace("\\qquad", "      "), bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=10, space_after=4)
    elif s.startswith("**Tabel "):
        add_p(s.replace("**", ""), bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, space_after=3)
    else:
        add_p(s.replace("**", "").replace("*", ""), size=10.5, space_after=4)

    if s.startswith("4. **Pengujian dan Evaluasi:**"):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture("assets_jurnal/Gambar_1_Diagram_Penelitian.png", width=Inches(5.8))
        add_p("Gambar 1. Diagram Alur Penelitian dan Pengujian Sistem Informasi UMKM", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, space_after=6)

    if s.startswith("Merujuk pada kriteria interval pada Tabel 1"):
        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.add_run().add_picture("assets_jurnal/Gambar_2_Grafik_UAT.png", width=Inches(5.5))
        add_p("Gambar 2. Grafik Hasil Persentase Kelima Dimensi Pengujian UAT", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, space_after=6)

    if s.startswith("Secara analitis, perbedaan capaian skor tersebut"):
        p_img3 = doc.add_paragraph()
        p_img3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img3.add_run().add_picture("assets_jurnal/Gambar_3_Komparasi_UAT.png", width=Inches(5.5))
        add_p("Gambar 3. Perbandingan Skor UAT Penelitian Ini dengan Studi Terdahulu", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, space_after=6)

if in_table:
    flush_table(table_rows)

out_docx = "Artikel_Jurnal_JSITIK_Raden_Adi.docx"
doc.save(out_docx)
shutil.copy2(out_docx, os.path.join("04_File_Artikel", out_docx))
shutil.copy2("Artikel_UMKM_Promo_Raden_Adi.md", os.path.join("04_File_Artikel", "Artikel_UMKM_Promo_Raden_Adi.md"))
print("SELESAI! Dokumen jurnal dan grafik berhasil dibuat:", out_docx)
