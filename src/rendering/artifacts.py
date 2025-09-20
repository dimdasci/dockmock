import random
import tempfile
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance
import fitz  # PyMuPDF


class ScanningArtifacts:
    def __init__(self, intensity: float = 0.5) -> None:
        self.intensity = intensity

    def apply_artifacts(self, pdf_path: Path) -> Path:
        """Apply scanning artifacts to a PDF file."""
        # Convert PDF to images
        doc = fitz.open(str(pdf_path))
        images = []

        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            # Render page to image at 300 DPI
            mat = fitz.Matrix(300 / 72, 300 / 72)
            pix = page.get_pixmap(matrix=mat)
            img_data = pix.tobytes("ppm")

            # Create PIL image from bytes
            with tempfile.NamedTemporaryFile(suffix=".ppm", delete=False) as tmp:
                tmp.write(img_data)
                tmp.flush()
                img = Image.open(tmp.name).convert("RGB")

            # Apply artifacts to the image
            processed_img = self._process_image(img)
            images.append(processed_img)

        doc.close()

        # Convert back to PDF
        output_path = pdf_path.with_suffix(".processed.pdf")
        if images:
            images[0].save(
                str(output_path),
                "PDF",
                save_all=True,
                append_images=images[1:] if len(images) > 1 else [],
            )

        # Replace original file
        output_path.replace(pdf_path)
        return pdf_path

    def _process_image(self, image: Image.Image) -> Image.Image:
        """Apply various scanning artifacts to an image."""
        # 1. Rotation (1-3 degrees)
        if random.random() < 0.8:  # 80% chance
            angle = random.uniform(-3, 3) * self.intensity
            image = image.rotate(angle, expand=True, fillcolor="white")

        # 2. Add noise
        if random.random() < 0.6:  # 60% chance
            image = self._add_noise(image)

        # 3. Slight blur
        if random.random() < 0.4:  # 40% chance
            blur_radius = random.uniform(0.1, 0.5) * self.intensity
            image = image.filter(ImageFilter.GaussianBlur(radius=blur_radius))

        # 4. Brightness/contrast variations
        if random.random() < 0.7:  # 70% chance
            # Brightness
            brightness_factor = 1.0 + random.uniform(-0.1, 0.1) * self.intensity
            brightness_enhancer = ImageEnhance.Brightness(image)
            image = brightness_enhancer.enhance(brightness_factor)

            # Contrast
            contrast_factor = 1.0 + random.uniform(-0.15, 0.15) * self.intensity
            contrast_enhancer = ImageEnhance.Contrast(image)
            image = contrast_enhancer.enhance(contrast_factor)

        # 5. Compression artifacts (simulate by reducing quality and restoring)
        if random.random() < 0.5:  # 50% chance
            with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
                quality = int(85 - (15 * self.intensity))
                image.save(tmp.name, "JPEG", quality=quality)
                image = Image.open(tmp.name).convert("RGB")

        return image

    def _add_noise(self, image: Image.Image) -> Image.Image:
        """Add random noise to simulate scanner grain."""
        import numpy as np

        # Convert to numpy array
        img_array = np.array(image)

        # Generate noise
        noise_intensity = int(10 * self.intensity)
        noise = np.random.randint(
            -noise_intensity, noise_intensity + 1, img_array.shape, dtype=np.int16
        )

        # Add noise and clip values
        noisy_array = np.clip(img_array.astype(np.int16) + noise, 0, 255).astype(
            np.uint8
        )

        # Convert back to PIL Image
        return Image.fromarray(noisy_array)
