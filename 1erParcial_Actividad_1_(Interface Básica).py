import flet as ft

def main(page: ft.Page):
    page.title = "Trolli Board"
    page.bgcolor = "#AAB7BD"
    page.padding = 0
    page.scroll = "auto"

    # --- Appbar ---
    top_bar = ft.Container(
        bgcolor="#2196F3",
        height=60,
        padding=ft.padding.only(left=25, right=25),
        alignment=ft.alignment.center_left,
        content=ft.Row(
            [
                ft.Text("#", size=26, color="black"),
                ft.Text(
                    "Trolli",
                    size=30,
                    color="black",
                    weight=ft.FontWeight.BOLD,
                    font_family="Arial Rounded MT Bold",
                ),
                ft.Container(expand=True),
                ft.Icon(ft.Icons.MORE_HORIZ, color="grey")
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
    )

    # --- Sidebar ---
    sidebar = ft.Container(
        width=260,
        bgcolor="#607D8B",
        padding=ft.padding.symmetric(horizontal=20, vertical=25),
        height=page.window.height,
        content=ft.Column(
            [
                ft.Text("Workspace", size=17, weight=ft.FontWeight.BOLD, color="white"),
                ft.Divider(height=15, color="#78909C"),
                ft.Row(
                    [
                        ft.Icon(ft.Icons.BOOKMARK, color="white70", size=20),
                        ft.Text("Boards", color="white70", size=15),
                    ],
                    alignment=ft.MainAxisAlignment.START,
                ),
                ft.Row(
                    [
                        ft.Icon(ft.Icons.PERSON, color="white70", size=20),
                        ft.Text("Members", color="white70", size=15),
                    ],
                    alignment=ft.MainAxisAlignment.START,
                ),
                ft.Divider(height=20, color="#78909C"),
                ft.Container(
                    bgcolor="#CFD8DC",
                    border_radius=30,
                    padding=ft.padding.symmetric(horizontal=15, vertical=8),
                    content=ft.Row(
                        [
                            ft.Icon(ft.Icons.ARROW_RIGHT, color="black"),
                            ft.Text("My First Board", color="black", weight=ft.FontWeight.BOLD),
                        ]
                    ),
                ),
            ],
            alignment=ft.MainAxisAlignment.START,
            spacing=10,
        ),
    )

    # --- Cards ---
    def card_column(title, color, card_list):
        return ft.Container(
            width=280,
            bgcolor=color,
            border_radius=8,
            padding=ft.padding.symmetric(horizontal=15, vertical=12),
            shadow=ft.BoxShadow(blur_radius=4, color="#999999", offset=ft.Offset(1, 2)),
            content=ft.Column(
                [
                    ft.Text(title, size=18, weight=ft.FontWeight.BOLD, color="black"),
                    ft.Container(
                        padding=ft.padding.only(top=5, bottom=5),
                        content=ft.TextField(
                            hint_text="new card name",
                            height=42,
                            border_color="black",
                            border_radius=6,
                            text_size=14,
                        ),
                    ),
                    ft.Row(
                        [
                            ft.Icon(ft.Icons.ADD, color="#2196F3", size=20),
                            ft.Text("add card", color="#B0BEC5", size=14),
                        ],
                        spacing=5,
                    ),
                    ft.Column(card_list, spacing=10)
                ],
                spacing=10,
            ),
        )

    def task_card(label):
        return ft.Container(
            bgcolor="#ECEFF1",
            border_radius=10,
            padding=ft.padding.symmetric(horizontal=10, vertical=8),
            content=ft.Row(
                [
                    ft.Checkbox(value=False),
                    ft.Text(label, size=15, color="black"),
                ],
                alignment=ft.MainAxisAlignment.START,
            ),
        )

    doing_cards = [task_card("Testing new Flet")]
    done_cards = [task_card("Released Flet")]

    # --- Board area ---
    board_area = ft.Row(
        [
            ft.Container(
                width=40,
                height=40,
                bgcolor="#90A4AE",
                border_radius=20,
                alignment=ft.alignment.center,
                content=ft.Icon(ft.Icons.ARROW_BACK, color="white"),
            ),
            card_column("Doing", "#FFF176", doing_cards),
            card_column("Done", "#81C784", done_cards),
        ],
        alignment=ft.MainAxisAlignment.START,
        spacing=20,
        vertical_alignment=ft.CrossAxisAlignment.START,
    )

    # --- Body ---
    body = ft.Row(
    [
        sidebar,
        ft.Container(expand=True, padding=ft.padding.only(top=20, left=20, right=20), content=board_area),
    ],
    vertical_alignment=ft.CrossAxisAlignment.START,
    )


    page.add(
        ft.Column(
            [top_bar, body],
            spacing=0,
        )
    )

ft.app(target=main)