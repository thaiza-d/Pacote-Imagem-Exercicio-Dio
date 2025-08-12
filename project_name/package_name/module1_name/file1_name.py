from skimage import io
import matplotlib.pyplot as plt

def ler_imagem(caminho):
    """Lê uma imagem do caminho dado e retorna como array."""
    imagem = io.imread(caminho)
    return imagem

def mostrar_imagem(imagem):
    """Mostra a imagem usando matplotlib."""
    plt.imshow(imagem)
    plt.axis('off')
    plt.show()

