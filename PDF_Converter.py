from pathlib import Path
from PIL import Image

ascii_art = r"""
██████╗ ██████╗ ███████╗                                                     
██╔══██╗██╔══██╗██╔════╝                                                     
██████╔╝██║  ██║█████╗                                                       
██╔═══╝ ██║  ██║██╔══╝                                                       
██║     ██████╔╝██║                                                          
╚═╝     ╚═════╝ ╚═╝                                                          
                                                                             
 ██████╗ ██████╗ ███╗   ██╗██╗   ██╗███████╗██████╗ ████████╗███████╗██████╗ 
██╔════╝██╔═══██╗████╗  ██║██║   ██║██╔════╝██╔══██╗╚══██╔══╝██╔════╝██╔══██╗
██║     ██║   ██║██╔██╗ ██║██║   ██║█████╗  ██████╔╝   ██║   █████╗  ██████╔╝
██║     ██║   ██║██║╚██╗██║╚██╗ ██╔╝██╔══╝  ██╔══██╗   ██║   ██╔══╝  ██╔══██╗
╚██████╗╚██████╔╝██║ ╚████║ ╚████╔╝ ███████╗██║  ██║   ██║   ███████╗██║  ██║
 ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝  ╚═══╝  ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
                                            by Mauro Alberto Perugini v.0.1
"""

print(ascii_art)

base = Path(__file__).parent / "images_to_convert"
base.mkdir(exist_ok=True)

# Trova immagini
files = [f for f in base.iterdir() if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".bmp"}]

# Gestione cartella vuota
if not files:
    print(f"No images found in the folder: {base}")
    print("Supported image extensions: .png .jpg .jpeg .webp .bmp")
    print("\nPlease put the images you want to convert into the 'images_to_convert' folder.")
    input("Press Enter once you've added the images to continue...\n")
    # Ricarica lista file
    files = [f for f in base.iterdir() if f.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".bmp"}]
    if not files:
        print("Still no images found. Exiting...")
        input("Press Enter to exit...")
        exit()

# Crea dizionario numerato
filedict = {i+1: f for i, f in enumerate(files)}
print(f"Images found in the folder:\n{base}\n")
for i, f in filedict.items():
    print(f"{i}. {f.name}")

# Input utente con possibilità di uscita
while True:
    user_input = input("\nChoose a file to convert (or type 'quit' to exit): ").strip()
    if user_input.lower() == "quit":
        input("\nPress Enter to exit...")
        exit()
    try:
        idx = int(user_input)
        target = filedict.get(idx)
        if target:
            break
        else:
            print("Invalid number, try again.")
    except ValueError:
        print("Not a number, try again.")

# Conversione in PDF
img = Image.open(target).convert("RGB")
out = target.with_suffix(".pdf")
img.save(out)
print(f"\nCreated: {out}")

# Pausa finale per leggere messaggi
input("\nPress Enter to exit...")
