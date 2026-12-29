# Pedidos Literais à IA Generativa, Análise de Possíveis Erros e Modelos Utilizados — *Cinemática Lab*

Este documento complementa [resumo_pedidos_ia.md](resumo_pedidos_ia.md) reunindo, em ordem cronológica completa (abril a agosto de 2026):
1. Todos os **pedidos literais** (*ipsis litteris*, preservando grafia e pontuação originais; endereços de e-mail, caminhos absolutos da máquina local, URLs privadas e identificadores internos de sessão foram sanitizados para publicação) recuperados das **três plataformas utilizadas** ao longo do desenvolvimento: **Google Gemini Web** (Fase 1), **Microsoft 365 Copilot Chat** (Fase 2) e **Antigravity** (Fase 3);
2. Uma análise dos **possíveis erros e limitações** identificados (tanto na formulação dos pedidos e modelagem física quanto nas implementações e respostas das IAs);
3. As **plataformas e versões de modelo utilizadas** em cada fase, distinguindo o que está **comprovado em metadados/logs** do que é **inferido pela data**.

---

## 1. Fase 1 — Gênese do aplicativo (`v1`: Expo/Android → Python/OpenCV `cinematica_lab.py`)

**Plataforma:** Google Gemini Web (conta institucional)  
**Conversa principal:** *CINEMÁTICA LAB*  
**Data identificada nos próprios prompts:** `01/04/2026` (carimbos de ditado `01/04/2026, 19:21–19:22` no Turno 17 e `Data: 01/04/2026` no código do Turno 24).  
**Total de turnos:** 29 pedidos do usuário (Turnos 0 a 28).

### 1.1. Tentativa inicial em Android / Expo (Turnos 0 a 8)

**Turno 0:**
```text
Faço um experimento com meus alunos em que lançamos um objeto pra cima, filmamos o vértice da parábola em camera lenta e pegamos 8 pontos ao redor dele pra fazer gráfico de posição por tempo e depois de velocidade por tempo. Faça um aplicativo para android que o aluno selecione o vídeo; o aplicativo permite que o aluno selecione o frame desejado por meio de pressionamento contínuos de botões e então o aplicativo fornece os 5 frames anteriores e 5 posteriores, com uma grade sobreposta graduada (que o aluno vai comparar com a fita métrica ao fundo durante a gravação para obter a escala), numa lista de fotos que o aluno pode dar zoom pra ler a altura. Será que podemos fazer os textes usando Expo? Já tenho em meu celular e já usei pra outro app.
```

**Turno 1:**
```text
Vamos por partes. Primeiro vamos iniciar o app, pra eu testar em meu celular, e depois vou produzir um apk pra instalar nos smartphones da escola. Vamos começar fazendo o app pra selecionar o vídeo e os controles pra avançar ou retroceder conforme mantenho o botão pressionado.
```

**Turno 2** *(com captura de tela anexada)*:
```text
Não encontrei app.js, apenas app.json
```

**Turno 3** *(com captura de tela anexada)*:
```text
Só apareceu essa imagem e uma outra "Welcome!"
```

**Turno 4:**
```text
Carregou o vídeo, mas ele só fica em 0,132 s. Acho que esse é tamanho do vídeo, pq ele é bem curto mesmo
```

**Turno 5:**
```text
O vídeo já está em câmera lenta e ao fundo aparece um cronômetro, então o aluno não precisa quantos frames por segundo. Não precisa mostrar o tempo, mas sim o número do frame. Os botões devem funcionar assim: ao clicar no botão da direita, o vídeo avança 1 frame pra frente. Ao segurar o botão da direita, o vídeo começa avançando 1 frame de cada vez, mas depois 5, 10, 15 etc. pra ir ficando mais rápido.
```

**Turno 6:**
```text
As vezes eu aperto o botão mas não acontece nada, só vai quando segura. Mas só às vezes, às vezes funciona...
```

**Turno 7:**
```text
Não tem alguma função que trabalhe diretamente com os frames do vídeo? Ou será que primeiro não podemos converter? A informação de quantos frames não tem no vídeo para podermos separar, sem saber a quantos frames/s o vídeo foi feito?
```

**Turno 8:**
```text
Será que é melhor fazer em c++, rodar no computador, e obter o apk via github?
```

---

### 1.2. Pivô para Python/OpenCV/Tkinter no computador e empacotamento `.exe` (Turnos 9 a 18)

