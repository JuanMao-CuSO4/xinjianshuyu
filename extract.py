import os
import docx
from pypdf import PdfReader

dir_path = "C:\\Users\\tcs20\\Downloads\\xinjianshuyu\\historical_issues"
output_file = "C:\\Users\\tcs20\\Downloads\\xinjianshuyu\\historical_texts.txt"

with open(output_file, 'w', encoding='utf-8') as out:
    for filename in os.listdir(dir_path):
        filepath = os.path.join(dir_path, filename)
        out.write(f"\n\n{'='*50}\nFILE: {filename}\n{'='*50}\n\n")
        
        if filename.endswith('.docx'):
            try:
                doc = docx.Document(filepath)
                for para in doc.paragraphs:
                    out.write(para.text + "\n")
            except Exception as e:
                out.write(f"Error parsing DOCX: {e}\n")
                
        elif filename.endswith('.pdf'):
            try:
                reader = PdfReader(filepath)
                for page in reader.pages:
                    # check if the text extraction is fine
                    text = page.extract_text()
                    if text:
                        out.write(text + "\n")
            except Exception as e:
                out.write(f"Error parsing PDF: {e}\n")
