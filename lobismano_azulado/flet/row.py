import flet as ft

def main(page: ft.Page):
    linha = ft.Row(
        controls=[
            ft.Button("Esquerda"),
            ft.Button("Meio"),
            ft.Button("Direita")
        ]
    )

    page.add(linha)

if __name__ == "__main__":
    ft.run(main)