**Turno 9:**
```text
Bom, vamos fazer o seguinte: esqueça o android. Vou fazer um aplicativo pro computador, os alunos conectarão o celular ao computador e pegarão o vídeo dele. Então vamos usar python, o que acha? 1. importar arquivo, 2. localizar frame de altura máxima, 3. indicar dois pontos na fita métrica e entrar com a distância entre eles (em cm) para o programa calcular a escala; 3. o aplicativo mostra 11 frames, sendo 5 antes do frame indicado, 5 depois, e o da altura máxima. Em cada frame o programa desenha linha horizontais distancia de 1 em 1 cm. Dá?
```

**Turno 10:**
```text
Interface gráfica, sim. O aluno está mais acostumado e é mais intuitivo.
```

**Turno 11:**
```text
Faça uma interface gráfica pro aluno clicar num botão pra escolher o vídeo, que aparece num quadro do programa. Em vez de A e D use as setas pra avançar e tal. Depois vou transformar num .exe que não vai precisar do terminal.
```

**Turno 12:**
```text
Faça que o tamanho do quadro do vídeo aumente com o tamanho da janela.
```

**Turno 13:**
```text
Vamos pegar 20 frames antes e 20 depois. Coloque uma caixa de texto pra configura isso caso o usuário queira, mas deixe 20 como default.
```

**Turno 14:**
```text
Pra gerar o .exe posso esse script? Ele recebe o nome do .py via sys? Se não, coloque pf., e quando a pessoa não colocar o nome emita um aviso que deve colocar e um exemplo.
[código completo de gerar_exe.py colado pelo usuário]
```

**Turno 15:**
```text
Está dizendo que:

==================================================
 INICIANDO GERAÇÃO DE EXECUTÁVEL: cinematica_lab.py
==================================================
[cinematica_lab] Limpando arquivos de compilações anteriores...

Executando o PyInstaller. Isso pode levar alguns minutos...

[ERRO] O PyInstaller não foi encontrado.
Certifique-se de que o ambiente virtual está ativado e o pyinstaller está instalado.
PS <pasta-do-projeto>\Frames do Vídeo>

Mas rodei o pip install pyinstaller
```

**Turno 16:**
```text
Ultimo ajuste: a cada vez que o usuário seguir os passoas, salve os frames em pastas diferentes: Experimento de YYYY-MM-DD HH-mm
```

**Turno 17:**
```text
Agora vou elaborar um vídeo explicando como operar o programa. Pra isso vou gravar um vídeo narrando mais ou menos o seguinte, que ditei, e preciso que você melhore para uma fala espontânea e atrativa. Vou colocar o texto no teleprompter no celular pra me filmar.


 Eu fiz um programa para ajudar no laboratório de cinemática. O objetivo aqui é filmar um lançamento vertical em câmera lenta, com uma fita métrica e um cronômetro ao fundo, e então obter, para cada frame do vídeo em câmera lenta, as posições e os tempos. Com essas posições e tempos, podemos obter o gráfico da posição pelo tempo para ver que é uma parábola. Podemos calcular as velocidades de um frame para o outro para ver que a velocidade vai diminuindo com o tempo, na taxa da aceleração da gravidade. Vou mostrar para vocês como operar o programa.


01/04/2026, 19:22
01/04/2026, 19:22
 Depois que você gravar o vídeo do objeto subindo e descendo em um lançamento vertical, como nesse exemplo aqui, você abre o programa Cinematica Lab. O programa então vai pedir que você encontre o vértice, o pico do movimento, do lançamento vertical. Então, você aperta ENTER. Agora, o programa está pedindo que você clique em dois pontos da fita métrica ao fundo, para que ele possa fazer a escala. Está aqui. Aperta ENTER. Digo que essa distância entre esses dois pontos é essa quantidade de centímetros.

 E então, o programa gera uma pasta com todos os frames, com 20 frames antes e 20 frames depois do vértice do lançamento vertical. A partir daqui, você pode obter o tempo e a posição para cada frame, e aí é só fazer as contas até mais.
01/04/2026, 19:21
```

**Turno 18:**
```text
Coloque um 'Sobre' no programa, pra indicar minha pessoa como desenvolvedor: Flávio E. S. da Cunha, 01/04/2026, [e-mail omitido]
```

---

### 1.3. Produção do vídeo didático para YouTube (Turnos 19 a 23)

**Turno 19** *(com 2 imagens anexadas)*:
```text
Faça a capa do meu vídeo usando essas imagens. A aula é '10.5 - Filmando Lançamento Vertical', para o Youtube, bem atrativa.
```

**Turno 20:**
```text
Mantenha a imagem toda, exceto 'NO SEU APP EXPO'.
```

**Turno 21:**
```text
Eu filmei com o celular vertical, agora preciso colocar uma imagem nas laterais, um fundo inerte, escuro, mas com alguma cor... O que posso colocar?
```

**Turno 22:**
```text
Faça a opção 1 pra mim, 1920 x 1080
```

