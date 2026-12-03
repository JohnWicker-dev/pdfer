import pymupdf as pm


def delete_pages(files, *pages):
    for file in files:
        doc = pm.open(file)

        if len(pages) == 1:
            from_page = to_page = pages[0]
        elif len(pages) == 2:
            from_page, to_page = pages
        else:
            raise ValueError("delete_pages expects a single page or a page range")

        doc.delete_pages(from_page=from_page - 1, to_page=to_page - 1)
        doc.save(f"{file.removesuffix('.pdf')}_deleted_pages.pdf")
