import flet as ft

# def main(page: ft.Page):
#     page.title = 'Aplicação flet, aula2'

#     tema = ft.Theme(
#         color_scheme=ft.ColorScheme(
#             primary=ft.Colors.RED
#         ),
#         # elevated_button_theme=ft.ButtonTheme.color_scheme()
#     )

#     page.theme = tema

#     page.add(
#         ft.Text('Texto de teste para a minha aplicação flet'),
#         ft.ElevatedButton(text='Button')
#     )


# ft.app(target= main)




# def main(page: ft.Page):
#     page.title = 'Aplicação flet, aula2'


#     tema = ft.Theme(
#         color_scheme=ft.ColorScheme(
#             primary=ft.Colors.RED
#         ),
#         # elevated_button_theme=ft.ButtonTheme.color_scheme()
#     )

#     page.theme = tema
#     # pode ser usado o ft.color para as cores ft.fontweight para o peso
#     page.add(
#         #atividade 1
#         # ft.Text('Texto de teste para a minha aplicação flet', color='RED100', size= 20, weight= "bold" ),
#         # ft.Text('Segundo texto para teste', color='BLUE100', size= 15, weight= "bold"),
#         # ft.Text('Terceiro texto para teste', color='YELLOW100', size= 16, weight= "bold"),

#         #atividade 2
#         ft.ElevatedButton(text='Button1',icon_color= ft.Colors.DEEP_PURPLE_200,url='https://flet.dev/', bgcolor= ft.Colors.BLACK38,
#                           style=ft.ButtonStyle(text_style=ft.TextStyle(size=24),shape= ft.RoundedRectangleBorder(radius=1)),),
#         ft.ElevatedButton(text='Button2',icon_color= ft.Colors.INDIGO_800,url='https://flet.dev/', bgcolor= ft.Colors.BROWN_700,
#                           style=ft.ButtonStyle(text_style=ft.TextStyle(size=15), shape= ft.RoundedRectangleBorder(radius=2))),
#         ft.ElevatedButton(text='Button3',icon_color= ft.Colors.GREY_300,url='https://flet.dev/', bgcolor= ft.Colors.GREEN_50,
#                           style=ft.ButtonStyle(text_style=ft.TextStyle(size=20),shape= ft.RoundedRectangleBorder(radius=3)))
#         )


# ft.app(target= main)


# atividade 3

# def main(page: ft.Page):
#     nome = ft.TextField(label="Nome", width=300, color=ft.Colors.BLUE_GREY_600, bgcolor= ft.Colors.RED_300)
#     sobrenome = ft.TextField(label="Sobrenome", width=300, color=ft.Colors.BROWN_300, bgcolor= ft.Colors.ORANGE_300)
#     email = ft.TextField(label="Email", width=300, color=ft.Colors.AMBER_700, bgcolor= ft.Colors.YELLOW_400)
#     senha = ft.TextField(label="Senha",password=True, width=300, color=ft.Colors.AMBER_700, bgcolor= ft.Colors.PURPLE_300)
#     page.add(nome,sobrenome,email,senha,
#              ft.ElevatedButton(text='Button3',icon_color= ft.Colors.BLACK, bgcolor= ft.Colors.GREEN_50,
#                           style=ft.ButtonStyle(text_style=ft.TextStyle(size=20),shape= ft.RoundedRectangleBorder(radius=1))))
    


# ft.app(target= main)


# Atividade 4

def main(page: ft.Page):
    page.title = 'Aplicação flet, aula2'

    tema = ft.Theme(
        color_scheme=ft.ColorScheme(
            primary=ft.Colors.RED,
            secondary=ft.Colors.BLACK
        ),
        # elevated_button_theme=ft.ButtonTheme.color_scheme()
    )

    page.theme = tema

    page.add(
        ft.Text('Texto de teste para a minha aplicação flet'),
        ft.ElevatedButton(text='Button')
    )


ft.app(target= main)