**Turno 23:**
```text
Elabore o título do vídeo para o youtube com hashtags chamativas, e também o texto descritivo.
```

---

### 1.4. Visualização dos frames na própria tela, `.bat` e publicação no GitHub (Turnos 24 a 28)

**Turno 24:**
```text
Vamos alterar o aplicativo: em vez de o aluno ter que ir na pasta criada com as imagens dos frames, vamos mostrar os frames na própria tela, com navegação usando as setas do teclado.

Veja como está o programa:
[código completo de cinematica_lab.py colado pelo usuário — 213 linhas, com classe LaboratorioApp e Data: 01/04/2026]
```

**Turno 25:**
```text
Quando fui fazer o exe deu esse erro:

raceback (most recent call last):
  File "<usuario>\AppData\Roaming\Python\Python313\site-packages\PyInstaller\building\utils.py", line 394, in _make_clean_directory
    os.remove(path)
    ~~~~~~~~~^^^^^^
PermissionError: [WinError 5] Acesso negado: '<pasta-do-projeto>\\Frames do Vídeo\\dist\\cinematica_lab'
[...]
PermissionError: [WinError 5] Acesso negado: '<pasta-do-projeto>\\Frames do Vídeo\\dist\\cinematica_lab\\_internal\\cv2\\data'

[ERRO] Ocorreu um problema ao gerar o executável.
Detalhes técnicos: Command '['<python>\\python.exe', '-m', 'PyInstaller', '--noconsole', '--onedir', 'cinematica_lab.py']' returned non-zero exit status 1.
```

**Turno 26:**
```text
Olha, coloque esse gerar_exe.py num bat, e pergunte se pode deletar as pastas já existentes da compilação.
[código completo de gerar_exe.py com sys.executable -m PyInstaller --noconsole --onedir colado pelo usuário]
```

**Turno 27:**
```text
Como faço pra colocar o executável na minha conta do GitHub para meus alunos baixarem?
```

**Turno 28** *(com captura de tela do GitHub anexada)*:
```text
Onde crio 'a new realease' aqui?
```

---

### 1.5. Conversas preparatórias e auxiliares (Gemini Web — conta institucional)

1. ***Taxa de Tela vs. Análise de Vídeo***:
   * **Turno 0:**
     ```text
     Como saber a taxa de atualização da tela de um celular, digo, a tela do cronômetro? Pra fazer um experimento em que filmaremos um celular com cronômetro pra medir a velocidade de um objeto
     ```
   * **Turno 1:**
     ```text
     Xiomi em camera lenta, qual é a fps
     ```

2. ***Vídeo de Cronômetro para Física***:
   * **Turno 0:**
     ```text
     Consegue fazer um vídeo com um cronômetro de 0 a 2s com precisão de centésimos de s? Pra eu colocar em um vídeo de um experimento de Física para o Ensino Médio, precisamos olhar o tempo de posições do vídeo. Tvz usando Manin? O vídeo deve uma fração do vídeo todo, 1920 x 1080... Algo tipo o que se vê na imagem.
     ```

3. ***Instalar OpenCV para cv2***:
   * **Turno 0:**
     ```text
     Que biblioteca python instalar para ter o módulo cv2
     ```
   * **Turno 1:**
     ```text
     E PIL?
     ```

4. ***Melhorando a capa do vídeo*** (duas conversas, vídeo da Aula 10.5):
   * **Conversa 1:**
     ```text
     A imagem do meu rosto que peguei do vídeo ficou meio estranha pra capa do meu vídeo sobre lançamento vertical. Veja minha foto atual sorrindo e melhore a capa do meu, mantendo o estilo artístico.
     ```
   * **Conversa 2:**
     ```text
     A imagem do meu rosto que peguei do vídeo ficou meio estranha pra capa do meu vídeo sobre lançamento vertical. Veja minha foto atual sorrindo e melhore a capa do meu, mantendo o estilo artístico. Diminua a sombra dos olhos e a barba por fazer.
     ```

5. ***Análise de Atrito Aerodinâmico com Python***:
   * Contém a transcrição do vídeo em que o docente demonstra o **`Cinemática Lab 2`** (publicado no GitHub) e pede título, descrição, tags e capa para o YouTube. Nessa narração, o docente registra duas limitações práticas da `v2`: (a) o termo *"pico"* herdado da `v1` mesmo ao analisar queda livre; e (b) a caixa de entrada da distância conhecida abrir atrás da janela principal no final do fluxo, exigindo `Alt+Tab` (*"tem uma falha do meu programa, eu devia pedir isso antes e essa telinha desaparece, aí você tem que voltar para ela usando o ALT TAB"*).

---

