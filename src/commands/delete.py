import pymupdf as pm


def delete_pages(files : list[str], pages : str, output_name : str | None = None) -> None:

    pages = pages.strip()
    all_pages : list[str] = pages.split(",")

    for file in files:
        with pm.open(file) as doc:

            pairs : list [tuple[int,int]] = []

            for instance in all_pages:
                if '-' in instance:
                    from_page, to_page = map(int, instance.split('-'))
                else:
                    from_page : int = int(instance)
                    to_page   : int = int(instance)

                pairs.append((from_page, to_page))


            pairs.sort(key=lambda pair: pair[0], reverse=True)
                
            for pair in pairs:
                # subtract 1 becuase the pages are 0 indexed
                doc.delete_pages(from_page=pair[0] - 1, to_page=pair[1] -1 )
            if output_name is not None:
                doc.save(f"{output_name.removesuffix('.pdf')}.pdf")
            else:
                doc.save(f"{file.removesuffix('.pdf')}_deleted_pages.pdf")


