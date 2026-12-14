import flet as ft
def main(page: ft.Page):
    linha = ft.Row(
       controls=[
        ft.Button("esquerda"),
        ft.Button("meio"),
        ft.Button("direita")
       ],
    
    )
page.add(linha)

if __name__ == "__main__":
ft.run(main)
