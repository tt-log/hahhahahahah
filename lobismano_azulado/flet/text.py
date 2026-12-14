import flet as ft

def main(page: ft.Page):
    pg.color = "pink"
    texto1 = ft.Text("Trabalhando com rotúlos!" bgcolor="Yellow", size=25)
    texto2 = ft.Text("INFO3A", size=30, color= "red")
    texto3 = ft.Text("Técnico em Informática", size=20, weight=ft.FontWeight.BOLD,)
    texto4 = ft.Text("Instituto federal do Amapa", size=30, italic=True, font_family="lucida sans unicode")
    page.add(texto1)
    page.add(texto2)
    page.add(texto3)
    page.add(texto4)

if __name__ == "__main__":
    ft.run(main)