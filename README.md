# ASCII GIF Player

Um reprodutor de animações GIF em tempo real renderizado diretamente no terminal em formato ASCII Art colorido. O projeto conta com cálculo dinâmico para tela cheia, centralização automática de imagem, interpolação de quadros para ultra-fluidez e renderização de alta taxa de quadros (FPS) com suporte a cores reais (TrueColor 24-bit) sem tremulação de tela (flicker-free).

---

## Funcionalidades

- Cores Reais (TrueColor 24-bit): Extrai as cores originais RGB de cada pixel do GIF e renderiza no terminal com sequências de escape ANSI.
- Otimização Inteligente de Cores: Agrupa blocos de cores similares e ignora pixels pretos, reduzindo em mais de 90% a carga de dados no terminal e garantindo 60 FPS lisos.
- Interpolação de Quadros (Frame Blending): Gera automaticamente quadros intermediários por fusão suave (Image.blend), dobrando a taxa de quadros e eliminando engasgos entre movimentos.
- Modo Tela Cheia Automático: Detecta a resolução atual do seu terminal e expande a animação até os limites máximos da tela mantendo a proporção correta.
- Centralização Cinemática: Adiciona margens automáticas para manter o GIF centralizado no meio do monitor.
- Zero Tremulação (Flicker-Free): Usa sequências de escape ANSI (\033[H) para sobrescrever quadros em vez de limpar o terminal continuamente, eliminando piscamentos.
- Cursor Invisível: Esconde o cursor piscando durante a execução e o restaura com segurança ao sair (Ctrl + C).
- Alta Nitidez e Contraste: Utiliza redimensionamento via filtro Lanczos com realce de contraste de 1.4x para destacar contornos e detalhes finos.
- Compatível com Executável (.exe): Pode ser compilado em arquivo único sem dependência de instalação do Python.

---

## Pré-requisitos

- Python 3.8+
- Biblioteca Pillow

Para instalar a biblioteca necessária:
```bash
pip install pillow
```
(ou no Windows: `py -m pip install pillow`)

---

## Como Usar

### 1. Executando diretamente pelo Python:
```bash
py gif.py
```
> O programa solicitará o caminho do seu arquivo .gif caso não tenha sido passado como argumento.

### 2. Passando o arquivo por linha de comando:
```bash
py gif.py "caminho/para/animacao.gif"
```

### 3. Invertendo cores (para fundos claros/escuros):
```bash
py gif.py "caminho/para/animacao.gif" -i
```

### 4. Arrastar e Soltar:
Quando o script pedir o caminho do arquivo, basta arrastar o arquivo GIF da pasta e soltá-lo dentro da janela do terminal.

---

## Dica de Ouro: Como ativar o modo HD no Terminal

A resolução máxima do ASCII depende da quantidade de caracteres que cabem no seu terminal:

1. Abra o terminal e coloque-o em tela cheia (F11 ou Alt + Enter).
2. Segure a tecla Ctrl e gire a rodinha do mouse para trás (ou aperte Ctrl + -).
3. Isso reduzirá o tamanho da fonte, fazendo caber 200 a 300 colunas na tela.
4. Ao rodar o GIF, os detalhes finos e as cores parecerão uma imagem real em alta resolução.

---

## Como Compilar para .exe (Executável Independente)

Se quiser gerar um executável para rodar em qualquer computador Windows sem precisar do Python instalado:

1. Instale o PyInstaller:
   ```cmd
   py -m pip install pyinstaller
   ```

2. Compile para um único arquivo com janela de console:
   ```cmd
   py -m PyInstaller --onefile --console gif.py
   ```

3. O seu executável pronto estará na pasta `dist/gif.exe`.
   > Truque: Você pode simplesmente arrastar qualquer arquivo .gif com o mouse e soltar em cima do gif.exe para reproduzi-lo automaticamente.

---

## Personalização das Paletas de Caracteres

Você pode alterar a variável ASCII_CHARS dentro do código para mudar a estética da renderização:

| Estilo | Paleta | Descrição |
|---|---|---|
| Blocos de Sombreamento (Atual) | `[" ", "░", "▒", "▓", "█"]` | Visual limpo estilo pixel art com preenchimento sólido. |
| Blocos com Partículas | `[" ", "·", "•", "░", "▒", "▓", "█"]` | Ideal para efeitos cósmicos, fumaça e poeira fina. |
| Clássico Monocromático (10 Níveis) | `[" ", ".", ":", "-", "=", "+", "*", "#", "%", "@"]` | Visual clássico de terminal ASCII. |
| Ultra Nitidez (70 Níveis) | `list(" .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$")` | A famosa escala Paul Bourke, com transição suave de 70 tons. |

---

## Tecnologias Utilizadas

- Python 3
- Pillow (PIL): Processamento, interpolação (Image.blend) e iteração dos quadros do GIF.
- Códigos de Escape ANSI TrueColor: Cores de 24 bits e controle de buffer/cursor.
- Shutil & OS: Detecção de dimensões do console e suporte a Windows VT100.