## 2. Fase 2 — Evolução `v2` e `v3` base (`22/04/2026` a `25/06/2026`)

**Plataforma:** Microsoft 365 Copilot — *Copilot Chat (Básico)*  
**Seletor de modelo exibido:** `Automático` (com etapas de raciocínio indicadas por *"Fundamentado para X s"*).  
**Conversa principal:** *CINEMATICA-LAB* (**26 pedidos do usuário**, de `22/04/2026` a `25/06/2026`).

### 2.1. Evolução para `cinematica_lab_2.py` — grade 2D, cronômetro, marcação `(t, x, y)`, calibração temporal e lupa (Turnos 1 a 10)

**Turno 1 (`22/04/2026`):**
```text
O aplicativo que vou enviar a seguir, em python, serve para separar frames de vídeo de um objeto lançado para cima gravado em câmera lenta com um cronômetro à vista: o usuário seleciona o frame do pico, pontua duas posições com distância conhecida, o programa exporta 10 frames antes e 10 frames depois do pico, adicionando também linhas azuis sobre as imagens. Analise o código e depois vou fazer minhas solicitações.
[código completo da v1 colado pelo usuário]
```

**Turno 2:**
```text
Desculpe, vamos começar de novo. Solicitações: 
1. As linhas azuis precisam se mais finas, a metade da espessura. 
2. Os 2 pontos marcados pelo usuário podem estar em qualquer direção, horizontal ou vertical. Então tem que aplicar pitágoras pra descobrir a escala.
3. Coloque linhas azuis na horizontal e na vertical, obtendo um quadriculado. 
4. Peça uma origem do sistema cartesiano ao usuário, e também a orientação. Isso pode ser feito com 2 pontos: 1 na origem, e outro em um ponto com x e y positivos quaisquer.
5. Insira o ponto da origem nas imagensm, os eixos em linhas pretas, e numere de 5 em 5 unidades (linhas azuis).
```

**Turno 3:**
```text
Tem um erro nessa parte:        # ---------------------------
        # Sistema cartesiano
        # ---------------------------
        origem = self.pontos_sistema[0]
        ponto_q1 = self.pontos_sistema[1]

        if ponto_q1[0] == origem[0] or ponto_q1[1] == origemmessagebox.showerror(
                "Erro",
                "O ponto do primeiro quadrante não pode estar alinhado horizontalmente ou verticalmente com a origem."
            )
            return

        sinal_x = 1 if ponto_q1[0] > origem[0] else -1
        sinal_y = 1 if ponto_q1[1] > origem[1] else -1
```

**Turno 4:**
```text
Certo, podemos agora colocar, no canto inferior esquerdo da imagem, um cronômetro em segundos, p. ex., 0,06... 0,13 ... pra cada frame? Considerando que o vídeo está em tempo real? Precisaria de outras informações do vídeo? E mais uma coisa: coloque um label no rodapé do programa indicar a posição do mouse, nas coordenadas e eixos definidos na imagem.
```

**Turno 5:**
```text
A seguir o código como está. Me passe o código com as alterações.
[código de 506 linhas colado pelo usuário]
```

**Turno 6:**
```text
Me fale a alteração que devo fazer DIFF pra colocar um risquinho preto nos valores numerados dos eixos.
```

**Turno 7:**
```text
Agora preciso que você implemente uma função ao fim das etapas, quando os frames já estão extraídos e com o quadriculado azul e eixos: preciso que seja estsampado o ponto em que o usuário clicar no frame, o ponto (bolinha branca) e coordenadas (t,x,y), com letras brancas contornadas de preto, pouco abaixo do ponto. Se o usuário clicar de novo, o ponto anterior é removido e estampado o novo ponto. Os pontos ficam gravados pra cada frame, e o usuário pode exportar de novo a pasta com os frames (mesmo diretório anterior, com o nome padrão dado pelo tempo etc.). 
O código está como se segue, me dê o código completo.
[código de 654 linhas colado pelo usuário]
```

**Turno 8:**
```text
No código acima, nada mais foi alterado? Compare com o código anterior:
[código de 781 linhas colado pelo usuário]
Me dê apenas o diff para implementar:Depois de:

escolher o pico,
calibrar a escala espacial,
definir a origem e a orientação dos eixos,

o programa agora faz mais duas etapas:
Etapa de tempo


o usuário usa as setas para escolher o frame de t0 e aperta ENTER;
em seguida informa o tempo real mostrado nesse frame (em segundos);


o usuário usa as setas para escolher o frame de tf e aperta ENTER;
em seguida informa o tempo real mostrado nesse frame (em segundos).


A partir disso, o programa calcula:
Δt_por_frame = (tf - t0) / (frame_f - frame_0)
e passa a usar essa escala temporal calibrada, em vez do FPS do arquivo.Deixe as linhas azuis ainda mais finas (coloque uma variável logo no início pra eu alterar a gosto).
```

