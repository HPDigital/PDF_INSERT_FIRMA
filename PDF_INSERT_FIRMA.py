"""
PDF_INSERT_FIRMA
"""

#!/usr/bin/env python
# coding: utf-8

# In[6]:


from PyPDF2 import PdfReader, PdfWriter
from PIL import Image, ImageChops

def create_signature_stamp(signature_image_path, page_width, page_height, x_position, y_position):
    """
    Crea una estampa de la firma con un fondo transparente del tamaño de la página.
    """
    # Cargar la imagen de la firma
    signature = Image.open(signature_image_path).convert("RGBA")

    # Crear una imagen transparente del tamaño de la página
    stamp = Image.new("RGBA", (page_width, page_height), (255, 255, 255, 0))


    # Insertar la firma en la posición especificada
    stamp.paste(signature, (x_position, y_position), signature)

    return stamp

def insert_signature(pdf_path, signature_image_path, output_pdf_path, page_number=0, x_position=50, y_position=50):
    """
    Inserta una firma en un documento PDF.
    """
    # Cargar el PDF
    reader = PdfReader(pdf_path)
    writer = PdfWriter()

    # Iterar a través de las páginas del PDF
    for i, page in enumerate(reader.pages):
        # Si es la página donde queremos añadir la firma
        if i == page_number:
            # Convertir la página a una "imagen"
            page_as_image = Image.new("RGB", (page.mediabox[2], page.mediabox[3]), "white")

            # Crear la estampa de la firma
            signature_stamp = create_signature_stamp(signature_image_path, page.mediabox[2], page.mediabox[3], x_position, y_position)

            # Combinar la página con la estampa de la firma
            combined_page = Image.alpha_composite(page_as_image.convert("RGBA"), signature_stamp)

            # Guardar la página combinada como un archivo temporal
            combined_page.save("temp_page.jpg", "JPEG")

            # Añadir la página modificada al PDF de salida
            writer.add_page(reader.pages[i])
        else:
            writer.add_page(page)

    # Guardar el PDF modificado
    with open(output_pdf_path, "wb") as out:
        writer.write(out)

# Ejemplo de uso
pdf_path="C:\\Users\\HP\\Downloads\\Frima pierre.pdf"
signature_image_path= "C:\\Users\\HP\Pictures\\firma_sin_fondo.png"
output_pdf_path="C:\\Users\\HP\\Downloads\\Frima pierre2.pdf"

insert_signature(pdf_path, signature_image_path, output_pdf_path, page_number=0 , x_position=100, y_position=100)


# In[10]:


import PyPDF2
from PIL import Image

def add_signature_to_pdf(input_pdf_path, signature_image_path, output_pdf_path, signature_coords):
    """
    Inserta una imagen de firma en la primera página de un documento PDF.

    Parámetros:
    - input_pdf_path: Ruta al archivo PDF original.
    - signature_image_path: Ruta a la imagen de la firma.
    - output_pdf_path: Ruta donde se guardará el PDF firmado.
    - signature_coords: Una tupla (x, y, width, height) que define la posición
      y el tamaño de la firma en la página.
    """
    # Cargar el PDF original y preparar el objeto writer para el PDF de salida
    reader = PyPDF2.PdfReader(input_pdf_path)
    writer = PyPDF2.PdfWriter()

    # Cargar la imagen de la firma
    signature = Image.open(signature_image_path)

    # Recorrer todas las páginas del documento original
    for i, page in enumerate(reader.pages):
        # Sólo añadir la firma a la página deseada
        if i == 0:  # Aquí estamos insertando la firma solo en la primera página
            # Ajustar el tamaño de la firma si es necesario
            signature_resized = signature.resize((signature_coords[2], signature_coords[3]))

            # Convertir la imagen PIL a un objeto BytesIO
            from io import BytesIO
            img_temp = BytesIO()
            signature_resized.save(img_temp, format="PNG")
            img_temp.seek(0)

            # Insertar la imagen de la firma en la página
            page.add_image(img_temp, signature_coords[0], signature_coords[1], signature_coords[2], signature_coords[3])

        # Añadir la página (con o sin firma) al documento de salida
        writer.add_page(page)

    # Guardar el documento PDF firmado
    with open(output_pdf_path, 'wb') as out_pdf_file:
        writer.write(out_pdf_file)

# Uso de la función

input_pdf_path="C:\\Users\\HP\\Downloads\\Frima pierre.pdf"
signature_image_path= "C:\\Users\\HP\Pictures\\firma_sin_fondo.png"
output_pdf_path="C:\\Users\\HP\\Downloads\\Frima pierre2.pdf"
add_signature_to_pdf(input_pdf_path, signature_image_path, output_pdf_path, (100, 100, 200, 50))


# In[ ]:






if __name__ == "__main__":
    pass
