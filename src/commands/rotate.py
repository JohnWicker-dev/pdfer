import pymupdf as pm

'''rotate pages in pdf'''
def rotate_pdfs(files, angle = 180):  
    for doc in files:
        file = pm.open(doc)
        for page in file:
            page.set_rotation(angle)
        file.save(f"{doc.removesuffix(".pdf")}_rotated.pdf")
    