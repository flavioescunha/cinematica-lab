import cv2
import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox
from PIL import Image, ImageTk
import os
from datetime import datetime

class LaboratorioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Laboratório de Cinemática - Análise de Trajetória")
        self.root.geometry("1000x800")
        self.root.configure(bg="#f0f0f0")

        self.caminho_video = None
        self.cap = None
        self.total_frames = 0
        self.frame_atual = 0
        self.pico_frame = -1
        self.pontos_clicados = []
        
        # Novas variáveis para visualização interna
        self.frames_processados = []
        self.indice_frame_processado = 0
        
        self.escala_tela = 1.0 
        self.estado_atual = "INICIO"
        self.redimensionamento_pendente = None

        self.criar_interface()

    def criar_interface(self):
        self.painel_topo = tk.Frame(self.root, bg="#e0e0e0", pady=10)
        self.painel_topo.pack(fill=tk.X)

        # Controles Principais (Esquerda)
        self.btn_carregar = tk.Button(self.painel_topo, text="1. Selecionar Vídeo", font=("Arial", 10, "bold"), command=self.carregar_video)
        self.btn_carregar.pack(side=tk.LEFT, padx=10)

        self.lbl_config = tk.Label(self.painel_topo, text="Frames (antes/depois):", font=("Arial", 10), bg="#e0e0e0")
        self.lbl_config.pack(side=tk.LEFT, padx=(10, 2))
        
        self.ent_frames = tk.Entry(self.painel_topo, width=5, font=("Arial", 10), justify='center')
        self.ent_frames.insert(0, "20")
        self.ent_frames.pack(side=tk.LEFT, padx=5)

        self.lbl_instrucao = tk.Label(self.painel_topo, text="Selecione um vídeo para começar.", font=("Arial", 11), bg="#e0e0e0", fg="#333")
        self.lbl_instrucao.pack(side=tk.LEFT, padx=20)

        # Botão Sobre (Direita)
        self.btn_sobre = tk.Button(self.painel_topo, text="Sobre", font=("Arial", 9), command=self.mostrar_sobre)
        self.btn_sobre.pack(side=tk.RIGHT, padx=20)

        self.lbl_video = tk.Label(self.root, bg="black")
        self.lbl_video.pack(pady=10, expand=True, fill=tk.BOTH)

        self.root.bind("<Left>", self.voltar_frame)
        self.root.bind("<Right>", self.avancar_frame)
        self.root.bind("<Return>", self.confirmar_acao)
        self.lbl_video.bind("<Button-1>", self.clique_mouse)
        self.lbl_video.bind("<Configure>", self.ao_redimensionar_janela)

    def mostrar_sobre(self):
        texto = (
            "Cinemática Lab\n"
            "Análise de Trajetória e Processamento de Frames\n\n"
            "Desenvolvido por: Flávio E. S. da Cunha\n"
            "Data: 01/04/2026\n"
            "Contato: flavioescunha@gmail.com"
        )
        messagebox.showinfo("Sobre o Desenvolvedor", texto)

    def carregar_video(self):
        self.caminho_video = filedialog.askopenfilename(title="Selecione o vídeo", filetypes=[("Vídeos", "*.mp4 *.avi *.mov")])
        if not self.caminho_video:
            return

        if self.cap is not None:
            self.cap.release()

        self.cap = cv2.VideoCapture(self.caminho_video)
        self.total_frames = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.frame_atual = 0
        self.estado_atual = "BUSCANDO_PICO"
        self.pontos_clicados = []
        
        # Reseta os frames processados na memória ao carregar novo vídeo
        self.frames_processados = []
        self.indice_frame_processado = 0

        self.lbl_instrucao.config(text="Use SETAS para achar o pico. ENTER para confirmar.", fg="blue")
        self.mostrar_frame()

    def ao_redimensionar_janela(self, event):
        if self.estado_atual == "INICIO" or self.cap is None: return
        if self.redimensionamento_pendente is not None:
            self.root.after_cancel(self.redimensionamento_pendente)
        self.redimensionamento_pendente = self.root.after(150, self.mostrar_frame)

    def mostrar_frame(self):
        # Lógica unificada para modo de edição e modo de visualização
        if self.estado_atual == "VISUALIZANDO":
            if not self.frames_processados: return
            numero_original, frame = self.frames_processados[self.indice_frame_processado]
            titulo = f"RESULTADOS | Frame Vídeo: {numero_original} | Progresso: {self.indice_frame_processado + 1}/{len(self.frames_processados)}"
        else:
            if self.cap is None: return
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, self.frame_atual)
            ret, frame = self.cap.read()
            if not ret: return

            if self.estado_atual == "CALIBRANDO":
                for pt in self.pontos_clicados:
                    cv2.circle(frame, pt, 5, (0, 0, 255), -1)
            
            titulo = f"Frame: {self.frame_atual} / {self.total_frames}"

        cv2_im = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_im = Image.fromarray(cv2_im)

        largura_max = self.lbl_video.winfo_width()
        altura_max = self.lbl_video.winfo_height()

        if largura_max < 10 or altura_max < 10:
            largura_max, altura_max = 800, 500

        largura_orig, altura_orig = pil_im.size
        self.escala_tela = min(largura_max / largura_orig, altura_max / altura_orig) 

        nova_largura = int(largura_orig * self.escala_tela)
        nova_altura = int(altura_orig * self.escala_tela)

        pil_im = pil_im.resize((nova_largura, nova_altura), Image.Resampling.LANCZOS)
        self.foto = ImageTk.PhotoImage(image=pil_im)
        self.lbl_video.config(image=self.foto)
        self.root.title(titulo)

    def avancar_frame(self, event):
        if self.estado_atual == "BUSCANDO_PICO" and self.frame_atual < self.total_frames - 1:
            self.frame_atual += 1
            self.mostrar_frame()
        # Navegação no modo de visualização
        elif self.estado_atual == "VISUALIZANDO" and self.indice_frame_processado < len(self.frames_processados) - 1:
            self.indice_frame_processado += 1
            self.mostrar_frame()

    def voltar_frame(self, event):
        if self.estado_atual == "BUSCANDO_PICO" and self.frame_atual > 0:
            self.frame_atual -= 1
            self.mostrar_frame()
        # Navegação no modo de visualização
        elif self.estado_atual == "VISUALIZANDO" and self.indice_frame_processado > 0:
            self.indice_frame_processado -= 1
            self.mostrar_frame()

    def confirmar_acao(self, event):
        if self.estado_atual == "BUSCANDO_PICO":
            self.pico_frame = self.frame_atual
            self.estado_atual = "CALIBRANDO"
            self.lbl_instrucao.config(text="Pico salvo! Clique em 2 pontos na régua e aperte ENTER.", fg="red")
            self.mostrar_frame()
        elif self.estado_atual == "CALIBRANDO":
            if len(self.pontos_clicados) == 2:
                self.processar_analise()
            else:
                messagebox.showwarning("Atenção", "Clique em 2 pontos na régua primeiro.")

    def clique_mouse(self, event):
        if self.estado_atual == "CALIBRANDO" and len(self.pontos_clicados) < 2:
            largura_imagem = self.foto.width()
            altura_imagem = self.foto.height()
            espaco_x = (self.lbl_video.winfo_width() - largura_imagem) // 2
            espaco_y = (self.lbl_video.winfo_height() - altura_imagem) // 2

            clique_x = event.x - espaco_x
            clique_y = event.y - espaco_y

            if 0 <= clique_x <= largura_imagem and 0 <= clique_y <= altura_imagem:
                x_real = int(clique_x / self.escala_tela)
                y_real = int(clique_y / self.escala_tela)
                self.pontos_clicados.append((x_real, y_real))
                self.mostrar_frame()

    def processar_analise(self):
        try:
            num_offset = int(self.ent_frames.get())
            if num_offset < 0: raise ValueError
        except ValueError:
            messagebox.showerror("Erro", "Digite um número inteiro válido para os frames.")
            return

        distancia_pixels = abs(self.pontos_clicados[0][1] - self.pontos_clicados[1][1])
        distancia_cm = simpledialog.askfloat("Calibração", "Distância real em CM entre os pontos:")
        
        if not distancia_cm or distancia_cm <= 0:
            self.pontos_clicados.clear()
            self.mostrar_frame()
            return

        pixels_por_cm = distancia_pixels / distancia_cm
        y_referencia = max(self.pontos_clicados[0][1], self.pontos_clicados[1][1]) 

        agora = datetime.now()
        timestamp = agora.strftime("%Y-%m-%d %H-%M")
        nome_pasta = f"Experimento de {timestamp}"
        
        os.makedirs(nome_pasta, exist_ok=True)
        
        inicio = max(0, self.pico_frame - num_offset)
        fim = min(self.total_frames, self.pico_frame + num_offset + 1)
        
        self.lbl_instrucao.config(text=f"Processando {fim-inicio} frames...", fg="green")
        self.root.update() 

        # Limpa as imagens antigas da memória
        self.frames_processados = []
        self.indice_frame_processado = 0

        for f in range(inicio, fim):
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, f)
            ret, frame = self.cap.read()
            if not ret: continue

            alt, larg, _ = frame.shape
            
            y_atual = y_referencia
            while y_atual > 0:
                cv2.line(frame, (0, int(y_atual)), (larg, int(y_atual)), (255, 0, 0), 2)
                y_atual -= pixels_por_cm 
            y_atual = y_referencia + pixels_por_cm
            while y_atual < alt:
                cv2.line(frame, (0, int(y_atual)), (larg, int(y_atual)), (255, 0, 0), 2)
                y_atual += pixels_por_cm 

            # Salva no computador E na memória para visualizar
            cv2.imwrite(os.path.join(nome_pasta, f"Frame_{f:04d}.jpg"), frame)
            self.frames_processados.append((f, frame.copy()))

        # Ativa o modo de visualização interno
        self.estado_atual = "VISUALIZANDO"
        self.lbl_instrucao.config(text="Use as SETAS para navegar pelos resultados na tela.", fg="#800080")
        self.mostrar_frame()

        messagebox.showinfo(
            "Sucesso!", 
            f"Processo concluído!\n\nAgora você pode navegar pelas imagens na própria tela do aplicativo.\n\n(Os arquivos originais foram salvos em '{nome_pasta}' como backup)."
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = LaboratorioApp(root)
    root.mainloop()