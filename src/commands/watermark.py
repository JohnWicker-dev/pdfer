import pymupdf as pm


def watermark_pdfs(files, watermark_name):
    '''Adds watermark to pdf'''

    img = open(watermark_name, "rb").read()

    for file in files:
        #img_xref should be reset to zero for each file
        img_xref = 0
        doc = pm.open(file)
        for page in doc:
            rect = page.rect
            img_xref = page.insert_image(rect, stream = img, xref = img_xref)
    
        doc.save("watermarked_doc.pdf")

