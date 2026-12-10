import pymupdf as pm
import fitz

def hex_to_rgb(hex_color : str) -> tuple[float, float, float]:

    hex_color = hex_color.strip().lstrip("#")

    if len(hex_color) != 6:
        raise ValueError(f"Expected length of hex color to be 6 but it was: {len(hex_color)}.")


    r : float = int(hex_color[0:2], 16) / 255.0
    g : float= int(hex_color[2:4], 16) / 255.0
    b : float = int(hex_color[4:6], 16) / 255.0

    return (r, g, b)

def redact_text(files : list[str],
                #the text we want to redact
                text : list[str],
                #default color is black
                hex_color : str = "#000000",
                #Garbage collection level that is used by doc.save (0-4)
                garbage_collection_level : int = 0,
                ):

    rgb_color : tuple[float, float, float] = hex_to_rgb(hex_color)

    if garbage_collection_level not in range(0,5):
        raise ValueError(f"garbage_collection_level should be be a number 0-4 but was: {garbage_collection_level}")

    for file in files:
        doc = pm.open(file)
        
        for page in doc:
            for word in text:
                for inst in page.search_for(word):
                    page.add_redact_annot(inst, fill = rgb_color)

            redactions = page.apply_redactions()
            print(redactions)

        doc.save(f"{file.removesuffix('.pdf')}_redacted.pdf", garbage = garbage_collection_level)
        doc.close()

'''
can i make the redactions in an area??
'''