**Turno 9:**
```text
Coloque uma ampliação 3x (coloque essa ampliação em variável no começo do programa) dos arredores do mouse em um quadrinho no canto superior esquerdo do frame na parte final, em que se coloca as coordenados em pontos clicados do frame. E também na seleção dos dois pontos com distâncias conhecidas.
[código de 842 linhas colado pelo usuário]
```

**Turno 10:**
```text
Como eu marco o tempo com 3 casas decimais?
```

---

### 2.2. Refatoração para `cinematica_lab_3.py` — painel lateral, slider, paralaxe, README e rolagem (Turnos 11 a 26)

**Turno 11** *(geração interrompida pelo usuário)* e **Turno 12** *(mesmo pedido reenviado)*:
```text
O programa tem uma sequência de ações a partir da importação do vídeo. Quero alterar essa lógica pra um painel de controle à esquerda da tela com todas as variáveis configuráveis: a seleção do frame central, os pontos com distância conhecida (um botão para cada ponto com mãozinha apontando para, quando clicado, permita alterar cada ponto), o mesmo para os outros pontos (origem, quadrante 1), os frames com tempos e os respectivos tempos, a distância conhecida. Quero também um controle deslizante para navegar os frames mais rapidamente. Daí um botão na parte de baixo do painel inicia o processamento e o resto fica igual (o painel é então bloqueado, a navegação e seleção dos pontos com t, x, y como antes).
[código completo colado pelo usuário]
```

**Turno 13:**
```text
Parece ter um erro aqui:
[método processar_analise colado pelo usuário contendo a linha corrompida origemmessagebox.showerror(]
```

**Turno 14:**
```text
Erro:


Exception in Tkinter callback
Traceback (most recent call last):
  File "<python>\Lib\tkinter\__init__.py", line 2074, in __call__
    return self.func(*args)
           ~~~~~~~~~^^^^^^^
  File "<pasta-do-projeto>\cinematica_lab_3.py", line 1111, in processar_analise
    if ponto_q1[0] == origem[0] or ponto_q1[1] == origemmessagebox.showerror(




Código atual:
[código de cinematica_lab_3.py colado pelo usuário]
```

**Turno 15:**
```text
Preciso acrescentar o ajuste de paralaxe da câmera: ela está a uma distância D da gradação (fita métrica colada na parede, p. ex.), e o objeto está a d da mesma gradação. Por semelhança de triângulo, as distâncias na linha do movimento do movimento do objeto devem ser multiplicadas por (D-d)/d. O painel deve ter também essas entradas.
[código de cinematica_lab_3.py colado pelo usuário]
```

**Turno 16:**
```text
O grid não parece estar corrigido pelo fator de paralaxe.
[código de cinematica_lab_3.py colado pelo usuário]
```

**Turno 17** *(reenviado com código colado)*:
```text
O grid não parece estar corrigido pelo fator de paralaxe.
[código de cinematica_lab_3.py colado pelo usuário]
```

**Turno 18:**
```text
Veja se agora está correto:
[código de cinematica_lab_3.py colado pelo usuário]
```

**Turno 19:**
```text
Elabore a descrição da new release para o git hub
```

**Turno 20:**
```text
Elabore o README tb, para o Github. Eu coloquei o arquivop py tb.
```

**Turno 21:**
```text
Envie o README novamente, em um arquivo TXT.
```

**Turno 22 (`19/06/2026`):**
```text
É possível fazer o próprio programa checar a instalação das bibliotecas python e instalá-las se não tiver todas?
```

**Turno 23:**
```text
Dependendo da configuração do monitor, alguns controles ficam invisíveis. Tem como colocar os controles em um frame rolável?
[código de cinematica_lab_3.py colado pelo usuário]
```

**Turno 24:**
```text
Veja se está correto:
[código de cinematica_lab_3.py colado pelo usuário]
```

**Turno 25:**
```text
Há uma inversão conceitual na grade e na marcação dos pontos depois do processamento: eu quero que a grade e os pontos sejam em relação ao movimento do objeto, que se dá entre a câmera e a fita métrica na parede. D é a distância da câmara à fita métrica, e d é a distância entre o objeto e a fita métrica. Eu quero a escala na linha do movimento do objeto. Por exemplo: na escala da marcação no painel, o objeto se move 30 cm. Mas se D= 50 e d = 10, então o objeto se moveu na verdade 30 * (D-d)/D, que será menor que 30. Veja se o programa está assim.
[código de cinematica_lab_3.py colado pelo usuário]
```

