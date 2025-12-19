import flet as ft


def parse_num(text: str) -> float:
    \"\"\"Aceita números no padrão BR (vírgula) e também ponto.
    Exemplos: 1,5 -> 1.5 | 1.5 -> 1.5 | 1.234,56 -> 1234.56
    \"\"\"
    raw = (text or \"\").strip()

    if raw == \"\":
        raise ValueError(\"empty\")

    # Se tiver ponto e vírgula, assume formato BR com milhar (.) e decimal (,)
    if \".\" in raw and \",\" in raw:
        raw = raw.replace(\".\", \"\").replace(\",\", \".\")
    # Se tiver só vírgula, assume decimal com vírgula
    elif \",\" in raw:
        raw = raw.replace(\",\", \".\")
    # Se tiver só ponto, assume decimal com ponto (não remove)
    return float(raw)


def format_brl(value: float) -> str:
    # 2 casas e vírgula decimal (pt-BR)
    return f\"R$ {value:,.2f}\".replace(\",\", \"X\").replace(\".\", \",\").replace(\"X\", \".\")


def main(page: ft.Page):
    page.title = \"EcoFlex - Vantagem Combustível\"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 16

    title = ft.Text(\"Álcool x Gasolina\", size=20, weight=ft.FontWeight.BOLD)

    dist = ft.TextField(label=\"Distância (km)\", keyboard_type=ft.KeyboardType.NUMBER)
    cons_g = ft.TextField(label=\"Consumo gasolina (km/l)\", keyboard_type=ft.KeyboardType.NUMBER)
    cons_a = ft.TextField(label=\"Consumo álcool (km/l)\", keyboard_type=ft.KeyboardType.NUMBER)
    preco_g = ft.TextField(label=\"Preço gasolina (R$)\", keyboard_type=ft.KeyboardType.NUMBER)
    preco_a = ft.TextField(label=\"Preço álcool (R$)\", keyboard_type=ft.KeyboardType.NUMBER)

    msg = ft.Text(\"\", color=ft.Colors.RED_200)
    out = ft.Text(\"Preencha os campos e toque em Calcular.\", size=14)

    dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text(\"Privacidade e anúncios\"),
        content=ft.Text(
            \"Este app não exige login e não mantém histórico.\\n\"
            \"Ele exibe anúncios (AdMob) para manter o app gratuito.\"
        ),
        actions=[],
    )

    def open_dialog(e):
        dialog.open = True
        page.update()

    def close_dialog(e):
        dialog.open = False
        page.update()

    dialog.actions = [ft.TextButton(\"Fechar\", on_click=close_dialog)]
    page.dialog = dialog

    def calcular(e):
        msg.value = \"\"
        try:
            values = [dist.value, cons_g.value, cons_a.value, preco_g.value, preco_a.value]
            if any(v is None or str(v).strip() == \"\" for v in values):
                msg.value = \"Preencha todos os campos.\"
                page.update()
                return

            d = parse_num(dist.value)
            cg = parse_num(cons_g.value)
            ca = parse_num(cons_a.value)
            pg = parse_num(preco_g.value)
            pa = parse_num(preco_a.value)

            if min(d, cg, ca, pg, pa) <= 0:
                msg.value = \"Valores > 0.\"
                page.update()
                return

            custo_g = (d / cg) * pg
            custo_a = (d / ca) * pa

            if custo_g < custo_a:
                melhor = \"Gasolina\"
                economia = custo_a - custo_g
            elif custo_a < custo_g:
                melhor = \"Álcool\"
                economia = custo_g - custo_a
            else:
                melhor = \"Empate\"
                economia = 0.0

            out.value = (
                f\"Custo (Gasolina): {format_brl(custo_g)}\\n\"
                f\"Custo (Álcool): {format_brl(custo_a)}\\n\"
                f\"Mais vantajoso: {melhor}\\n\"
                f\"Economia: {format_brl(economia)}\"
            )
            page.update()

        except ValueError:
            msg.value = \"Use apenas números.\"
            page.update()

    btn = ft.ElevatedButton(\"Calcular\", on_click=calcular)

    result_card = ft.Container(
        out,
        padding=12,
        border_radius=12,
        bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.WHITE),
    )

    footer = ft.Row(
        [
            ft.TextButton(\"Privacidade\", on_click=open_dialog),
            ft.TextButton(\"Anúncios\", on_click=open_dialog),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )

    page.add(
        title,
        dist,
        cons_g,
        cons_a,
        preco_g,
        preco_a,
        btn,
        msg,
        result_card,
        ft.Divider(),
        footer,
    )


ft.app(target=main)
