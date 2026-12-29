# Cinemática Lab

**Cinemática Lab** é um aplicativo em Python para análise de movimento a partir de vídeos, desenvolvido com foco em experimentos didáticos de Física, especialmente estudos de cinemática em sala de aula.

O programa permite importar um vídeo, navegar frame a frame, configurar escalas espaciais e temporais, corrigir paralaxe, gerar frames com quadriculado cartesiano e marcar manualmente a posição de um objeto ao longo do tempo.

---

## Objetivo do projeto

O objetivo do **Cinemática Lab** é facilitar a análise experimental de movimentos registrados em vídeo, permitindo que professores e estudantes obtenham, de forma visual e didática, dados do tipo:

```text
(t, x, y)
```

a partir de imagens extraídas de um vídeo.

O aplicativo é especialmente útil para situações como:

- lançamento vertical;
- queda livre;
- movimento de projéteis;
- movimentos filmados em câmera lenta;
- experimentos com cronômetro visível no vídeo;
- atividades de laboratório escolar com régua, fita métrica ou escala visual.

---

## Funcionalidades principais

### Importação de vídeo

O usuário pode selecionar arquivos de vídeo nos formatos:

```text
.mp4
.avi
.mov
```

Após a importação, o vídeo pode ser navegado frame a frame ou por controle deslizante.

---

## Painel de controle lateral

A versão atual conta com um painel lateral de configuração, no qual o usuário define todos os parâmetros antes do processamento:

- frame central da análise;
- quantidade de frames antes e depois do frame central;
- pontos usados para calibração espacial;
- distância real conhecida;
- origem do sistema cartesiano (`O`);
- ponto na direção e sentido positivo do eixo X (`Eixo X (+)`, marcador `X+`);
- frames de referência temporal (somente leitura, definidos pelo botão `📍 Atual`);
- tempos reais associados aos frames;
- parâmetros de correção de paralaxe;
- controle de densidade da grade azul (`-` e `+`, habilitado após o processamento).

O painel possui **barra de rolagem vertical** (com suporte à roda do mouse) para uso em telas menores. Os campos numéricos aceitam tanto vírgula (`,`) quanto ponto (`.`), e o programa verifica se há campos em branco antes de processar.

Após o processamento, o painel de configuração é bloqueado para preservar os parâmetros usados na análise (permanecendo ativos apenas os controles de densidade da grade e a exportação).

---

## Navegação pelos frames

Durante a configuração, o usuário pode navegar pelo vídeo de duas formas:

- usando as setas do teclado;
- usando o controle deslizante no painel lateral.

Isso permite encontrar rapidamente:

- o frame central do movimento;
- os frames de referência temporal;
- os pontos de calibração.

---

## Calibração espacial

A calibração espacial é feita a partir de dois pontos marcados na imagem e de uma distância real conhecida.

Os dois pontos podem estar em qualquer direção. O programa calcula a distância em pixels usando o Teorema de Pitágoras:

```text
distância_pixels = √[(x2 - x1)² + (y2 - y1)²]
```

A partir disso, calcula a escala:

```text
pixels_por_unidade = distância_pixels / distância_real
```

---

## Sistema cartesiano configurável

O usuário define dois pontos com o botão `🎯`:

1. a **origem** do sistema cartesiano (`O`);
2. um ponto na **direção e sentido positivo do eixo X** (`Eixo X (+)`, marcador `X+`).

A partir desses dois pontos, o programa calcula uma base ortonormal rotacionada:

```text
ux = (px - x0) / norm
uy = (py - y0) / norm
vetor_x = (ux, uy)
vetor_y = (uy, -ux)
```

Dessa forma, o sistema de eixos pode ficar **inclinado em relação à tela** para compensar uma câmera desalinhada, mantendo os eixos `x` e `y` perpendiculares entre si. As coordenadas de qualquer pixel são calculadas por projeção vetorial (produto escalar):

```text
x = ((dx · ux) + (dy · uy)) / pixels_por_unidade
y = ((dx · vx) + (dy · vy)) / pixels_por_unidade
```

O sistema é usado para:

- desenhar os eixos cartesianos rotacionados;
- gerar o quadriculado azul inclinado;
- calcular as coordenadas dos pontos marcados;
- exibir as coordenadas do mouse no rodapé do programa.

---

## Calibração temporal

A calibração temporal pode ser feita a partir de dois frames de referência:

- frame correspondente a `t0`;
- tempo real associado a `t0`;
- frame correspondente a `tf`;
- tempo real associado a `tf`.

O programa calcula:

```text
Δt_por_frame = (tf - t0) / (frame_tf - frame_t0)
```

Essa abordagem permite usar o tempo real mostrado no cronômetro do vídeo, em vez de depender exclusivamente do FPS informado pelo arquivo.

---

## Correção de paralaxe

O programa permite aplicar uma correção de paralaxe considerando a geometria entre:

- a câmera;
- a escala de referência, como uma régua ou fita métrica;
- o objeto em movimento.

O painel inclui os campos:

```text
Distância câmera D (cm) = distância da câmera até a fita métrica/escala
Distância objeto d (cm) = distância do objeto até a fita métrica/escala
```

com as condições `D > 0` e `0 <= d < D`.

O fator usado é:

```text
fator_paralaxe = (D - d) / D
```

e a escala espacial corrigida passa a ser:

```text
pixels_por_unidade_corrigido = pixels_por_unidade / fator_paralaxe
```

Esse fator é incorporado à escala espacial, afetando:

- o quadriculado;
- os eixos;
- as coordenadas do mouse;
- as coordenadas dos pontos marcados nos frames.

---

## Quadriculado e eixos

Após o processamento, os frames são exportados com:

- quadriculado azul alinhado à orientação do sistema cartesiano;
- eixos cartesianos pretos;
- origem marcada (`0`);
- numeração dos eixos de 5 em 5 unidades;
- pequenas marcas pretas nos valores numerados;
- cronômetro no canto inferior esquerdo (com vírgula como separador decimal).

A **densidade da grade azul** (em múltiplos inteiros de `1 cm`: `1, 2, 3, 4, 5 cm...`) pode ser ajustada após o processamento pelos botões **`-`** e **`+`** abaixo de **Processar frames**. Os quadros exibidos e exportados são atualizados automaticamente sem precisar reprocessar o vídeo.

A espessura do quadriculado pode ser ajustada diretamente no início do arquivo `.py`:

```python
ESPESSURA_GRADE_AZUL = 1
```

---

## Lupa de precisão

Durante a marcação dos pontos, o programa exibe uma lupa no canto superior esquerdo da imagem.

A lupa amplia a região ao redor do mouse, facilitando a seleção precisa de pontos.

A ampliação pode ser ajustada no início do código:

```python
FATOR_LUPA = 3
RAIO_CAPTURA_LUPA = 20
MARGEM_LUPA = 10
```

---

## Marcação de pontos nos frames processados

Depois que os frames são processados, o usuário pode navegar pelos resultados e clicar sobre o objeto em cada frame.

Para cada clique, o programa registra:

```text
(t, x, y)
```

A marcação aparece na imagem com:

- uma bolinha branca com contorno preto;
- texto branco contornado de preto;
- coordenadas no formato `(t, x, y)` com vírgula como separador decimal.

Se o usuário clicar novamente no mesmo frame, a marcação anterior é substituída pela nova.

Cada frame mantém sua própria marcação.

---

## Exportação dos resultados

Os frames processados são exportados automaticamente para uma pasta com nome baseado na data e hora do experimento:

```text
Experimento de AAAA-MM-DD HH-MM
```

Os arquivos seguem o índice original de cada frame no vídeo:

```text
Frame_XXXX.jpg
```

por exemplo: `Frame_0120.jpg`, `Frame_0121.jpg`, `Frame_0122.jpg`...

Após marcar pontos manualmente nos frames, o usuário pode clicar em:

```text
Exportar resultados
```

para atualizar os arquivos da pasta com as marcações feitas.

---

## Requisitos

O programa foi desenvolvido em Python e utiliza as seguintes bibliotecas:

```text
opencv-python
pillow
tkinter
```

Também utiliza bibliotecas padrão do Python:

