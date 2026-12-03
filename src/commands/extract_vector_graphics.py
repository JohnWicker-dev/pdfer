import pymupdf as pm


def extract_vector_graphics(files):
    for file in files:
        doc = pm.open(file)
        page = doc[0]
        paths = page.get_drawings()
        print(paths)

