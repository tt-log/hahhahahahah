import flet as ft
def main(page: ft.Page):
    texto = ft.Text("Olá, Flet", 
                    size=50, 
                    color="#CC3399", 
                    weight=ft.FontWeight.BOLD, 
                    italic=True, 
                    font_family="lucida sans unicode", 
                    width=400, 
                    text_align=ft.TextAlign.CENTER)
    botao = ft.Button("Ok")
    page.controls.append(texto)
    page.controls.append(botao)
    page.update()
    
if __name__ == "__main__":
    ft.run(main)
