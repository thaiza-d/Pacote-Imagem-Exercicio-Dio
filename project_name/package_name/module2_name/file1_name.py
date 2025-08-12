from skimage.metrics import structural_similarity as ssim
import numpy as np
from skimage import color

def calcular_similaridade(img1, img2):
    """Calcula a similaridade estrutural entre duas imagens."""
    # Converter para escala de cinza se estiver em RGB
    if img1.ndim == 3:
        img1 = color.rgb2gray(img1)
    if img2.ndim == 3:
        img2 = color.rgb2gray(img2)
    score, _ = ssim(img1, img2, full=True)
    return score
