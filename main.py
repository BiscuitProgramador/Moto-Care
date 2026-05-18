# Importa as bibliotecas e módulos necessários para o funcionamento do programa
from tkinter import * 
from tkinter import ttk 
import json 
import os

# Cria a página principal e define suas propriedades visuais básicas
root = Tk()
root.title("MotoCare - Plano de Manutenção")
root.geometry("1000x600")
root.configure(bg="#1a1a1a")

# Abertura portátil do arquivo .json em que constam as informações de manutenção
pasta_de_execucao = os.getcwd()
caminho_completo_json = os.path.join(pasta_de_execucao, "manutencao.json")

try:
    with open(caminho_completo_json, "r", encoding="utf-8") as arquivo:
        info_manutencao = json.load(arquivo)
except FileNotFoundError:
    info_manutencao = {}
    print(f"Aviso: O arquivo 'manutencao.json' não foi encontrado em: {caminho_completo_json}")

# Criação de frames organizadores e do canvas da imagem de fundo
frame_lateral = Frame(root, width=325, bg="#222222")
frame_lateral.pack(side="left", fill="y")
frame_lateral.pack_propagate(False) 

frame_moto = Frame(root, bg="#1a1a1a")
frame_moto.pack(side="right", expand=True, fill="both")

canvas = Canvas(frame_moto, width=700, height=600, bg="#1a1a1a", highlightthickness=0)
canvas.pack(pady=50)

imagem_moto = PhotoImage(file="motorcycle.png")

canvas.create_image(
    350,
    250,
    image=imagem_moto
)

# Dicionário de partes: serve como mapa de chaves para geração dinâmica dos botões
partes = {
    "Mangueira de Combustível": None,
    "Vela": None,
    "Folga de Válvulas": None,
    "Filtro de Ar": None,
    "Bateria": None,
    "Freio Dianteiro (Disco)": None,
    "Freio Traseiro (Tambor)": None,
    "Mangueiras de Freio": None,
    "Rodas (Pneus)": None,
    "Rolamentos das Rodas": None,
    "Rolamentos do Braço Oscilante": None,
    "Corrente": None,
    "Caixa de Direção": None,
    "Fixações do Chassi": None,
    "Cavalete Lateral e Central": None,
    "Interruptor do Cavalete Lateral": None,
    "Garfo Dianteiro (Suspensão)": None,
    "Amortecedores Traseiros": None,
    "Óleo": None,
    "Peneira de Óleo do Motor": None,
    "Caixa de Câmbio": None,
    "Embreagem": None,
    "Sistema de Injeção Eletrônica": None,
    "Escapamento e Catalisador": None,
    "Cabos de Comando (Acel./Embr.)": None,
    "Manopla do Acelerador": None,
    "Luzes e Piscas (Elétrica)": None,
    "Sistema de Controle de Emissões": None
}

#funções
# Ao usuário clicar no nome de uma peça, procura esse nome no arquivo manutencao.json, lê as informações e exibe na tela
def selecionar_peca(nome):
    global peca_selecionada 
    peca_selecionada = nome
    
    if nome not in info_manutencao:
        return
        
    dados = info_manutencao[nome]

    txt_titulo_peca.config(text=nome, fg=dados["cor"])
    
    ultima_troca = dados.get("ultima_troca", "Não informada")
    
    texto_exibicao = f"Recomendação:\n{dados['tempo']}\n\nÚltima troca registrada:\n{ultima_troca}"
    txt_info_manutencao.config(text=texto_exibicao)
    
    ent_ultima_troca.delete(0, END)
    if ultima_troca != "Não informada":
        ent_ultima_troca.insert(0, ultima_troca)

# Recebe qual a peça que está selecionada e permite alterar o campo última troca do arquivo .json                
def salvar_ultima_troca():
    if 'peca_selecionada' not in globals() or not peca_selecionada:
        txt_info_manutencao.config(text="Erro: Selecione uma peça primeiro!")
        return
    novo_valor = ent_ultima_troca.get().strip()
    
    if novo_valor:
        info_manutencao[peca_selecionada]["ultima_troca"] = novo_valor
        with open(caminho_completo_json, "w", encoding="utf-8") as arquivo:
            json.dump(info_manutencao, arquivo, indent=4, ensure_ascii=False)
        selecionar_peca(peca_selecionada)

# Função parcialmente implementada para permitir a seleção de outros veículos no futuro
def mudar_veiculo(evento):
    veiculo_atual = seletor_veiculo.get()
    print(f"Interface preparada para alternar dados para: {veiculo_atual}")

