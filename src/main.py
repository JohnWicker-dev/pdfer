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
from commands.info import get_info


def build_common_parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)

    common.add_argument(
        "-f",
        "--files",
        dest="files",
        nargs="+",
        required=True,
        help="Input file(s)",
    )

    common.add_argument(
        "-o",
        "--output",
        dest="output",
        type=str,
        default=None,
        help="Output file or path name",
    )

    return common


def main():
    common_parser = build_common_parser()

    parser = argparse.ArgumentParser(
        prog="pdfer",
        description="Edits pdfs",
        epilog="If you need more help visit: ...",
    )

    subparsers = parser.add_subparsers(dest="command")

    merge_parser = subparsers.add_parser(
        "merge", parents=[common_parser], help="merges pdfs"
    )

    rotate_parser = subparsers.add_parser(
        "rotate", parents=[common_parser], help="rotates pdfs"
    )
    rotate_parser.add_argument(
        "-a",
        "--angle",
        type=int,
        choices=[90, 180, 270],
        required=True,
        help="rotation angle",
    )

    watermark_parser = subparsers.add_parser(
        "watermark", parents=[common_parser], help="adds watermark"
    )
    watermark_parser.add_argument(
        "-w",
        "--watermark",
        type=str,
        required=True,
        help="watermark image file",
    )

    delete_parser = subparsers.add_parser(
        "delete", parents=[common_parser], help="deletes pages"
    )
    delete_parser.add_argument(
        "-p",
        "--pages",
        type=str,
        required=True,
        help="page number or page range (e.g. 2 or 2-5)",
    )

    subparsers.add_parser(
        "extract_text", parents=[common_parser], help="extracts text from file"
    )

    subparsers.add_parser(
        "extract_images", parents=[common_parser], help="extracts images from file"
    )

    subparsers.add_parser(
        "extract_vector_graphics",
        parents=[common_parser],
        help="extract all the vector graphics from a document page",
    )

    add_images_parser = subparsers.add_parser(
        "add_images",
        parents=[common_parser],
        help="add an image to a PDF file (e.g a logo)",
    )
    add_images_parser.add_argument(
        "-i",
        "--image",
        type=str,
        required=True,
        help="name of the image file",
    )

    redact_parser = subparsers.add_parser(
        "redact_text",
        parents=[common_parser],
        help="redacts words from file"
    )
    redact_parser.add_argument(
            "-c",
            "--color",
            required = False,
            type = str,
            help = "Choose the color in hex that you want your redactions to be in."
    )
            
    redact_parser.add_argument(
            "-g",
            "--gcl",
            required = False,
            type = int,
            help = "Garbage collection level that is going to be used when saving the file (0-4)."
    )

    redact_parser.add_argument(
        "-t",
        "--text",
        nargs="+",
        required=True,
        type = str,
        help="One or more words or phrases to redact.",
    )

    subparsers.add_parser(
        "convert_to_pdf", parents=[common_parser], help="converts file to pdf"
    )

    subparsers.add_parser(
        "convert_to_svg", parents=[common_parser], help="converts pdf to svg"
    )


    get_info_parser = subparsers.add_parser(
            "get_info",
            parents=[common_parser],
            help="prints metadata of a file."
    )
    get_info_parser.add_argument(
            "-j",
            "--json",
            action="store_true",
            help="Output metadata in json format."
    )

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
            print(f"Added watermark {args.watermark} on file: {args.files}.")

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
            redact_text(args.files, args.text, args.color, args.gcl)
            print(f"\"{args.text}\" was redacted from {args.files} with color {args.color}.")

        case "convert_to_pdf":
            print("Converting to pdf...")
            convert_to_pdf(args.files)

        case "convert_to_svg":
            print("Converting to svg...")
            convert_to_svg(args.files)
        case "get_info":
            get_info(args.files, args.json)
        case _:
            print("Use an appropriate command, for help use -h or --help")


if __name__ == "__main__":
    main()