```text
os
math
datetime
```

---

## Instalação

Clone o repositório:

```bash
git clone https://github.com/flavioescunha/cinematica-lab.git
```

Entre na pasta do projeto:

```bash
cd cinematica-lab
```

Instale as dependências necessárias:

```bash
pip install opencv-python pillow
```

> Observação: o `tkinter` normalmente já acompanha a instalação padrão do Python em sistemas Windows. Em algumas distribuições Linux, pode ser necessário instalá-lo separadamente.

---

## Como executar

### Opção 1 — Execução automática com verificação de dependências (recomendado para laboratórios escolares)

Execute o script auxiliar `verificar_e_rodar.py`:

```bash
python verificar_e_rodar.py
```

Ele lista os arquivos `.py` da pasta, permite escolher qual versão executar (por exemplo, `cinematica_lab_3.py`), analisa os `imports` automaticamente, instala via `pip` eventuais bibliotecas ausentes (`opencv-python`, `Pillow` etc.) e inicia o programa em seguida.

### Opção 2 — Execução direta

Com as dependências já instaladas, execute diretamente o arquivo Python principal:

```bash
python cinematica_lab_3.py
```

Caso o nome do arquivo seja diferente, use o nome correspondente ao arquivo `.py` incluído no repositório.

---

## Fluxo básico de uso

1. Clique em **Selecionar vídeo**.
2. Use o controle deslizante ou as setas para navegar pelos frames.
3. Defina o **frame central** clicando em **`📍 Atual`** (campo somente leitura).
4. Defina a quantidade de frames antes/depois.
5. Marque os dois pontos da escala espacial com **`🎯`**.
6. Informe a distância real conhecida (em `cm`; aceita `,` ou `.`).
7. Informe os parâmetros de paralaxe `D` e `d` (em `cm`, com `D > 0` e `0 <= d < D`).
8. Defina a **origem** (`O`) do sistema cartesiano com **`🎯`**.
9. Defina um ponto na direção e sentido positivo do **Eixo X (+)** com **`🎯`**.
10. Defina o frame de `t0` com **`📍 Atual`** e informe seu tempo real em segundos.
11. Defina o frame de `tf` com **`📍 Atual`** e informe seu tempo real em segundos.
12. Clique em **Processar frames** (todos os campos precisam estar preenchidos).
13. Se desejar, ajuste a **Densidade grade (cm)** usando os botões **`-`** e **`+`**.
14. Navegue pelos frames processados com as setas.
15. Clique no objeto em cada frame para registrar `(t, x, y)`.
16. Clique em **Exportar resultados** para atualizar os arquivos com as marcações.

---

## Organização esperada dos arquivos

Um exemplo simples de organização do repositório:

```text
cinematica-lab/
│
├── cinematica_lab.py
├── cinematica_lab_2.py
├── cinematica_lab_3.py
├── verificar_e_rodar.py
├── Analise_Cinematica_PingPong_e_Gude.xlsx
├── dados_brutos_81_posicoes.csv
├── analise_ensaios_bancada.py
├── Experimento de Lançamento Vertical ou Queda Livre - CADERNO.pdf
├── resumo_pedidos_ia.md
├── pedidos_literais_ia.md
├── LICENSE
└── README.md
```

