import os
import sys
import time
import shutil
import argparse
from PIL import Image, ImageSequence, ImageEnhance

if os.name == "nt":
    os.system("")

# Ordem dos símbolos (o primeiro é espaço para o fundo preto ficar invisível)

ASCII_CHARS = [" ", "░", "▒", "▓", "█"]

# Ocupar toda a tela do terminal

def calcular_tela(largura_orig, altura_orig):
    colunas, linhas = shutil.get_terminal_size(fallback=(80, 24))
    altura_max = max(1, linhas - 1)
    largura_max = colunas
    fator_proporcao = (altura_orig / largura_orig) * 0.50
   
    largura = largura_max
    altura = int(largura * fator_proporcao)
   
    if altura > altura_max:
        altura = altura_max
        largura = max(1, int(altura / fator_proporcao))
    
    espaco_esquerda = (colunas - largura) // 2
    espaco_topo = (altura_max - altura) // 2

    return largura, altura, espaco_esquerda, espaco_topo


# Converter o gif em ascii

def frame_para_ascii(frame_rgba, largura, altura, espaco_esq=0, espaco_topo=0, inverter=False):
    fundo = Image.new("RGBA", frame_rgba.size, (0, 0, 0, 255) if not inverter else (255, 255, 255, 255))
    frame_composto = Image.alpha_composite(fundo, frame_rgba).convert("RGB")

    frame_composto = ImageEnhance.Contrast(frame_composto).enhance(1.4)

    img = frame_composto.resize((largura, altura), Image.Resampling.LANCZOS)
    pixels_rgb = img.getdata()

    chars = ASCII_CHARS[::-1] if inverter else ASCII_CHARS
    num_chars = len(chars)

    linhas = []
    if espaco_topo > 0:
        linhas.extend([""] * espaco_topo)

    margem = " " * espaco_esq
    reset = "\033[0m"

    for y in range(altura):
        linha = [margem]
        cor_anterior = None

        for x in range(largura):
            r, g, b = pixels_rgb[y * largura + x]
            brilho = int(0.299 * r + 0.587 * g + 0.114 * b)
            char = chars[brilho * num_chars // 256]

            # Fundo preto: sem código de cor, apenas espaço vazio
            if char == " " or (r < 15 and g < 15 and b < 15):
                if cor_anterior is not None:
                    linha.append(reset)
                    cor_anterior = None
                linha.append(" ")
            else:

 # Otimização de cor

                r_q = (r // 16) * 16
                g_q = (g // 16) * 16
                b_q = (b // 16) * 16
                cor_atual = (r_q, g_q, b_q)

                if cor_atual != cor_anterior:
                    linha.append(f"\033[38;2;{r_q};{g_q};{b_q}m")
                    cor_anterior = cor_atual
                linha.append(char)

        if cor_anterior is not None:
            linha.append(reset)
        linhas.append("".join(linha))

    return "\n".join(linhas)

# Reproduzir o gif em ascii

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

# Maximizar a tela para iniciar o gif

    input("\n>> Maximize a janela do terminal e aperte ENTER para começar...")
    largura_orig, altura_orig = gif.size
    largura, altura, espaco_esq, espaco_topo = calcular_tela(largura_orig, altura_orig)

# Frames originais

    frames_brutos = []
    duracoes = []
    for frame in ImageSequence.Iterator(gif):
        frames_brutos.append(frame.copy().convert("RGBA"))
        d = frame.info.get("duration", 100) / 1000.0
        duracoes.append(d if d > 0 else 0.05)

    if not frames_brutos:
        print("Nenhum quadro encontrado no GIF.", file=sys.stderr)
        return

# Interpolação adicionando um frame intermediario

    frames_interpolados = []
    atrasos = []
    n = len(frames_brutos)

    for i in range(n):
        f_atual = frames_brutos[i]
        f_prox = frames_brutos[(i + 1) % n]
        meio_tempo = duracoes[i] / 2.0


        frames_interpolados.append(f_atual)
        atrasos.append(meio_tempo)


        f_fundido = Image.blend(f_atual, f_prox, 0.5)
        frames_interpolados.append(f_fundido)
        atrasos.append(meio_tempo)

# Renderiza os quadros em ASCII colorido

    quadros_ascii = [
        frame_para_ascii(f, largura, altura, espaco_esq, espaco_topo, inverter)
        for f in frames_interpolados
    ]

    try:
        sys.stdout.write("\033[2J\033[?25l")
        while True:
            for ascii_art, atraso in zip(quadros_ascii, atrasos):
                sys.stdout.write("\033[H" + ascii_art)
                sys.stdout.flush()
                time.sleep(atraso)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\033[?25h\033[0m\n")
        print("Reprodução encerrada.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("arquivo", nargs="?", default=None, help="Caminho para o arquivo .gif")
    parser.add_argument("-i", "--inverter", action="store_true", help="Inverte preto/branco (recomendado para terminais escuros)")

    args = parser.parse_args()

    caminho = args.arquivo
    if not caminho:
        caminho = input("Coloque o caminho do GIF: ").strip()

    if caminho:
        reproduzir_gif(caminho, inverter=args.inverter)
    else:
        print("Nenhum arquivo informado. Encerrando.")