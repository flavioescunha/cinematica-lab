# Resumo dos Pedidos à IA Generativa — Projeto *Cinemática Lab*

Este documento sintetiza todos os pedidos feitos à Inteligência Artificial generativa ao longo do desenvolvimento completo do projeto **Cinemática Lab** (abril a agosto de 2026), com o objetivo de subsidiar a descrição metodológica, em artigo científico, de como o aplicativo foi concebido, evoluído e validado com IAs generativas atuando como copilotos de programação no contexto real de sala de aula.

> Para consultar **todos os pedidos literais (*ipsis litteris*)**, a lista detalhada de **possíveis erros e limitações** e o quadro completo de **plataformas e versões dos modelos**, veja [pedidos_literais_ia.md](pedidos_literais_ia.md).

---

## 1. Escopo e cobertura documental (histórico 100% recuperado)

O desenvolvimento do **Cinemática Lab** percorreu **três plataformas de IA generativa** em sequência, todas integralmente auditadas e recuperadas:
1. **Fase 1 — Google Gemini Web (conta institucional, `01–03/04/2026`):** conversa original de criação da **`v1`** (*CINEMÁTICA LAB*, **29 pedidos**), além de conversas preparatórias e auxiliares (taxa de atualização de cronômetro/FPS, instalação de `cv2`/`PIL`, vídeo da Aula 10.5 e transcrição demonstrando a **`v2`**).
2. **Fase 2 — Microsoft 365 Copilot Chat (`22/04` a `25/06/2026`):** conversa principal *CINEMATICA-LAB* (**26 pedidos**) cobrindo integralmente a evolução da **`v2`** (`cinematica_lab_2.py`) e a refatoração da **`v3` base** (`cinematica_lab_3.py`), além das conversas auxiliares de criação do script **`verificar_e_rodar.py`** e de diagnóstico físico do erro de paralaxe (`18/06/2026`).
3. **Fase 3 — Antigravity (`10/07` e `12/08/2026`):** **4 conversas** de refinamento em sala de aula sobre `cinematica_lab_3.py` (**5 pedidos diretos**), com registro explícito do modelo (**Gemini 3.1 Pro**, modos *Low* e *High*), complementadas por lembretes por voz no Gemini Web (conta pessoal) na manhã de `12/08/2026`.

Ao todo, o projeto soma **60 pedidos principais de implementação** (29 na Fase 1 + 26 na Fase 2 + 5 na Fase 3), além das conversas auxiliares de preparação experimental e distribuição.

---

## 2. Inventário cronológico das três fases

### Fase 1 — Gênese (`v1`): do protótipo Android/Expo ao Python Desktop (`01–03/04/2026`)
**Plataforma:** Google Gemini Web (conta institucional) — Conversa *CINEMÁTICA LAB* (29 turnos)  
**Modelo:** família **Gemini 3.1** *(inferido pela data; sem selo por turno na interface web)*.

1. **Prototipagem inicial em Android / Expo (Turnos 0–8):** o docente descreveu o experimento de lançamento vertical em câmera lenta e pediu um aplicativo Android via **Expo / React Native**. Após entraves reais (template `App.js` vs. Expo Router, bug de *stale state* em cliques rápidos e a constatação no Turno 7 de que o `expo-av` não permite busca nativa por número de frame nem leitura direta de FPS), decidiu abandonar a abordagem mobile.
2. **Pivô arquitetural para Python + OpenCV + Tkinter (Turnos 9–13 e 24):** redirecionou o aplicativo para computador, evoluindo de um protótipo simples até uma interface gráfica unificada no Tkinter (navegação por setas, redimensionamento proporcional à janela, 20 frames antes/depois configuráveis, salvamento em pastas datadas `Experimento de YYYY-MM-DD HH-mm`, diálogo *Sobre* e visualização dos frames processados na própria tela).
3. **Empacotamento em `.exe`, GitHub e vídeo didático (Turnos 14–23 e 25–28):** corrigiu `PATH` do PyInstaller (`sys.executable -m PyInstaller`), adotou `--onedir`, contornou `PermissionError` no OneDrive, converteu `gerar_exe.py` em `gerar_exe.bat`, publicou via **GitHub Releases** e produziu roteiro e capa para o vídeo da Aula 10.5 (corrigindo uma alucinação da IA que inseriu *"NO SEU APP EXPO"* na imagem).

---

### Fase 2 — Evolução `v2` e refatoração `v3` base (`22/04` a `25/06/2026`)
**Plataforma:** Microsoft 365 Copilot (*Copilot Chat Básico*, modo `Automático` com raciocínio estendido) — Conversa *CINEMATICA-LAB* (26 turnos) + conversas auxiliares.

