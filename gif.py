import os
import sys
import time
import shutil
import argparse
from PIL import Image, ImageSequence, ImageEnhance

if os.name == "nt":
    os.system("")

# Ordem dos símbolos (o primeiro é espaço para o fundo preto ficar invisível)
ASCII_CHARS = list(" .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$")

# ocupar toda a tela do terminal

def calcular_tela(largura_orig, altura_orig):
    colunas, linhas = shutil.get_terminal_size(fallback=(80, 24))
    altura_max = max(1, linhas - 1)
    largura_max = colunas
    fator_proporcao = (altura_orig / largura_orig) * 0.55
   
    largura = largura_max
    altura = int(largura * fator_proporcao)
   
    if altura > altura_max:
        altura = altura_max
        largura = max(1, int(altura / fator_proporcao))
    
    espaco_esquerda = (colunas - largura) // 2
    espaco_topo = (altura_max - altura) // 2

    return largura, altura, espaco_esquerda, espaco_topo


# converter o gif em ascii

def frame_para_ascii(frame, largura, altura, espaco_esq=0, espaco_topo=0, inverter=False):
    frame_rgba = frame.convert("RGBA")
    fundo = Image.new("RGBA", frame_rgba.size, (0, 0, 0, 255) if not inverter else (255, 255, 255, 255))
    frame_composto = Image.alpha_composite(fundo, frame_rgba).convert("L")

    frame_composto = ImageEnhance.Contrast(frame_composto).enhance(2.0)

    img = frame_composto.resize((largura, altura), Image.Resampling.LANCZOS)
    pixels = img.getdata()

    chars = ASCII_CHARS[::-1] if inverter else ASCII_CHARS
    num_chars = len(chars)

    caracteres = "".join(chars[pixel * num_chars // 256] for pixel in pixels)
    
    margem_esq = " " * espaco_esq
    linhas = [margem_esq + caracteres[i : i + largura] for i in range(0, len(caracteres), largura)]
    
    linhas_topo = [""] * espaco_topo
    return "\n".join(linhas_topo + linhas)

# reproduzir o gif em ascii

def reproduzir_gif(caminho_gif, inverter=False):
    caminho_gif = caminho_gif.strip("\"'")

    if not os.path.isfile(caminho_gif):
        print(f"Erro: Arquivo '{caminho_gif}' não encontrado.", file=sys.stderr)
        return

    try:
        gif = Image.open(caminho_gif)
    except Exception as e:
        print(f"Erro ao abrir o arquivo GIF: {e}", file=sys.stderr)
        return

#maximizar a tela para iniciar o gif

    input("\n>> Maximize a janela do terminal e aperte ENTER para começar...")

    print("Processando quadros para tela cheia...")
    largura_orig, altura_orig = gif.size
    largura, altura, espaco_esq, espaco_topo = calcular_tela(largura_orig, altura_orig)

    quadros_ascii = []
    atrasos = []

    for frame in ImageSequence.Iterator(gif):
        quadros_ascii.append(frame_para_ascii(frame.copy(), largura, altura, espaco_esq, espaco_topo, inverter))
        duracao = frame.info.get("duration", 100) / 1000.0
        atrasos.append(duracao if duracao > 0 else 0.05)

    if not quadros_ascii:
        print("Nenhum quadro encontrado no GIF.", file=sys.stderr)
        return

    try:
        sys.stdout.write("\033[2J\033[?25l")
        while True:
            for ascii_art, atraso in zip(quadros_ascii, atrasos):
                # Reposiciona o cursor no topo esquerdo (\033[H) sem piscar a tela
                sys.stdout.write("\033[H" + ascii_art)
                sys.stdout.flush()
                time.sleep(atraso)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\033[?25h\n")
        print("Reprodução encerrada.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Reproduz animações GIF em formato ASCII no terminal.")
    parser.add_argument("arquivo", nargs="?", default=None, help="Caminho para o arquivo .gif")
    parser.add_argument("-i", "--inverter", action="store_true", help="Inverte claro/escuro (recomendado para terminais escuros)")

    args = parser.parse_args()

    caminho = args.arquivo
    if not caminho:
        caminho = input("Coloque o caminho do GIF: ").strip()

    if caminho:
        reproduzir_gif(caminho, inverter=args.inverter)
    else:
        print("Nenhum arquivo informado. Encerrando.")