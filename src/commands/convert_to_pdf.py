import subprocess

def convert_to_pdf(files):
    for file in files:
        subprocess.run([
            "/Applications/LibreOffice.app/Contents/MacOS/soffice",
            "--headless",
            "--convert-to", "pdf",
            file
        ], check=True)

