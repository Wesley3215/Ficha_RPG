import customtkinter as ctk

COR_FUNDO = "#0D0D0F"
COR_BARRA_SUPERIOR = "#121214"
COR_MENU = "#151517"
COR_AREA_PRINCIPAL = "#18181B"
COR_PAINEL = "#202023"
COR_BOTAO = "#761C24"
COR_HOVER = "#982B35"
COR_DIVISORIA = "#33282A"
COR_DOURADO = "#D6B477"
COR_TEXTO = "#F5F5F5"

lista_campanha=[]

def criar_campanha():
    nome=input("Digite o nome da campanha: ")
    descricao=input("Digite a descrição da campanha: ")
    campanha={

        "nome" : nome,
        "descricao": descricao
    }

    return campanha
    minha_campanha=criar_campanha()
    lista_campanha.append(minha_campanha)

    print( minha_campanha['nome'])
    print(minha_campanha['descricao'])

def menu_mestre():

    while True:

        print("1 - criar campanha")
        print("2 - listar Campanha")
        print("3 - sair")

        opcao=input("escolha uma opção: ")
        
        if opcao=="1":
            lista_campanha.append(criar_campanha())

        elif opcao =="2":


            if not lista_campanha:
                print("nao tem campanhas cadastradas")
            else:
                for indice , campanha_atual in enumerate(lista_campanha, start=1):
                    print(indice , campanha_atual['nome'])
                #  print(indice ,campanha_atual['descricao'])
                
                while True:
                    try:
                        escolha=int(input("Escolha uma campanha: "))
                    except ValueError:
                        print("Digite uma campanha valida")
                        continue
                    escolha= escolha - ( 1) 


                    if escolha <0 or escolha>= len(lista_campanha):
                        print("nao existe essa campanha, tente novamente")
                    else:
                        campanha_selecionada = lista_campanha[escolha]

                        while True:
                            print(campanha_selecionada['nome'])
                            print("1 - Anotações")
                            print("2 - Desenhos")
                            print("3 - Sessões")
                            print("4 - Voltar ao menu principal")

                            try:
                                opcao_campanha=int(input("Escolha uma opção: "))
                            except ValueError:
                                print("Digite uma opção valida")
                                continue

                            if opcao_campanha== 1:
                                print("anotações")

                            elif opcao_campanha == 2:
                                print("Desenhos")

                            elif opcao_campanha == 3:
                                print("Sessões")

                            elif opcao_campanha == 4:
                                break

                            else:
                                print("Digite uma opção valida")
                    break
        elif opcao =="3":
            break
        else:
            print("opcao invalida")

def abrir_formulario_campanha():
    janela_campanha=ctk.CTkToplevel(janela)
    janela_campanha.title("Nova Campanha")
    janela_campanha.geometry("450x450")
    janela_campanha.configure(fg_color=COR_AREA_PRINCIPAL)

    nome_campanha = ctk.CTkLabel(
        janela_campanha,
        text="Nome da Campanha",
        font=("Georgia", 16),
        fg_color="transparent",
        text_color=COR_DOURADO
    )
    nome_campanha.pack(anchor="center",pady=20)

    campo_nome=ctk.CTkEntry(
        janela_campanha,
        width=300,
        font=("Georgia",14),
        fg_color=COR_PAINEL,
        text_color=COR_TEXTO,
        border_color=COR_DIVISORIA,
        border_width=1,
    )
    
    campo_nome.pack(anchor="center",pady=10)

    descricao_campanha = ctk.CTkLabel(
        janela_campanha,
        text="Descrição da Campanha",
        font=("Georgia", 14),
        fg_color="transparent",
        text_color=COR_DOURADO
    )
    descricao_campanha.pack(anchor="center",pady=10)

    campo_descricao=ctk.CTkTextbox(
        janela_campanha,
        width=300,
        height=100,
        font=("Georgia",16),
        
    )
    campo_descricao.pack(anchor="center", pady=10)

    def salvar_campanha():
        campanha={
        "nome":campo_nome.get(),
        "descricao":campo_descricao.get("1.0","end"),
        

        }
        lista_campanha.append(campanha)
        atualizar_lista_campanha()
        janela_campanha.destroy()

    salvar_campanha_btn=ctk.CTkButton(
        janela_campanha,
        text="Salvar Campanha",
        width=180,
        height=40,
        fg_color=COR_BOTAO,
        hover_color=COR_HOVER,
        text_color=COR_TEXTO,
        font=("Georgia", 14),
        command=salvar_campanha,
    )
    salvar_campanha_btn.pack(anchor="center",pady=20)