1. **Criação da `v2` (`cinematica_lab_2.py`, Turnos 1–10, a partir de `22/04/2026`):**
   * Partindo do código da `v1`, o docente solicitou linhas azuis mais finas, calibração espacial em qualquer direção via **Teorema de Pitágoras**, quadriculado cartesiano 2D (`Origem` + `Q1`), eixos pretos numerados de 5 em 5 com risquinhos, cronômetro sobreposto (com 3 casas decimais), coordenadas do mouse no rodapé, marcação manual `(t, x, y)` por clique com reexportação limpa, calibração temporal manual por dois frames (`t0` e `tf`, `Δt_por_frame = (tf - t0) / (frame_f - frame_0)`) e **lupa digital `3×`**.
   * Durante essa etapa, o Copilot introduziu repetidamente um erro de sintaxe (`origemmessagebox.showerror(`), chegando a reproduzi-lo dentro dos próprios blocos rotulados como correção.
2. **Refatoração para a `v3` base (`cinematica_lab_3.py`, Turnos 11–26, até `25/06/2026`):**
   * Substituiu o fluxo sequencial por um **painel de controle lateral** com controle deslizante (*slider*) e botões `☝` para cada parâmetro (eliminando problemas de fluxo e perda de foco/`Alt+Tab` relatados na demonstração em vídeo da `v2`), com bloqueio do painel após o processamento.
   * **Episódio da correção de paralaxe (Turnos 15–20 e 25):** no Turno 15, o docente formulou inicialmente a paralaxe como `(D - d)/d`; o Copilot implementou a expressão sem questionar sua validade física (e inicialmente esqueceu de aplicá-la à grade azul, exigindo correção no Turno 16), propagando `(D - d)/d` inclusive ao `README.md`. Após realizar um experimento real de queda livre (`18/06/2026`) e identificar a inversão conceitual com contraexemplo numérico (`D = 50, d = 10` → fator `0,8` e não `4,0`), o próprio docente corrigiu a fórmula para **`(D - d)/D`** no Turno 25.
   * Em `19/06/2026`, passou a investigar a instalação automática de bibliotecas (gerando o script auxiliar **`verificar_e_rodar.py`** em conversa paralela no Copilot para contornar o bloqueio de `.exe` nos computadores escolares) e solicitou a inclusão de barra de rolagem no painel lateral (Turnos 23–24, que gerou conflitos de layout/métodos duplicados resolvidos posteriormente na Fase 3).

---

### Fase 3 — Refinamentos em sala de aula (`v3` final: `10/07` e `12/08/2026`)
**Plataforma:** Antigravity — 4 conversas (5 pedidos diretos) + lembretes por voz no Gemini Web (conta pessoal).

#### Conversa 1 — *Otimização De Interface Cinematica* (`10/07/2026`)
**Modelo registrado no log:** `Gemini 3.1 Pro (Low)`
1. **Pedido 1 (`16:25`):** aceitação de vírgula e ponto em distância/tempo (confirmando `.replace(",", ".")` já presente), bloqueio `state="readonly"` dos campos de número de frame e validação de campos em branco antes de processar.
2. **Pedido 2 (`16:28`):** substituição do ícone pequeno `"☝"` por `"📍 Atual"` (captura de frame) e `"🎯"` (mira de pontos na imagem).

#### Conversas 2, 3 e 4 — Sessões consecutivas pós-aula (`12/08/2026`, `15:18` a `15:35`)
**Modelo registrado no log:** `Gemini 3.1 Pro (High)`
3. **Pedido 3 (`15:18`, *Ajuste de Eixo Cinemática*):** substituição de `"Quadrante +"` pela marcação da direção do **Eixo X (+)** para compensar câmeras inclinadas, com base ortonormal rotacionada, projeção por produto escalar e grade azul oblíqua.
4. **Pedido 4 (`15:25`, *Habilitar Rolagem Lateral Responsiva*):** correção da barra vertical invisível em telas pequenas invertendo a ordem do `pack()` no Tkinter e removendo 4 métodos de rolagem duplicados herdados da Fase 2.
5. **Pedido 5 (`15:33`, *Ajuste De Densidade Grid*):** inclusão de botões `-` e `+` abaixo de **Processar frames** para variar o espaçamento da grade azul (`1, 2, 3, 4, 5 cm...`) via `self.frames_brutos` com reexportação automática (versão consolidada de `1.361` linhas).

---

## 3. Análise metodológica do papel das IAs como copilotos (para o artigo científico)

A reconstrução integral dos 60 pedidos principais evidencia seis traços metodológicos relevantes para o relato científico:

1. **Prototipagem exploratória com pivô arquitetural guiado por limites técnicos reais:** a passagem de Android/Expo para Python/OpenCV (Fase 1, Turnos 0–9) demonstra protagonismo do docente ao reconhecer uma limitação estrutural da plataforma sugerida inicialmente.
2. **Co-design situacional orientado pela sala de aula:** cada grande evolução nasceu de atritos reais com alunos ou equipamentos escolares — erro de `OneDrive`/PyInstaller, bloqueio de `.exe` (motivando `verificar_e_rodar.py`), perda de foco/`Alt+Tab` na `v2`, erro de paralaxe observado experimentalmente, câmeras inclinadas, notebooks de tela pequena e poluição visual da grade de `1 cm`.
3. **Sycophancy / aceitação acrítica de erro físico pela IA copiloto:** o episódio da fórmula `(D - d)/d` na Fase 2 (Turnos 15–20) é um caso empírico emblemático de que a IA generativa não substitui a validação física pelo docente — o modelo implementou, confirmou como "correta" e documentou no `README.md` uma expressão fisicamente inconsistente, somente corrigida quando o professor confrontou o resultado com medidas experimentais e um contraexemplo numérico (`Turno 25`).
4. **Evolução do fluxo de trabalho de chat web (copiar/colar) para IDE agêntica:** na Fase 2 (Microsoft Copilot), a troca manual de arquivos de mais de 1.300 linhas gerou corrupções de código repetidas (`origemmessagebox.showerror`), conflitos de variáveis e métodos duplicados; na Fase 3 (Antigravity), a edição direta no arquivo reduziu o atrito e permitiu três ciclos completos de melhoria em ~20 minutos entre aulas (`12/08/2026`).
5. **Especificação em linguagem natural de domínio físico-pedagógico:** o docente formulou requisitos em linguagem física e didática (semelhança de triângulos, base ortonormal para câmera torta, lupa para leitura de régua), delegando às IAs a implementação em `OpenCV`/`Tkinter`.
6. **Limitações persistentes na verificação automatizada pelas IAs:** mesmo na fase agêntica, a IA raramente executou testes numéricos ou de interface após editar o código, deixando detalhes sutis (como a inversão semântica do rótulo *"Densidade grade"* e a regravação síncrona de JPEGs a cada clique) sob responsabilidade da validação humana.

---

## 4. Síntese evolutiva do software (abril a agosto de 2026)

| Versão / Arquivo | Datas | Plataforma / Evidência | Modelo | Principais entregas |
| :--- | :--- | :--- | :--- | :--- |
| **Protótipo Android** (descartado) | `01/04/2026` | Gemini Web (*CINEMÁTICA LAB*, Turnos 0–8) | Família Gemini 3.1 *(inferido pela data)* | Tentativa em Expo/React Native abandonada por ausência de seek nativo por frame no `expo-av`. |
| **v1** (`cinematica_lab.py` + `gerar_exe.bat`) | `01–03/04/2026` | Gemini Web (*CINEMÁTICA LAB*, Turnos 9–28) + código (252 linhas) | Família Gemini 3.1 *(inferido pela data)* | App Python/OpenCV/Tkinter com setas, escala vertical por 2 cliques, 20 frames antes/depois, visualizador interno, `.exe` (`--onedir`) e GitHub Releases. |
| **v2** (`cinematica_lab_2.py`) | `22/04–01/05/2026` | Microsoft 365 Copilot (*CINEMATICA-LAB*, Turnos 1–10) + código (950 linhas) | Copilot Chat (`Automático` com raciocínio) | Escala por Pitágoras, grade cartesiana 2D (`Origem` + `Q1`), cronômetro (3 casas), coordenadas do mouse, marcação `(t, x, y)`, calibração `t0`/`tf` e lupa `3×`. |
| **v3 base** (`cinematica_lab_3.py` + `verificar_e_rodar.py`) | `19–25/06/2026` | Microsoft 365 Copilot (*CINEMATICA-LAB*, Turnos 11–26 + chat auxiliar) | Copilot Chat (`Automático` com raciocínio) | Painel lateral por etapas, slider de frames, correção de paralaxe revisada para `(D - d)/D`, painel rolável inicial, `README.md` e `verificar_e_rodar.py`. |
| **v3 final** (`cinematica_lab_3.py`) | `10/07` e `12/08/2026` | Antigravity (4 conversas, 5 pedidos) + lembretes por voz | **Gemini 3.1 Pro (Low)** (`10/07`) e **Gemini 3.1 Pro (High)** (`12/08`) *(comprovado em log)* | Campos de frame `readonly`, checagem de campos vazios, ícones `📍 Atual`/`🎯`, sistema de eixos oblíquo (`Eixo X (+)`), barra de rolagem funcional e botões `-`/`+` da grade (`1.361` linhas). |
