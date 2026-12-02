from PIL import Image
from pathlib import Path
import numpy as np

parent_dir = Path(__file__).parent
flag_path = parent_dir / "flag.png"
lemur_path = parent_dir / "lemur.png"

flag_rgb = Image.open(str(flag_path)).convert("RGB")
lemur_rgb = Image.open(str(lemur_path)).convert("RGB")

result_pixels = np.array(flag_rgb) ^ np.array(lemur_rgb)
result_img = Image.fromarray(result_pixels, mode="RGB")

result_path = parent_dir / "result.png"
result_img.save(str(result_path))