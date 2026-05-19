import PyPDF2

try:
    with open('../../../La panaderia.pdf', 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        print(f"Total pages: {len(reader.pages)}")
        
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text.strip():
                print(f"--- Page {i + 1} ---")
                print(text)
            else:
                print(f"--- Page {i + 1} (No text found, might be an image) ---")
except Exception as e:
    print(f"Error: {e}")
