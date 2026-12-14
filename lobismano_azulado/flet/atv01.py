import flet as ft

def main(page: ft.Page):

    def on_click_btn(e):
        nome = nome_input.value
        idade_value = idade.value
        page.add(ft.Text(f"Olá, {nome}! Você tem {idade_value} anos."))

    nome_input = ft.TextField(label="Nome", hint_text="Digite o seu nome")
    idade = ft.TextField(label="Idade", hint_text="Digite a sua idade")
    botao = ft.Button("Enviar", on_click=on_click_btn)

    page.add(nome_input, idade, botao)

if __name__ == "__main__":
    ft.run(main)