**Turno 26 (`25/06/2026`):**
```text
Elabore a descrição da nova versão para o github, título.
```

---

### 2.3. Conversas auxiliares no Microsoft Copilot

1. **Criação de `verificar_e_rodar.py` (*Elabore um script em python que verifique as bibli...*):**
   ```text
   Elabore um script em python que verifique as bibliotecas necessárias para um arquivo .py e instale-as se não tiver instalado no sistema, e rode o programa. O programa estará na mesma pasta do script. Se tiver mais de 1 .py o script deverá listar e perguntar qual verificar e rodar.
   ```
   *(O Copilot gerou `verificar_e_rodar.py` usando `ast` para extrair `imports`, ignorar a biblioteca padrão, mapear `PIL -> Pillow` e `cv2 -> opencv-python`, instalar via `pip` e executar o script escolhido.)*

2. **Diagnóstico físico do erro de paralaxe (`18/06/2026`, *Eu filmei o momento final da queda de um objeto em...*):**
   * Conversa de 3 turnos analisando a filmagem em câmera lenta dos últimos 30 cm da queda de um cone (10 cm / 50 g), na qual o docente obteve velocidade aparente de ~900 cm/s contra ~630 cm/s esperados, diagnosticando quantização do cronômetro e erro de paralaxe (câmera a menos de 30 cm da parede com objeto a 15 ± 5 cm da fita métrica) — motivação empírica direta da revisão da fórmula de paralaxe `(D - d)/D` na `v3`.

---

## 3. Fase 3 — Refinamentos em sala de aula (`v3` final: `10/07` e `12/08/2026`)

### 3.1. Pedidos literais registrados no Antigravity (projeto *Cinemática Lab*)

#### Conversa 1 — *Otimização De Interface Cinematica*
* **Data:** 10/07/2026
* **Modelo registrado no log:** `Gemini 3.1 Pro (Low)`

**Pedido 1 (`2026-07-10 16:25:54 -03:00`):**
```text
Analise o programa cinematica_lab_3.py. 
1. Faça com que os campos de entrada de distância conhecida e tempo aceite tanto ',' quanto '.'. 
2. Bloqueie a edição direta dos campos de número de frame ( o usuário deve clicar no botão de mãozinha pra selecionar o frame atual).
3. Ao clicar pra prcessar vídeo verifique se tem campo em branco, informe e anule a ação.
```

**Pedido 2 (`2026-07-10 16:28:04 -03:00`):**
```text
Altere o ícone da mãozinha para um maior e mais inteligível.
```

---

#### Conversa 2 — *Ajuste de Eixo Cinemática*
* **Data:** 12/08/2026
* **Modelo registrado no log:** `Gemini 3.1 Pro (High)`

**Pedido 3 (`2026-08-12 15:18:48 -03:00`):**
```text
No cinematica lab 3, implemente a tomada de outro ponto após a origem: a direção do eixo x, pois a câmera pode estar torta; então todas as medidas dos pontos deverão ser fornecidas em relação a esse sistema de eixos (oblíquo em relação à tela).
```

---

#### Conversa 3 — *Habilitar Rolagem Lateral Responsiva*
* **Data:** 12/08/2026
* **Modelo registrado no log:** `Gemini 3.1 Pro (High)`

**Pedido 4 (`2026-08-12 15:25:56 -03:00`):**
```text
Faça com o que o frame lateral de tomada de informações seja 'rolável'. Parece que não aparece a barra vertical de rolagem para telas pequenas.
```

---

#### Conversa 4 — *Ajuste De Densidade Grid*
* **Data:** 12/08/2026
* **Modelo registrado no log:** `Gemini 3.1 Pro (High)`

**Pedido 5 (`2026-08-12 15:33:26 -03:00`):**
```text
No cinematica_lab_3.py, implemente um botão + e um botão - que se habilita após processar frames (os botões estarão abaixo de 'Processar frames'), para alterar a densidade do grid azul para múltiplos de 2, 3, 4, 5 cm etc..
```

---

### 3.2. Pedidos literais complementares no Gemini Web (conta pessoal)

1. ***Samsung M15 Câmera Lenta: Velocidade*** (~março–abril/2026):
   ```text
   Pesquise: qual é a velocidade de gravação do vídeo em câmera lenta do smartphone M15 da Samsung?
   ```

2. ***Ajustando Cinemática e Distância*** (manhã de `12/08/2026`, lembretes por voz antes das 3 sessões da tarde no Antigravity):
   ```text
   Me lembro já tarde de fazer duas correções de cinemática lá, que são o eixo inclinado e o cálculo da distância, nesse caso. E também tem, peraí, peraí que tem mais uma.
   ```
   ```text
   Me lembre hoje à tarde de fazer duas correções no programa Cinemática Larga. O eixo inclinado e a rolagem do frame de dados.
   ```

