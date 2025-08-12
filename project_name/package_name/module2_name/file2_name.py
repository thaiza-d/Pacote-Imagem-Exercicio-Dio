from skimage.exposure import match_histograms

def ajustar_histograma(imagem_origem, imagem_referencia):
    """Faz o ajuste do histograma da imagem_origem para a imagem_referencia."""
    imagem_ajustada = match_histograms(imagem_origem, imagem_referencia, multichannel=True)
    return imagem_ajustada
