# ======================================
# Post-Processing Magic Workshop
# Enhancing AI-Generated Images
# Using Stable Diffusion + Pillow
# ======================================

from diffusers import StableDiffusionPipeline
from PIL import Image, ImageEnhance, ImageFilter
import torch

# -------------------------------
# STEP 1: Generate AI Image
# -------------------------------

print("Loading Stable Diffusion...")

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float32
)

prompt = input("Enter image theme: ")

print("Generating image...")

image = pipe(prompt).images[0]

generated_file = "generated_image.png"
image.save(generated_file)

print("Generated image saved.")


# -------------------------------
# STEP 2: Enhance Image
# -------------------------------

print("Enhancing image...")

img = Image.open(generated_file)

# Increase brightness
brightness = ImageEnhance.Brightness(img)
img = brightness.enhance(1.2)

# Increase contrast
contrast = ImageEnhance.Contrast(img)
img = contrast.enhance(1.3)

# Increase color
color = ImageEnhance.Color(img)
img = color.enhance(1.5)

# Increase sharpness
sharp = ImageEnhance.Sharpness(img)
img = sharp.enhance(2.0)

# Apply smooth filter
img = img.filter(ImageFilter.SMOOTH)

enhanced_file = "enhanced_image.png"
img.save(enhanced_file)

print("Enhanced image saved.")


# -------------------------------
# STEP 3: Display Result
# -------------------------------

original = Image.open(generated_file)
enhanced = Image.open(enhanced_file)

print("\nCompleted!")
print("Original:", generated_file)
print("Enhanced:", enhanced_file)

original.show()
enhanced.show()