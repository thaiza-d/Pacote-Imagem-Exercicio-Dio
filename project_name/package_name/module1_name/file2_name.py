from skimage.transform import resize

def redimensionar_imagem(imagem, nova_largura, nova_altura):
    """Redimensiona a imagem para a largura e altura dadas."""
    imagem_redimensionada = resize(imagem, (nova_altura, nova_largura))
    return imagem_redimensionada
