import pymupdf as pm
import json



def get_info(files : list[str],
             as_json : bool = False
             ) -> None:

    #length of the longest key in metadata which is "creationDate" 
    max_len = 12
    padding = 2

    if as_json:
        try:
            for file in files:
                doc = pm.open(file)
                print(f"Metadata for file \"{file}\": ")
                print(json.dumps(doc.metadata, indent=2))
        except FileNotFoundError:
            print(f"Error: File not found: \"{file}\" (skipped).")
    else:
        try:
            for file in files:
                doc = pm.open(file)
                print(f"Metadata for file \"{file}\": ")
                metadata = doc.metadata
                for key, value in metadata.items():
                    if value in [None, '']:
                        print(f"\t{f'{key}:':<{max_len + padding}} (none)")
                    elif key in ["creationDate", "modDate"]:
                        creationDate = value.lstrip("D:")
                        year = creationDate[0:4]
                        month = creationDate[4:6]
                        day = creationDate[6:8]

                        print(f"\t{f'{key}:':<{max_len + padding}} {day}, {month}, {year}")
                    else:
                        print(f"\t{f'{key}:':<{max_len + padding}} {value}")
                print()
        except FileNotFoundError:
            print(f"Error: File not found: \"{file}\" (skipped).")




