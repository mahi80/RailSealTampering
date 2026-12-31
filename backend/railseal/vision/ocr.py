from PIL import Image


class IdentifierReader:
    """Optional OCR adapter. OCR output always requires operator confirmation."""

    def __init__(self, enabled: bool = False) -> None:
        self.enabled = enabled
        self.status = "disabled"
        if enabled:
            try:
                import pytesseract
                self.status = "ready"
            except ImportError:
                self.status = "dependency_missing"

    def read(self, image: Image.Image) -> str | None:
        if not self.enabled or self.status != "ready":
            return None
        try:
            import pytesseract
            value = " ".join(pytesseract.image_to_string(image, config="--psm 6").split())
            return value or None
        except Exception:
            self.status = "runtime_error"
            return None
