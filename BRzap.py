






#Framework >> biblioteca com regras especificas

# Criar o BRzap

# Titulo: BRzap
# Botao: Iniciar chat
    # quando eu clicar no botao:
    # janela / Dialog / Modal / Popup
        # Titulo: Bem vindo ao BRzap
        # Campo de texto: Escreva seu nome no chat
        # Botao: Entrar no chat
        # clicou no botao:
        # Fechar o Dialog
            # criar o chat
            # criar o campo de mensagem: Digite sua mensagem
            # botao: Enviar
                # quando clicar no botao:
                # Envie a mensagem para o chat   


# importar o flet
import flet as ft
# criar a funcao principal (main) do seu aplicativo
def main(pagina):
    #Criar os elementos
    titulo = ft.Text("BRzap")
    titulo_janela = ft.Text("Bem vindo ao BRzap")

    

    def enviar_mensagem_tunel(mensagem):
        texto_mensagem = ft.Text(mensagem)
        chat.controls.append(texto_mensagem)
        pagina.update()

    # websocket >> tunel de comunicacao
    pagina.pubsub.subscribe(enviar_mensagem_tunel)


    def enviar_mensagem(evento):
        mensagem = f"{campo_nome.value}: {campo_mensagem.value}"
        # enviar a mensagem no tunel
        pagina.pubsub.send_all(mensagem)    
        campo_mensagem.value = ""
        pagina.update()

    campo_nome = ft.TextField(label="Digite seu nome")
    campo_mensagem = ft.TextField(label="Escreva sua mensagem")

    campo_mensagem = ft.TextField(label="Escreva sua mensagem", on_submit=enviar_mensagem)
    botao_enviar = ft.ElevatedButton("Enviar", on_click=enviar_mensagem)

    chat = ft.Column()
    linha_mensagem = ft.Row([campo_mensagem, botao_enviar])

    def entrar_chat(evento):
        print("Entrou no chat")
        #fechar a janela / dialog
        janela.open = False

        #tirar o titulo
        pagina.remove(titulo)

        #tirar o botao iniciar
        pagina.remove(botao_iniciar)

        #criar o chat 
        pagina.add(chat)
        #criar o campo digite sua mensagem
        #botao enviar
        pagina.add(linha_mensagem)
        pagina.update()
    
    campo_nome = ft.TextField(label="Digite seu nome", on_submit=entrar_chat)
    botao_entrar = ft.ElevatedButton("Entrar no chat", on_click=entrar_chat)

    janela = ft.AlertDialog(
        title=titulo_janela,
        content=campo_nome,
        actions=[botao_entrar]
        )
    
    def abrir_dialog(evento):
        pagina.dialog = janela
        pagina.open(janela)
        pagina.update()
    
    botao_iniciar = ft.ElevatedButton("Iniciar Chat", on_click=abrir_dialog)

    # colocar os elementos da pagina
    pagina.add(titulo)
    pagina.add(botao_iniciar)

# rodar seu aplicativo 
ft.app(main, view=ft.WEB_BROWSER) 