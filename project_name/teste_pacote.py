from package_name.module1_name.file1_name import ler_imagem, mostrar_imagem
from package_name.module1_name.file2_name import redimensionar_imagem
from package_name.module2_name.file1_name import calcular_similaridade
from package_name.module2_name.file2_name import ajustar_histograma

# Caminhos das imagens
caminho_img1 = r"C:\Users\KATIA\Downloads\Estudos HTML e CSS\mapa 06.png"
caminho_img2 = r"C:\Users\KATIA\Downloads\Estudos HTML e CSS\mapa 07.png"

# Ler imagens
imagem1 = ler_imagem(caminho_img1)
imagem2 = ler_imagem(caminho_img2)

# Mostrar imagem 1
mostrar_imagem(imagem1)

# Redimensionar imagem1 para 200x200
img_redimensionada = redimensionar_imagem(imagem1, 200, 200)
mostrar_imagem(img_redimensionada)

# Calcular similaridade estrutural entre imagem1 e imagem2
score_similaridade = calcular_similaridade(imagem1, imagem2)
print(f"Similaridade estrutural: {score_similaridade:.4f}")

# Ajustar histograma da imagem1 para imagem2
img_hist_ajustada = ajustar_histograma(imagem1, imagem2)
mostrar_imagem(img_hist_ajustada)
