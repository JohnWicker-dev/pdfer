import pymupdf as pm

'''Adds watermark to pdf'''

def watermark_pdfs(files, watermark_name):
    rect = pm.Rect(0, 0, 100, 100)
    img = open(watermark_name, "rb").read()
    img_xref = 0

    for file in files:
        doc = pm.open(file)
        for page in doc:
            img_xref = page.insert_image(rect, stream = img, xref = img_xref)
    
    doc.save("watermarked_doc.pdf")
