import fitz  # PyMuPDF
from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Función para extraer texto con OCR
def extraer_texto_ocr(pdf_path, pagina_inicio=63, pagina_fin=98):
    texto_total = ""

    # Abre el archivo PDF
    with fitz.open(pdf_path) as pdf:
        # Asegúrate de que el rango esté dentro de los límites del PDF
        pagina_fin = min(pagina_fin, len(pdf))  # No exceder el número total de páginas

        # Itera sobre el rango de páginas especificado
        for pagina in range(pagina_inicio - 1, pagina_fin):  # -1 porque fitz usa indexación 0
            # Obtiene la página
            pagina_pdf = pdf[pagina]
            
            # Convierte la página a una imagen
            pix = pagina_pdf.get_pixmap()
            imagen = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

            # Realiza OCR en la imagen
            texto = pytesseract.image_to_string(imagen, lang='spa')
            texto_total += texto

    return texto_total

# Ruta del archivo PDF
ruta_pdf ='' #introducir ruta de archivo aca
texto_extraido = extraer_texto_ocr(ruta_pdf, 1, 97)  # Procesa de la página 1 a la 97
print(texto_extraido)
