import flet as ft

def main(page: ft.Page):
    page.title = "Olá Mundo INFO3A"
    page.window_width = 300
    page.window_height = 300
    page.window.resizable = False

    text = ft.Text("Olá Mundo!", size=30, color= "Blue")
    page.add(text)
if __name__ == "__main__":
    ft.run(main)