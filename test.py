import os
from PyPDF2 import PdfReader, PdfWriter

def extract_first_page_from_pdfs(input_directory, output_directory):
    """
    Extracts the first page from all PDF files in the input_directory
    and saves them as new PDF files in the output_directory.
    """
    if not os.path.exists(output_directory):
        os.makedirs(output_directory)

    for filename in os.listdir(input_directory):
        if filename.lower().endswith(".pdf"):
            input_filepath = os.path.join(input_directory, filename)
            output_filename = f"first_page_{filename}"
            output_filepath = os.path.join(output_directory, output_filename)

            try:
                with open(input_filepath, 'rb') as pdf_file:
                    pdf_reader = PdfReader(pdf_file)
                    pdf_writer = PdfWriter()

                    # Get the first page (index 0)
                    first_page = pdf_reader.pages[0]
                    pdf_writer.add_page(first_page)

                    with open(output_filepath, 'wb') as output_pdf_file:
                        pdf_writer.write(output_pdf_file)
                print(f"Extracted first page from '{filename}' to '{output_filename}'")
            except Exception as e:
                print(f"Error processing '{filename}': {e}")

# Define your input and output directories
input_pdf_folder = "C:\\sample"  # Replace with your actual path
output_first_pages_folder = "C:\\sample\\output" # Replace with your actual path

extract_first_page_from_pdfs(input_pdf_folder, output_first_pages_folder)