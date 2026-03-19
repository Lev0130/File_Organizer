from pathlib import Path

folder = Path("C:/Users/Leo/Desktop/Libros")
files = {}

for element in folder.iterdir():
    if element.is_file():
        files[element] = element.suffix
    else:
        continue
for file, suffix in files.items():
    suffix_folder = suffix[1:].upper()
    new_folder = folder / suffix_folder
    Path(new_folder).mkdir(exist_ok = True)
    new_path = Path(new_folder) / file.name
    file.rename(new_path)

        
        
        


"""if element.suffix == ".pdf":
    Path("PDF's").mkdir(exist_ok = True)
    pdf = str(Path("PDF's")) + str(element)
    element.rename(pdf)
if element.suffix == ".epub":
    Path("EPUB").mkdir(exist_ok = True)
    epub = Path("EPUB")
    element.rename(epub)
else:
    continue"""