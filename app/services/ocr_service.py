import pdfplumber
import pytesseract
from PIL import Image
import io
from typing import Dict, Any, List

class OCRService:
    def __init__(self, lang: str = "deu+eng"):
        self.lang = lang

    def extract_text_from_pdf(self, pdf_path: str) -> List[Dict[str, Any]]:
        """
        Extracts text page-by-page. Uses native text extraction first.
        If a page yields minimal text (scanned PDF), falls back to Tesseract OCR.
        """
        pages_content = []
        
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, start=1):
                text = page.extract_text() or ""
                
                # If page has fewer than 20 words, treat as scanned document and perform OCR
                if len(text.split()) < 20:
                    image = page.to_image(resolution=300).original
                    ocr_text = pytesseract.image_to_string(image, lang=self.lang)
                    final_text = ocr_text if len(ocr_text) > len(text) else text
                    extraction_method = "ocr"
                else:
                    final_text = text
                    extraction_method = "native"

                pages_content.append({
                    "page": page_num,
                    "text": final_text.strip(),
                    "method": extraction_method
                })
                
        return pages_content

ocr_service = OCRService()