- Os arquivos `cinematica_lab.py` (`v1`, `01/04/2026`) e `cinematica_lab_2.py` (`v2`) são mantidos no repositório para registro histórico da evolução do aplicativo; a versão principal recomendada para uso em sala de aula é `cinematica_lab_3.py` (`v3`).
- O arquivo [`verificar_e_rodar.py`](verificar_e_rodar.py) verifica automaticamente os `imports` do script selecionado, instala dependências ausentes via `pip` e executa o aplicativo (útil em laboratórios escolares onde executáveis `.exe` são bloqueados).
- Os arquivos [`Analise_Cinematica_PingPong_e_Gude.xlsx`](Analise_Cinematica_PingPong_e_Gude.xlsx) e [`analise_ensaios_bancada.py`](analise_ensaios_bancada.py) contêm, respectivamente, as **81 posições brutas** dos dois ensaios em bancada (`41` da bolinha de gude + `40` da bolinha de ping-pong) e o script Python reproduzível que recalcula todos os ajustes ($y \times t$ e $v \times t_{\text{médio}}$), o protocolo do caderno ($21$ quadros), os parâmetros de calibração ($D$, $d$, $S$) e a propagação de incertezas apresentados no artigo (`python analise_ensaios_bancada.py`).
- O arquivo [`Experimento de Lançamento Vertical ou Queda Livre - CADERNO.pdf`](Experimento%20de%20Lan%C3%A7amento%20Vertical%20ou%20Queda%20Livre%20-%20CADERNO.pdf) contém o roteiro experimental de referência alinhado ao fluxo de uso do programa.
- Os arquivos [`resumo_pedidos_ia.md`](resumo_pedidos_ia.md) e [`pedidos_literais_ia.md`](pedidos_literais_ia.md) documentam, para fins de relato metodológico e artigo científico, o histórico completo de pedidos feitos às IAs generativas (**Google Gemini**, **Microsoft 365 Copilot** e **Antigravity**) durante o desenvolvimento do aplicativo, incluindo análise de possíveis erros e versões dos modelos utilizadas.

Após a execução, o programa criará automaticamente pastas de saída como:

```text
Experimento de 2026-04-22 15-30/
```

contendo os frames exportados.

---

## Possíveis aplicações didáticas

O Cinemática Lab pode ser usado para:

- estudar posição em função do tempo;
- construir tabelas de dados experimentais;
- analisar gráficos de movimento;
- estimar velocidade e aceleração;
- comparar dados reais com modelos teóricos;
- discutir erros experimentais;
- investigar efeitos de paralaxe;
- introduzir análise de vídeo em aulas de Física.

---

## Limitações

Apesar de útil para fins didáticos, o programa possui algumas limitações:

- a precisão depende da qualidade do vídeo;
- erros de paralaxe podem não ser totalmente eliminados em geometrias complexas;
- a correção atual usa um fator geométrico simplificado;
- a marcação do objeto é manual;
- movimentos fora do plano de análise podem gerar erros;
- vídeos com baixa resolução ou muito borrados dificultam a seleção dos pontos.

---

## Sugestões para melhores resultados

Para obter melhores medidas:

- mantenha a câmera fixa;
- filme o mais perpendicular possível ao plano do movimento;
- use boa iluminação;
- deixe a escala de referência visível;
- evite aproximar demais a câmera;
- use um cronômetro visível quando possível;
- marque pontos sempre no mesmo referencial do objeto;
- faça testes com diferentes distâncias para avaliar paralaxe.

---

## Tecnologias utilizadas

- Python
- OpenCV
- Tkinter
- Pillow

---

## Status do projeto

Projeto em desenvolvimento ativo.

Funcionalidades já implementadas:

- importação de vídeo;
- navegação por frames (setas e controle deslizante);
- painel lateral de configuração rolável;
- campos de frame somente leitura (`📍 Atual`) e validação de campos em branco;
- calibração espacial (aceita `,` ou `.`);
- calibração temporal por dois frames de referência (`t0` e `tf`);
- correção de paralaxe `(D - d) / D`;
- sistema cartesiano rotacionado (`Origem` + `Eixo X (+)`) e grade azul inclinada;
- ajuste dinâmico da densidade da grade (`-` e `+`);
- lupa de precisão;
- marcação manual de pontos `(t, x, y)`;
- exportação automática e atualização manual dos frames processados.

Possíveis melhorias futuras:

- exportação automática de CSV com dados `(t, x, y)`;
- cálculo automático de velocidade e aceleração;
- geração de gráficos;
- rastreamento automático do objeto;
- salvamento e carregamento de configurações do experimento;
- correção por homografia;
- suporte a múltiplos objetos.

---

## Autor

Desenvolvido por:

```text
Flávio E. S. da Cunha
```

Contato:

```text
flavioescunha@gmail.com
```

---

## Licença

Este projeto está licenciado sob a **Licença MIT** — consulte o arquivo [LICENSE](LICENSE) para mais detalhes.
