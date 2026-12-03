import pymupdf as pm


def add_images(files, image):
    for file in files:
        doc = pm.open(file) # open a document

        for page_index in range(len(doc)): # iterate over pdf pages
            page = doc[page_index] # get the page

            # insert an image logo from a file name at the top left of the document
            page.insert_image(pm.Rect(0,0,500,500),filename = image)

        doc.save("logo-document.pdf") # save the document with a new filename

