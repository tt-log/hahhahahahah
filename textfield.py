import flet as ft

def main(page: ft.Page):
   def on_click_btn(e):
       nome = nome_input.value
       idade = idade.value
       page.add(ft.Text(f"Olá {nome}, você tem {idade} anos!"))
   nome_input = ft.TextField(label="Nome", hint_text="Digite seu nome")
   idade = ft.TextField(label="Idade", hint_text="Digite sua idade")
   botao = ft.Button ("enviar", on_click= on_click_btn)
       page.add(botao)
       page.add(nome_input, idade)
if __name__ == "__main__":    
    ft.run(main) 