---

## 4. Possíveis erros e limitações identificados

Com o histórico agora **100% reconstruído nas três fases** (Gemini Web → Microsoft Copilot → Antigravity), é possível documentar com precisão os erros cometidos tanto pelo **usuário (engenharia de prompt e modelagem)** quanto pelas **IAs copiloto**.

### 4.1. Possíveis erros ou ambiguidades nos pedidos e escolhas de projeto (lado do usuário)

1. **Escolha inicial de plataforma incompatível com o requisito central (Fase 1, Turnos 0–8):**
   * O projeto iniciou em Android via **Expo / React Native** sem verificar antes se o ecossistema suportava leitura de FPS e busca exata frame a frame, consumindo 9 turnos até o pivô para Python/OpenCV no desktop.
2. **Empacotamento em pasta sincronizada pelo OneDrive e chamada direta `"pyinstaller"` (Fase 1, Turnos 14–15 e 25):**
   * O script `gerar_exe.py` invocava `"pyinstaller"` sem `sys.executable -m PyInstaller` e compilava dentro do OneDrive, gerando `FileNotFoundError` e `PermissionError: [WinError 5]`.
3. **Erro na fórmula de paralaxe fornecida no prompt (Fase 2, Turno 15 → corrigido no Turno 25):**
   * Ao solicitar o ajuste de paralaxe no Turno 15, o docente escreveu `(D-d)/d` em vez de `(D-d)/D`. Como consequência (por exemplo, para `D = 50` e `d = 10`), o fator resultava em `4,0` em vez de `0,8`, distorcendo a escala até ser detectado e corrigido pelo próprio docente no Turno 25.
4. **Colagem manual de grandes blocos de código e entidades HTML/erros de indentação (Fase 2, Turnos 14–25):**
   * O fluxo de copiar e colar arquivos de 1.200 a 1.700 linhas no chat web do Copilot introduziu quebras de indentação, colisão de variáveis (`self.frame_controles`), métodos duplicados e até entidades HTML (`&lt;`/`&gt;`) em bindings do Tkinter.
5. **Pedido redundante de separador decimal e falta de exceção para paralaxe opcional (Fase 3, Pedido 1):**
   * Solicitou suporte a `,` e `.` quando `.replace(",", ".")` já existia no código, e pediu validação de campos vazios sem indicar que `D`/`d` poderiam ser opcionais.
6. **Subespecificação da orientação de `Y+` no sistema oblíquo e imprecisão terminológica na grade (Fase 3, Pedidos 3 e 5):**
   * Não especificou o comportamento de `Y+` quando `X+` aponta à esquerda, e chamou o espaçamento em cm de *"densidade do grid"* com botões `+`/`-`, gerando inversão semântica na interface.
7. **Ausência de pedidos explícitos de testes automatizados:**
   * Em nenhuma fase foi solicitado às IAs que executassem testes unitários ou validação numérica das transformações geométricas.

---

### 4.2. Possíveis erros e falhas técnicas das IAs copiloto (lado dos modelos)

#### Fase 1 — Google Gemini Web (`v1`, `01/04/2026`)
1. **Desatualização de template no Expo (Turno 1 → 2):** instruiu editar `App.js` em projetos criados com Expo Router (`app/(tabs)/index.tsx`).
2. **Bug de *stale state* e diagnóstico tardio da limitação do Expo (Turnos 5–7):** gerou botões com falha em cliques rápidos e só admitiu no Turno 7 que `expo-av` não permite busca nativa por frame.
3. **Calibração puramente vertical na `v1` (Turno 9/24):** usava apenas `abs(y1 - y2)`, desconsiderando inclinação da fita métrica.
4. **Alucinação de contexto na capa do YouTube (Turno 19 → 20):** inseriu o texto **`"NO SEU APP EXPO"`** na imagem mesmo após o abandono do Expo.
5. **Recusas por modo/assinatura no meio do fluxo (Turno 22 e conversa de cronômetro):** modo `Tutor Visual` recusou gerar fundo `1920 x 1080`; no chat de cronômetro, respondeu apenas com bloqueio de assinatura.

