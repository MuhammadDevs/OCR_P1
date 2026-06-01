from paddleocr import PaddleOCR
from pdf2image import convert_from_path
import tempfile
import os
import gc
import time

ocr = PaddleOCR(
    use_angle_cls=True,
    lang="en",
    use_gpu=False,
    enable_mkldnn=False,
    show_log=False
)

def extract_text_from_pdf(pdf_path):

    print("STEP 1: Converting PDF")

    pages = convert_from_path(pdf_path)

    print(f"STEP 2: Pages found = {len(pages)}")

    full_text = ""

    for i, page in enumerate(pages):

        print(f"STEP 3: Processing page {i+1}")

        temp_image = tempfile.NamedTemporaryFile(
            suffix=".jpg",
            delete=False
        )

        image_path = temp_image.name
        temp_image.close()

        page.save(image_path, "JPEG")

        print("STEP 4: Image saved")

        print("STEP 5: Starting OCR")

        result = ocr.ocr(image_path, cls=True)

        print("STEP 6: OCR Finished")

        if result and result[0]:
            for line in result[0]:
                full_text += line[1][0] + "\n"

        try:
            os.remove(image_path)
        except Exception as e:
            print("Delete Error:", e)

    print("STEP 7: Returning Text")

    return full_text