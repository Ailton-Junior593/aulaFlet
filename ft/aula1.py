import flet as ft



# def main(page: ft.Page):
#     page.title = 'Minha primeira aplicação flet'
#     page.add(

#         ft.ElevatedButton('Click', bgcolor = "#6E0808"),
#         ft.Text('Bem vindo a minha aplicação Flet')
        
#     )

#     ft.Column(
#         controls={
#              ft.ElevatedButton('Click', bgcolor = "#000000"),
#             ft.Text('Bem vindo a minha aplicação Flet')
#         }
#     )

# ft.app(target=main)

# def main(page: ft.Page):
#     nome = ft.TextField(label="Nome", width=300)
#     sobrenome = ft.TextField(label="Sobrenome", width=300)
#     email = ft.TextField(label="Email", width=300)
#     genero = ft.Dropdown(
#         label="Gênero",
#         options=[
#             ft.dropdown.Option("Masculino"),
#             ft.dropdown.Option("Feminino"),
#             ft.dropdown.Option("Outro"),
#         ],
#         width=300,
#     )
#     termos = ft.Checkbox(label="Aceito os termos e condições")

#     def enviar_formulario(e):
#         if not termos.value:
#             page.snack_bar = ft.SnackBar(ft.Text("Você precisa aceitar os termos."))
#             page.snack_bar.open = True
#             page.update()
#             return
#         print(f"Nome: {nome.value}, Email: {email.value}")
#         page.snack_bar = ft.SnackBar(ft.Text("Cadastro enviado com sucesso!"))
#         page.snack_bar.open = True
#         page.update()

#     page.add(
#         ft.Column([
#             ft.Row([nome, sobrenome]),
#             email,
#             genero,
#             termos,
#             ft.ElevatedButton("Enviar", on_click=enviar_formulario),
#         ], spacing=15)
#     )

# ft.app(target=main)

def main(page: ft.Page):
    tarefas = []

    def adicionar_tarefa(e):
        if campo_tarefa.value.strip() != "":
            nova_tarefa = ft.Text(campo_tarefa.value)
            remover_btn = ft.ElevatedButton("Remover", on_click=lambda e, t=nova_tarefa: remover_tarefa(t))
            concluir_btn = ft.ElevatedButton("Concluir", on_click=lambda e, t=nova_tarefa: concluir_tarefa(t))
            linha = ft.Row([nova_tarefa, concluir_btn, remover_btn])
            tarefas.append(linha)
            lista_tarefas.controls.append(linha)
            campo_tarefa.value = ""
            page.update()

    def remover_tarefa(tarefa_texto):
        lista_tarefas.controls[:] = [linha for linha in lista_tarefas.controls if tarefa_texto not in linha.controls]
        page.update()

    def concluir_tarefa(tarefa_texto):
        tarefa_texto.style = ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH)
        page.update()

    campo_tarefa = ft.TextField(label="Nova Tarefa")
    botao_adicionar = ft.ElevatedButton("Adicionar", on_click=adicionar_tarefa)
    lista_tarefas = ft.Column()

    page.add(ft.Row([campo_tarefa, botao_adicionar]), lista_tarefas)

ft.app(target=main)