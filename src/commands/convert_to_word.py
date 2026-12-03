from pdf2docx import Converter


def convert_to_word(files):
    for file in files:
        pdf_file = file
        docx_file = 'output.docx'

        # convert pdf to docx
        cv = Converter(pdf_file)
        cv.convert(docx_file) # all pages by default
        cv.close()

