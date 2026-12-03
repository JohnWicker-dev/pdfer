import argparse
from commands.merge import merge_pdfs
from commands.rotate import rotate_pdfs
from commands.redact import redact_text
from commands.watermark import watermark_pdfs
from commands.delete import delete_pages
from commands.extract_text import extract_text
from commands.extract_images import extract_images
from commands.extract_vector_graphics import extract_vector_graphics
from commands.add_images import add_images
from commands.convert_to_pdf import convert_to_pdf
from commands.convert_to_svg import convert_to_svg

def main():

    parser = argparse.ArgumentParser(
        prog="pdfer",
        description="Edits pdfs",
        epilog="If you need more help visit: ..."
    )

    subparsers = parser.add_subparsers(dest="command")

    merge_parser = subparsers.add_parser("merge", help="merges pdfs")
    merge_parser.add_argument("files", nargs="+")
    merge_parser.add_argument("-o", "--output", dest="output")

    rotate_parser = subparsers.add_parser("rotate", help="rotates pdfs")
    rotate_parser.add_argument("files", nargs="+")
    rotate_parser.add_argument(
        "-a",
        "--angle",
        type=int,
        choices=[90, 180, 270],
        required=True,
        help="rotation angle"
    )

    watermark_parser = subparsers.add_parser(
        "watermark",
        help="adds watermark"
    )
    watermark_parser.add_argument("files", nargs="+")
    watermark_parser.add_argument(
        "-w",
        "--watermark",
        type=str,
        required=True,
        help="watermark image file"
    )

    delete_parser = subparsers.add_parser(
        "delete",
        help="deletes pages"
    )
    delete_parser.add_argument("files", nargs="+")
    delete_parser.add_argument(
        "-p",
        "--pages",
        type=str,
        required=True,
        help="page number or page range (e.g. 2 or 2-5)"
    )

    extract_text_parser = subparsers.add_parser(
        "extract_text",
        help="extracts text from file"
    )
    extract_text_parser.add_argument("files", nargs="+")

    extract_images_parser = subparsers.add_parser(
        "extract_images",
        help="extracts images from file"
    )
    extract_images_parser.add_argument("files", nargs="+")

    extract_vector_graphics_parser = subparsers.add_parser(
        "extract_vector_graphics",
        help="extract all the vector graphics from a document page"
    )
    extract_vector_graphics_parser.add_argument("files", nargs="+")

    add_images_parser = subparsers.add_parser(
        "add_images",
        help="add an image to a PDF file, for example a logo"
    )
    add_images_parser.add_argument("files", nargs="+")
    add_images_parser.add_argument(
        "-i",
        "--image",
        type=str,
        required=True,
        help="name of the image file"
    )

    redact_parser = subparsers.add_parser(
        "redact_text",
        help="redacts words from file"
    )
    redact_parser.add_argument("files", nargs="+")
    redact_parser.add_argument(
        "-t",
        "--text",
        nargs="+",
        required=True,
        help="One or more words or phrases to redact."
    )

    convert_to_pdf_parser = subparsers.add_parser(
        "convert_to_pdf",
        help="converts file to pdf"
    )
    convert_to_pdf_parser.add_argument("files", nargs="+")

    convert_to_svg_parser = subparsers.add_parser(
        "convert_to_svg",
        help="converts pdf to svg"
    )
    convert_to_svg_parser.add_argument("files", nargs="+")

    args = parser.parse_args()

    match args.command:

        case "merge":
            print("Merging pdfs...")

            if args.output:
                merge_pdfs(args.files, args.output)
            else:
                merge_pdfs(args.files)

        case "rotate":
            print("Rotating files...")
            rotate_pdfs(args.files, args.angle)

        case "watermark":
            print("Adding watermark...")
            watermark_pdfs(args.files, args.watermark)

        case "delete":
            print("Deleting pages...")

            if "-" in args.pages:
                pages = list(map(int, args.pages.split("-")))
            else:
                pages = [int(args.pages)]

            delete_pages(args.files, *pages)

        case "extract_text":
            print("Extracting text...")
            extract_text(args.files)

        case "extract_images":
            print("Extracting images...")
            extract_images(args.files)

        case "extract_vector_graphics":
            print("Extracting vector graphics...")
            extract_vector_graphics(args.files)

        case "add_images":
            print("Adding images...")
            add_images(args.files, args.image)

        case "redact_text":
            print("Redacting files...")
            redact_text(args.files, args.text)

        case "convert_to_pdf":
            print("Converting to pdf...")
            convert_to_pdf(args.files)

        case "convert_to_svg":
            print("Converting to svg...")
            convert_to_svg(args.files)

        case _:
            print("Use an appropriate command, for help use -h or --help")


if __name__ == "__main__":
    main()
