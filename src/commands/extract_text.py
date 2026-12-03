import pymupdf as pm


def extract_text(files):
    for file in files:
        doc = pm.open(file)
        out = open("output.txt", "wb")
        for page in doc:
            text = page.get_text().encode("utf8")
            out.write(text)
            out.write(bytes((12,)))
        out.close()
