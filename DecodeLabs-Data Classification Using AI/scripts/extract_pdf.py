from pathlib import Path
from PyPDF2 import PdfReader

pdf_path = Path(r"c:\Users\FARHEEN\AppData\Local\Packages\5319275A.WhatsAppDesktop_cv1g1gvanyjgm\LocalState\sessions\BAFCCC7B5B6DCE61B68F71AAF7A4379198146F94\transfers\2026-23\Artificial intelligence P2.pdf")
output_path = Path("extracted_ai_p2.txt")

if not pdf_path.exists():
    print(f"PDF not found: {pdf_path}")
    raise SystemExit(1)

reader = PdfReader(str(pdf_path))
texts = []
for i, page in enumerate(reader.pages):
    try:
        t = page.extract_text() or ""
    except Exception as e:
        t = ""
    texts.append(t)

full_text = "\n\n".join(texts)
output_path.write_text(full_text, encoding="utf-8")
print("Wrote:", output_path)
print("Preview:\n", full_text[:4000])