def criar_card_campanha(campanha):
    card_campanha=ctk.CTkFrame(
        painel_rolagem_campanha,
        height=100,
        width=450,
        fg_color=COR_PAINEL,
        corner_radius=8
    )
    card_campanha.pack(pady=5, padx=20, fill="x")
    card_campanha.pack_propagate(False)

    card_campanha_btn=ctk.CTkButton(
    card_campanha,
    text="Abrir Campanha",
    height=30, 
    width=140,
    fg_color=COR_BOTAO,
    hover_color=COR_HOVER,
    text_color=COR_TEXTO,
    font=("Georgia",12),
    command=lambda:abrir_campanha(campanha)
    )

    card_campanha_btn.pack(side="right", pady=10, padx=20, anchor="center")

    titulo_card_campanha=ctk.CTkLabel(
    card_campanha,
    text=campanha["nome"],
    text_color=COR_DOURADO,
    font=("Georgia",18,"bold")

    )
    titulo_card_campanha.pack( pady=(10,0), padx=20, anchor="w")

    descricao_card_campanha=ctk.CTkLabel(
        card_campanha,
        text=campanha["descricao"],
        text_color=COR_TEXTO,
        font=("Georgia",13)
    )
    descricao_card_campanha.pack(pady=5, padx=20, anchor="w")

def atualizar_lista_campanha():

    elementos=painel_rolagem_campanha.winfo_children()

    for elemento in elementos:
        elemento.destroy()

    for campanha in lista_campanha:
        criar_card_campanha(campanha)

def abrir_campanha(campanha):
    elementos_campanha=area_principal.winfo_children()
    for elemento_principal in elementos_campanha:
        elemento_principal.destroy()

    titulo_campanha_principal=ctk.CTkLabel(
        area_principal,
        text=f"CAMPANHA: {campanha['nome']}",
        font=("Georgia", 18,"bold"),
        text_color=COR_DOURADO
    )
    titulo_campanha_principal.pack(anchor="center",pady=20)

def abrir_inicio():
    global painel_rolagem_campanha

    elementos=area_principal.winfo_children()
    for elemento_destroy in elementos:
        elemento_destroy.destroy()

    painel_conteudo=ctk.CTkFrame(
    area_principal,
    fg_color=COR_AREA_PRINCIPAL
    )

    painel_conteudo.pack(anchor="center", expand=True, fill="both")

    area_inicio=ctk.CTkLabel(
        painel_conteudo,
        text="SEJA BEM-VINDO AO GRIMORIO",
        font=("Georgia", 18,"bold"),
        text_color=COR_DOURADO

    )
    area_inicio.pack(anchor="center", side="top")


    painel_campanha=ctk.CTkFrame(
        painel_conteudo,
        height=160,
        width=500,
        fg_color= COR_PAINEL
    )

    painel_campanha.pack(anchor="center", pady=20,padx=20,fill="x")

    painel_lista_campanha=ctk.CTkFrame(
        painel_conteudo,
        height=500,
        width=500,
        fg_color=COR_AREA_PRINCIPAL,

    )
    painel_lista_campanha.pack(anchor="center",pady=20,padx=20,fill="x")

    titulo_lista_campanha=ctk.CTkLabel(
        painel_lista_campanha,
        text="Suas Aventuras",
        text_color=COR_DOURADO,
        font=("Georgia",18)
    )
    titulo_lista_campanha.pack(pady=10,padx=20, anchor="w")

    linha_campanha=ctk.CTkFrame(
        painel_lista_campanha,
        height=5,
        fg_color=COR_DIVISORIA,

    )
    linha_campanha.pack(fill="x", pady=5, padx=10)

    painel_rolagem_campanha = ctk.CTkScrollableFrame(
        painel_lista_campanha,
        fg_color=COR_AREA_PRINCIPAL,
        height=300,
        scrollbar_button_color=COR_BOTAO,
        scrollbar_button_hover_color=COR_HOVER
    )
    
    painel_rolagem_campanha.pack(fill="both", expand=True, padx=10)

    titulo_campanha=ctk.CTkLabel(
        painel_campanha,
        text="MINHAS CAMPANHAS",
        font=("Georgia", 18, "bold"),
        text_color=COR_DOURADO

    )
    titulo_campanha.pack(pady=10,padx=20,anchor="w")

    titulo_descricao_campanha=ctk.CTkLabel(
        painel_campanha,
        text="Selecione uma campanha ou crie uma nova aventura.",
        font=("Georgia",14),
        text_color=COR_DOURADO
    )

    titulo_descricao_campanha.pack(pady=10,padx=20,anchor="w")

    nova_campanha_btn=ctk.CTkButton(
        painel_campanha,
        text= "+ Nova Campanha",
        width=180,
        height=40,
        fg_color=COR_BOTAO,
        hover_color=COR_HOVER,
        text_color=COR_TEXTO,
        font=("Georgia", 14),
        command=abrir_formulario_campanha
    )

    nova_campanha_btn.pack( pady=10)
    atualizar_lista_campanha()

