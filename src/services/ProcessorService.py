import dataclasses

from src.models.components.ImageProcessorComponent import ImageProcessor
from src.models.components.MapperOCR import MapperOcr
from src.models.components.OCRComponent import OcrComponent
from src.models.ticket import Ticket


@dataclasses
class ProcessorService:

    def __init__(self):
        self.image_processor = ImageProcessor()
        self.ocr = OcrComponent()
        self.mapper = MapperOcr()

    def process_image(self , imagen_path : str) -> Ticket
        processed_path = self.image_processor.preprocess(imagen_path)
        text = self.ocr.extract_text(processed_path)
        return self.mapper.toEntity(text)


