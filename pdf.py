import fitz  # PyMuPDF
from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Función para extraer texto con OCR
def extraer_texto_ocr(pdf_path):
    texto_total = ""

    # Abre el archivo PDF
    with fitz.open(pdf_path) as pdf:
        # Itera sobre cada página
        for pagina in range(len(pdf)):
            # Obtiene la página
            pagina_pdf = pdf[pagina]
            
            # Convierte la página a una imagen
            pix = pagina_pdf.get_pixmap()
            imagen = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

            # Realiza OCR en la imagen
            texto = pytesseract.image_to_string(imagen)
            texto_total += texto

    return texto_total

# Ruta del archivo PDF
ruta_pdf = 'texto.png'
texto_extraido = extraer_texto_ocr(ruta_pdf)
print(texto_extraido)