def alterar_barra_lateral():
    
    if menu_lateral.winfo_ismapped():
        menu_lateral.pack_forget()
    else:
        
        menu_lateral.pack(side="left", fill="y", before=area_principal)
        
janela = ctk.CTk(fg_color=COR_FUNDO)
janela.title("Grimório")
janela.geometry("1100x700")

barra_superior=ctk.CTkFrame(
    janela,
    height=50,
    fg_color="#242124"
)

barra_superior.pack(pady=5  , side="top", fill="x")

barra_superior_btn=ctk.CTkButton(
    barra_superior,
    text="☰",
    width=40,
    height=40,
    fg_color=COR_BOTAO,
    hover_color=COR_BARRA_SUPERIOR,
    text_color=COR_TEXTO,
    font=("Georgia", 14,),
    command=alterar_barra_lateral
)
barra_superior_btn.pack(pady=5, padx=20, side="left")

menu_lateral = ctk.CTkFrame(
    janela,
    width=220,
    fg_color=COR_MENU
)
menu_lateral.pack(side="left", fill="y")

menu_lateral.pack_propagate(False)

titulo = ctk.CTkLabel(
    menu_lateral,
    text="Grimorio",
    font=("Georgia", 18,"bold"),
    text_color=COR_DOURADO
)
titulo.pack(pady=15)

subtitulo = ctk.CTkLabel(
    menu_lateral,
    text="Area do mestre",
    font=("Georgia", 15, "bold"),
    text_color=COR_DOURADO
)
subtitulo.pack(pady=7)

linha1=ctk.CTkFrame(
    menu_lateral,
    height=5,
    fg_color=COR_DIVISORIA,

)
linha1.pack(expand=False, fill="x", pady=10)

inicio_btn=ctk.CTkButton(
    menu_lateral,
    text="Inicio",
    width=180,
    height=40,
    fg_color=COR_BOTAO,
    hover_color=COR_HOVER,
    text_color=COR_TEXTO,
    font=("Georgia", 14),
    command=abrir_inicio
)
inicio_btn.pack(pady=10)

campanha_btn=ctk.CTkButton(
    menu_lateral,
    text="Campanha",
    width=180,
    height=40,
    fg_color=COR_BOTAO,
    hover_color=COR_HOVER,
    text_color=COR_TEXTO,
    font=("Georgia", 14),
    command=lambda:abrir_inicio()

)
campanha_btn.pack(pady=10)

biblioteca_btn=ctk.CTkButton(
    menu_lateral,
    text="Biblioteca",
    width=180,
    height=40,
    fg_color=COR_BOTAO,
    hover_color=COR_HOVER,
    text_color=COR_TEXTO,
    font=("Georgia", 14)

)



biblioteca_btn.pack(pady=10)
area_principal = ctk.CTkFrame(
    janela,
    fg_color=COR_AREA_PRINCIPAL
)
area_principal.pack(side="left", fill="both", expand=True,)


abrir_inicio()
janela.mainloop()

