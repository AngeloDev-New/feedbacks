# !pip install qrcode matplotlib
import qrcode
import matplotlib.pyplot as plt

# Lista de cantinas com seus links
cantinas = [
    {"Charles Burguer": "https://docs.google.com/forms/d/e/1FAIpQLSdwoPyx1yOh3QEN3IHs-85rJXc8JaDVhRMuyLLJHoNmNMCYsQ/viewform?usp=dialog"},
    {"Central Burguer": "https://docs.google.com/forms/d/e/1FAIpQLSdSDxtg9oCVp4X2LxpCngCvHspSFfdFLLMV9EvAuVATq29kyg/viewform?usp=dialog"},
    {"Chagas Burguer": "https://docs.google.com/forms/d/e/1FAIpQLSe7ALeeb1u4gPiJJ4YM8W55tSlwP8abfLeG5gyYE61oidyhIA/viewform?usp=dialog"},
]

# Tamanho do grid para exibição (ajusta conforme necessário)
cols = 2
rows = -(-len(cantinas) // cols)  # arredondamento para cima

# Criar uma figura com subplots
fig, axes = plt.subplots(rows, cols, figsize=(5 * cols, 5 * rows))

# Garantir que axes seja sempre uma matriz
axes = axes.flatten() if len(cantinas) > 1 else [axes]

# Gerar e exibir os QR Codes
for i, cantina in enumerate(cantinas):
    nome, link = list(cantina.items())[0]

    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(link)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    axes[i].imshow(img, cmap="gray")
    axes[i].axis("off")
    axes[i].set_title(f"QR Code - {nome}")

# Esconder subplots vazios, se houver
for j in range(i + 1, len(axes)):
    axes[j].axis("off")

plt.tight_layout()
plt.savefig("qr_code.png")
