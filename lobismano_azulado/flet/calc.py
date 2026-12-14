import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora iOS"
    page.bgcolor = ft.Colors.BLACK
    page.window.width = 350
    page.window.height = 580
    page.window.resizable = False
    page.padding = 20

    # Visor da calculadora
    visor = ft.Text(
        value="0",
        color=ft.Colors.WHITE,
        size=56,
        weight=ft.FontWeight.W_300,
        text_align=ft.TextAlign.RIGHT,
    )

    estado = {"atual": "0", "anterior": "", "operador": "", "resetar": False}

    def atualizar_visor(valor):
        visor.size = 40 if len(valor) > 8 else 56
        visor.value = valor
        page.update()

    def ao_clicar(e):
        texto = e.control.data

        if texto in "0123456789":
            if estado["atual"] == "0" or estado["resetar"]:
                estado["atual"] = texto
                estado["resetar"] = False
            else:
                estado["atual"] += texto
            atualizar_visor(estado["atual"])

        elif texto == ",":
            if estado["resetar"]:
                estado["atual"] = "0."
                estado["resetar"] = False
            elif "." not in estado["atual"]:
                estado["atual"] += "."
            atualizar_visor(estado["atual"].replace(".", ","))

        elif texto == "AC":
            estado.update({"atual": "0", "anterior": "", "operador": "", "resetar": False})
            atualizar_visor("0")

        elif texto == "+/-":
            if estado["atual"] != "0":
                if estado["atual"].startswith("-"):
                    estado["atual"] = estado["atual"][1:]
                else:
                    estado["atual"] = "-" + estado["atual"]
                atualizar_visor(estado["atual"].replace(".", ","))

        elif texto == "%":
            valor = float(estado["atual"]) / 100
            estado["atual"] = str(round(valor, 6)).rstrip("0").rstrip(".")
            atualizar_visor(estado["atual"].replace(".", ","))

        elif texto in ["÷", "×", "-", "+"]:
            estado["anterior"] = estado["atual"]
            estado["operador"] = texto
            estado["resetar"] = True

        elif texto == "=" and estado["operador"]:
            try:
                n1 = float(estado["anterior"])
                n2 = float(estado["atual"])
                op = estado["operador"]

                if op == "+": res = n1 + n2
                elif op == "-": res = n1 - n2
                elif op == "×": res = n1 * n2
                elif op == "÷": res = n1 / n2 if n2 != 0 else "Erro"

                if res == "Erro":
                    estado["atual"] = "0"
                    atualizar_visor("Erro")
                else:
                    formatado = str(round(res, 6)).rstrip("0").rstrip(".")
                    estado["atual"] = formatado
                    atualizar_visor(formatado.replace(".", ","))
                
                estado["operador"] = ""
                estado["resetar"] = True
            except Exception:
                atualizar_visor("Erro")

    def criar_botao(texto, cor_fundo, cor_texto=ft.Colors.WHITE, expandir=False):
        return ft.Container(
            content=ft.Text(texto, size=26, color=cor_texto, weight=ft.FontWeight.W_400),
            width=148 if expandir else 68,
            height=68,
            bgcolor=cor_fundo,
            border_radius=34,
            alignment=ft.Alignment.CENTER_LEFT if expandir else ft.Alignment.CENTER,
            padding=ft.Padding.only(left=26) if expandir else 0,
            data=texto,
            on_click=ao_clicar,
            ink=True,
        )

    CINZA_CLARO = "#A5A5A5"
    CINZA_ESCURO = "#333333"
    LARANJA = "#FF9F0A"

    page.add(
        ft.Column(
            controls=[
                ft.Container(
                    content=visor,
                    alignment=ft.Alignment.BOTTOM_RIGHT,
                    expand=True,
                    padding=ft.Padding.only(bottom=10),
                ),
                ft.Row([
                    criar_botao("AC", CINZA_CLARO, ft.Colors.BLACK),
                    criar_botao("+/-", CINZA_CLARO, ft.Colors.BLACK),
                    criar_botao("%", CINZA_CLARO, ft.Colors.BLACK),
                    criar_botao("÷", LARANJA),
                ], spacing=12),
                ft.Row([
                    criar_botao("7", CINZA_ESCURO),
                    criar_botao("8", CINZA_ESCURO),
                    criar_botao("9", CINZA_ESCURO),
                    criar_botao("×", LARANJA),
                ], spacing=12),
                ft.Row([
                    criar_botao("4", CINZA_ESCURO),
                    criar_botao("5", CINZA_ESCURO),
                    criar_botao("6", CINZA_ESCURO),
                    criar_botao("-", LARANJA),
                ], spacing=12),
                ft.Row([
                    criar_botao("1", CINZA_ESCURO),
                    criar_botao("2", CINZA_ESCURO),
                    criar_botao("3", CINZA_ESCURO),
                    criar_botao("+", LARANJA),
                ], spacing=12),
                ft.Row([
                    criar_botao("0", CINZA_ESCURO, expandir=True),
                    criar_botao(",", CINZA_ESCURO),
                    criar_botao("=", LARANJA),
                ], spacing=12),
            ],
            expand=True,
            spacing=12,
        )
    )

ft.run(main)
