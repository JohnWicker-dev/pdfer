import pymupdf as pm

def redact_text(files, text):
    # Open the PDF document
    for file in files:
        doc = pm.open(file)

        # Iterate over each page of the document
        for page in doc:
            # Find all instances of "Jane Doe" on the current page
            for word in text:
                instances = page.search_for(word)

            # Redact each instance of word on the current page
            for inst in instances:
                page.add_redact_annot(inst)

            # Apply the redactions to the current page
            page.apply_redactions()

        # Save the modified document
        doc.save(f"{file.removesuffix(".pdf")}.pdf")

        # Close the document
        doc.close()

'''
can i make the redactions in an area??
can i make the redactions in a color of my choice?

'''