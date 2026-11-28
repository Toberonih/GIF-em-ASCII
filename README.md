# ASCII GIF Player

Um reprodutor de animações GIF em tempo real renderizado diretamente no terminal em formato ASCII Art. O projeto conta com cálculo dinâmico para tela cheia, centralização automática de imagem e renderização de alta taxa de quadros (FPS) sem tremulação de tela (flicker-free).

---

## Funcionalidades

- Modo Tela Cheia Automático: Detecta a resolução atual do seu terminal e expande a animação até os limites máximos da tela mantendo a proporção correta.
- Centralização Cinemática: Adiciona margens automáticas para manter o GIF centralizado no meio do monitor.
- Zero Tremulação (Flicker-Free): Usa sequências de escape ANSI (\033[H) para sobrescrever quadros em vez de limpar o terminal continuamente, eliminando piscamentos.
- Cursor Invisível: Esconde o cursor piscando durante a execução e o restaura com segurança ao sair (Ctrl + C).
- Alta Nitidez e Contraste: Suporta paletas estendidas de caracteres (como a escala de 70 níveis de cinza de Paul Bourke) e redimensionamento via filtro Lanczos.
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

### 3. Arrastar e Soltar:
Quando o script pedir o caminho do arquivo, basta arrastar o arquivo GIF da pasta e soltá-lo dentro da janela do terminal.

---

## Dica de Ouro: Como ativar o modo HD no Terminal

A resolução máxima do ASCII depende da quantidade de caracteres que cabem no seu terminal:

1. Abra o terminal e coloque-o em tela cheia (F11 ou Alt + Enter).
2. Segure a tecla Ctrl e gire a rodinha do mouse para trás (ou aperte Ctrl + -).
3. Isso reduzirá o tamanho da fonte, fazendo caber 200 a 300 colunas na tela.
4. Ao rodar o GIF, os detalhes finos (como feixes de luz e partículas) parecerão uma imagem real em alta resolução.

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
| Padrão (10 Níveis) | `[" ", ".", ":", "-", "=", "+", "*", "#", "%", "@"]` | Equilíbrio perfeito entre clareza e contraste. |
| Ultra Nitidez (70 Níveis) | `list(" .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$")` | A famosa escala Paul Bourke, com transição suave de 70 tons de cinza. |
| Blocos Unicode | `[" ", "·", "░", "▒", "▓", "█"]` | Visual sólido estilo pixel art. |

---

## Tecnologias Utilizadas

- Python 3
- Pillow (PIL): Processamento e iteração dos quadros do GIF.
- Códigos de Escape ANSI: Controle de buffer, cursor e tela.
- Shutil & OS: Detecção de dimensões do console e suporte a Windows VT100.