# Menu suspenso (seleção veículo). Único motivo do módulo TTK ter sido importado. Chama a função mudar_veiculo
lbl_veiculo = Label(frame_lateral, text="VEÍCULO SELECIONADO", font=("Arial", 10, "bold"), bg="#222222", fg="#888888")
lbl_veiculo.pack(pady=(20, 5))

seletor_veiculo = ttk.Combobox(
    frame_lateral, 
    values=["Yamaha Factor 150 (2020)"], # Lista de veículos (atualmente possui apenas um elemento para demonstração)
    state="readonly", 
    width=22
)
seletor_veiculo.current(0)
seletor_veiculo.pack(pady=(0, 10))

seletor_veiculo.bind("<<ComboboxSelected>>", mudar_veiculo)

Frame(frame_lateral, bg="#333333", height=1, width=280).pack(pady=5)

# Título da seção de componentes
lbl_botoes = Label(frame_lateral, text="COMPONENTES", font=("Arial", 12, "bold"), bg="#222222", fg="#888888")
lbl_botoes.pack(pady=(20, 5))

# Container e Canvas internos para criar a barra de rolagem dos botões de peças
container_botoes = Frame(frame_lateral, bg="#222222", height=230, width=300)
container_botoes.pack(fill="x", padx=10)
container_botoes.pack_propagate(False)

canvas_scroll = Canvas(container_botoes, bg="#222222", highlightthickness=0, width=250)
scrollbar = Scrollbar(container_botoes, orient="vertical", command=canvas_scroll.yview)
sub_frame_botoes = Frame(canvas_scroll, bg="#222222")

sub_frame_botoes.bind(
    "<Configure>",
    lambda e: canvas_scroll.configure(scrollregion=canvas_scroll.bbox("all"))
)

canvas_scroll.create_window((0, 0), window=sub_frame_botoes, anchor="nw", width=250)
canvas_scroll.configure(yscrollcommand=scrollbar.set)

canvas_scroll.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Cria os botões para peças. Percorre o dicionário de partes
for nome_peca in partes.keys():
    btn = Button(
        sub_frame_botoes, 
        text=nome_peca, 
        width=35, 
        anchor="w", 
        padx=5,
        command=lambda n=nome_peca: selecionar_peca(n)
    )
    btn.pack(pady=2)


Frame(frame_lateral, bg="#444444", height=2, width=280).pack(pady=20)

# Label para instruir o usuário 1 (Exibição do Título da Peça)
txt_titulo_peca = Label(
    frame_lateral, 
    text="Selecione uma peça", 
    font=("Arial", 14, "bold"), 
    bg="#222222", 
    fg="#ffffff"
)
txt_titulo_peca.pack(pady=5)

# Label para instruir o usuário 2 (Exibição dos tempos de troca do manual)
txt_info_manutencao = Label(
    frame_lateral, 
    text="Clique em um botão para ver o tempo de troca e recomendações.", 
    font=("Arial", 10), 
    bg="#222222", 
    fg="#aaaaaa",
    justify="center",
    wraplength=280 
)
txt_info_manutencao.pack(pady=10, padx=10)

# Label para instruir o usuário 3 (Identificação do Campo de Entrada)
lbl_inserir = Label(
    frame_lateral, 
    text="Registrar última troca (Km e/ou Data):", 
    font=("Arial", 9, "bold"), 
    bg="#222222", 
    fg="#888888"
)
lbl_inserir.pack(pady=(15, 2))

# Caixa de texto (Entry) para o usuário inserir as informações da última troca executada
ent_ultima_troca = Entry(
    frame_lateral, 
    font=("Arial", 10), 
    bg="#2d2d2d", 
    fg="#ffffff", 
    insertbackground="white", 
    relief="flat",
    width=22
)
ent_ultima_troca.pack(pady=5)

# Botão para salvar histórico de manutenção. Aciona a função 'salvar_ultima_troca'
btn_salvar_troca = Button(
    frame_lateral, 
    text="Gravar Histórico", 
    font=("Arial", 9, "bold"),
    bg="#444444", 
    fg="#ffffff",
    activebackground= "#555555",
    activeforeground="white",
    relief="flat",
    command=salvar_ultima_troca
)
btn_salvar_troca.pack(pady=(5, 10))

# Mantém a janela principal aberta e escutando eventos
root.mainloop()
