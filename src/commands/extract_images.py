import pymupdf as pm


def extract_images(files):
    for file in files:
        doc = pm.open(file) 

        for page_index in range(len(doc)): 
            page = doc[page_index]
            image_list = page.get_images()

            for image_index, img in enumerate(image_list, start=1):
                xref = img[0] 
                pix = pm.Pixmap(doc, xref)

                if pix.n - pix.alpha > 3:
                    pix = pm.Pixmap(pm.csRGB, pix)

                pix.save(f"page_{page_index}-image_{image_index}.png")
                pix = None
