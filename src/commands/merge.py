import pymupdf as pm

"""Merge command."""

def merge_pdfs(files, output_name = " merged_pdfs.pdf"):
     doc1 = files[0]
     docs = files[1:]
     doc1 = pm.open(doc1)
     for doc in docs:
          file = pm.open(doc)
          doc1.insert_pdf(file)
          doc1.save(output_name)