#### Fase 2 — Microsoft 365 Copilot (`v2` e `v3` base, `22/04` a `25/06/2026`)
6. **Aceitação acrítica de erro físico do usuário (Turnos 15–20):** o Copilot **não questionou** a fórmula fisicamente incorreta `(D - d)/d` fornecida no Turno 15, implementou-a no código, validou o resultado como "correto" no Turno 18 e propagou o erro para o `README.md` e para as notas de release (Turnos 19–20) — só reconhecendo o erro após o contraexemplo numérico do próprio docente no Turno 25 (`D = 50, d = 10` dando `4,0` em vez de `0,8`).
7. **Erro recorrente de sintaxe corrompida repetido dentro dos próprios blocos "corretos" (Turnos 2, 3, 6, 12, 13 e 14):** o Copilot gerou a linha inválida `if ponto_q1[0] == origem[0] or ponto_q1[1] == origemmessagebox.showerror(` e, mesmo quando o docente apontou o erro (Turnos 3, 13 e 14), **repetiu exatamente a mesma linha quebrada 3 vezes** dentro de blocos rotulados como correção, exigindo intervenção manual do docente.
8. **Aplicação parcial da correção de paralaxe (Turno 15 → 16):** aplicou `fator_paralaxe` apenas em `pixel_para_coordenadas()`, deixando a grade azul desenhada fora de escala até o docente notar o problema.
9. **Origem dos bugs de rolagem lateral na `v3` base (Turnos 23–24):** a refatoração do painel rolável no Copilot deixou a ordem de empacotamento (`pack()`) incorreta (ocultando a barra vertical em telas pequenas) e deixou 4 métodos de rolagem duplicados — bugs que permaneceram até serem corrigidos no Antigravity em `12/08/2026`.
10. **Problema de foco de diálogo na `v2`:** a caixa `simpledialog` de distância conhecida abria atrás da janela principal no fim do fluxo, exigindo `Alt+Tab` (relatado pelo docente no vídeo de atrito aerodinâmico).

#### Fase 3 — Antigravity / Gemini 3.1 Pro (`v3` final, `10/07` e `12/08/2026`)
11. **Inversão semântica nos botões `+` e `-` da grade (Conversa 4):** o rótulo `Densidade grade (cm): [-] 1 [+]` faz o botão `+` aumentar o passo (`1 → 2 → 3 cm`), o que **diminui** a densidade visual da grade.
12. **Regravação síncrona de todos os JPEGs a cada clique e duplicação de RAM (Conversa 4):** cada clique em `+`/`-` regrava todos os JPEGs no disco (`exportar_resultados(silencioso=True)`) e mantém `frames_brutos` e `frames_processados` simultaneamente em memória.
13. **Desalinhamento dos rótulos numéricos dos eixos (Conversa 4):** números nos eixos continuam fixos de 5 em 5 cm (`k % 5 == 0`) independentemente de `passo_grade` (2, 3, 4 cm).
14. **Restrição geométrica e offsets fixos no eixo oblíquo (Conversa 2):** `vetor_y = (uy, -ux)` aponta `Y+` para baixo se `X+` apontar à esquerda; offsets fixos podem sobrepor linhas da grade em inclinações maiores.
15. **Rigidez na validação de campos vazios, dependência de emojis e falta de testes (Conversas 1–4):** exige `D` e `d` mesmo sem paralaxe; usa emojis (`📍 Atual`, `🎯`) em botões de largura fixa no Tkinter; rolagem `int(-1 * (event.delta / 120))` pode truncar em touchpads de alta precisão; ausência de testes automatizados após as edições (apenas `py_compile` na Conversa 2).

---

## 5. Plataformas e versões dos modelos utilizadas (por log e por data)

| Fase | Período | Plataforma | Modelo / Versão | Grau de evidência |
| :--- | :--- | :--- | :--- | :--- |
| **Fase 1** (`v1` + pivô Expo → Python) | `01–03/04/2026` | Google Gemini Web (conta institucional) | Família **Gemini 3.1** (**Gemini 3.1 Pro** vigente desde fev/2026; ou variante Flash vigente) | **Inferido pela data** (o Gemini Web não registra selo de versão por turno no histórico). |
| **Fase 2** (`v2`, `v3` base e `verificar_e_rodar.py`) | `22/04` a `25/06/2026` | **Microsoft 365 Copilot** (*Copilot Chat Básico*) | Seletor **`Automático`** com raciocínio estendido (*"Fundamentado para X s"*) | **Comprovado na interface do Copilot** (o Copilot corporativo em modo *Automático* não expõe o identificador exato do modelo subjacente por turno). |
| **Fase 3** (`v3` refinamentos em sala de aula) | `10/07/2026` | **Antigravity** | **Gemini 3.1 Pro (Low)** | **Comprovado diretamente nos logs locais** (`<USER_SETTINGS_CHANGE>`). |
| **Fase 3** (`v3` refinamentos em sala de aula) | `12/08/2026` | **Antigravity** | **Gemini 3.1 Pro (High)** | **Comprovado diretamente nos logs locais** (`<USER_SETTINGS_CHANGE>`). |
