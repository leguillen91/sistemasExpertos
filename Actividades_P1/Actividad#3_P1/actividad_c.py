#ACTIVIDAD 3 Interface en Flet usando Cards
import flet as ft

def main(page: ft.Page):
    page.scroll = ft.ScrollMode.AUTO
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.title_bar_hidden = True
    page.window.frameless = True
    page.bgcolor = "transparent"
    page.window.bgcolor = ft.Colors.TRANSPARENT
    page.window.min_height = 800
    page.window.min_width = 1200
    page.update()

    # Referencias para controles interactivos
    is_playing = False
    light_on = True
    
    def toggle_play(e):
        nonlocal is_playing
        is_playing = not is_playing
        play_button.icon = ft.Icons.PAUSE_ROUNDED if is_playing else ft.Icons.PLAY_ARROW_ROUNDED
        now_playing.value = "Now Playing: 🎵 Song 1" if is_playing else "Paused"
        page.update()

    def next_song(e):
        now_playing.value = "Now Playing: 🎵 Song 2"
        page.update()

    def prev_song(e):
        now_playing.value = "Now Playing: 🎵 Song 1"
        page.update()

    def change_light(e):
        intensity = int(e.control.value)
        light_label.value = f"Brightness: {intensity}%"
        # Cambiar color del icono según intensidad
        # De gris (#9CA3AF) a amarillo (#FFD700) y blanco (#FFFFFF) cuando está al máximo
        if intensity == 0:
            light_icon.color = "#9CA3AF"  # gris apagado
        elif intensity < 100:
            # Interpolación entre gris y amarillo
            def lerp(a, b, t):
                return int(a + (b - a) * t)
            t = intensity / 100
            r = lerp(156, 255, t)  # R de gris a amarillo
            g = lerp(163, 215, t)  # G de gris a amarillo
            b = lerp(175, 0, t)    # B de gris a amarillo
            light_icon.color = f"#{r:02x}{g:02x}{b:02x}"
        else:
            light_icon.color = "#FFFFFF"  # blanco máximo

        page.update()

    def toggle_light(e):
        nonlocal light_on
        light_on = not light_on
        light_switch.value = light_on
        light_slider.disabled = not light_on  # <-- Desactiva el slider si la luz está apagada
        if light_on:
            light_container.bgcolor = "#6B7280"
            light_icon.color = "#FFD700"
            light_label.color = "white"
        else:
            light_container.bgcolor = "#374151"
            light_icon.color = "#FFD70040"
            light_label.color = "#9CA3AF"
        page.update()

    app_container = ft.Container(
        content=ft.Row(
            controls=[
                # BARRA LATERAL IZQUIERDA
                ft.Column(
                    controls=[
                        ft.WindowDragArea(
                            ft.Container(
                                content=ft.Icon(ft.Icons.GRID_VIEW_ROUNDED, color="black", size=50),
                                bgcolor=ft.Colors.TRANSPARENT,
                            )
                        ),
                        ft.Column(
                            controls=[
                                ft.IconButton(icon=ft.Icons.AUTO_AWESOME_MOSAIC_ROUNDED, icon_color=ft.Colors.BLACK, icon_size=30),
                                ft.IconButton(icon=ft.Icons.LIGHTBULB_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30),
                                ft.IconButton(icon=ft.Icons.MUSIC_NOTE_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30),
                                ft.IconButton(icon=ft.Icons.KEY_ROUNDED, icon_color=ft.Colors.BLACK, icon_size=30),
                                ft.IconButton(icon=ft.Icons.SHIELD_MOON_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30),
                                ft.IconButton(icon=ft.Icons.NOTIFICATIONS_NONE_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30),
                            ]
                        ),
                        ft.Column(
                            controls=[
                                ft.IconButton(
                                    icon=ft.Icons.EXIT_TO_APP,
                                    icon_color=ft.Colors.BLACK,
                                    icon_size=30,
                                    on_click=lambda e: page.window.close()
                                ),
                                ft.IconButton(icon=ft.Icons.SETTINGS, icon_color=ft.Colors.BLACK, icon_size=30),
                                ft.Container(
                                    content=ft.Image(
                                        src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ4YreOWfDX3kK-QLAbAL4ufCPc84ol2MA8Xg&s"
                                    ),
                                    border_radius=20,
                                    width=50,
                                    height=50
                                )
                            ]
                        ),
                    ],
                    width=60,
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    horizontal_alignment=ft.CrossAxisAlignment.START
                ),

                # CONTENIDO PRINCIPAL
                ft.Column(
                    controls=[
                        # ===== FILA SUPERIOR =====
                        ft.Row(
                            controls=[
                                # CARD IZQUIERDA - Imagen + sensores
                                ft.Container(
                                    content=ft.Stack(
                                        controls=[
                                            ft.Image(
                                                src="https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=1200&q=80",
                                                fit=ft.ImageFit.COVER
                                            ),
                                            ft.Container(bgcolor="rgba(0,0,0,0.2)"),
                                            # Live indicator
                                            ft.Container(
                                                content=ft.Row([
                                                    ft.Container(width=10, height=10, bgcolor="#E63946", border_radius=50),
                                                    ft.Text("Live", color="white", size=13, weight=ft.FontWeight.BOLD)
                                                ], spacing=5),
                                                padding=ft.padding.only(left=20, top=20),
                                                alignment=ft.alignment.top_left
                                            ),
                                            # Sensores
                                            ft.Container(
                                                content=ft.Row(
                                                    controls=[
                                                        ft.Container(
                                                            content=ft.Row([
                                                                ft.Icon(ft.Icons.THERMOSTAT, color="#2D3142", size=16),
                                                                ft.Text("24°C", color="#2D3142", size=12)
                                                            ], spacing=5),
                                                            bgcolor="#FFFFFFFF",
                                                            padding=8,
                                                            border_radius=20
                                                        ),
                                                        ft.Container(
                                                            content=ft.Row([
                                                                ft.Icon(ft.Icons.WATER_DROP, color="#2D3142", size=16),
                                                                ft.Text("50%", color="#2D3142", size=12)
                                                            ], spacing=5),
                                                            bgcolor="#FFFFFFFF",
                                                            padding=8,
                                                            border_radius=20
                                                        ),
                                                        ft.Container(
                                                            content=ft.Row([
                                                                ft.Icon(ft.Icons.POWER, color="#2D3142", size=16),
                                                                ft.Text("350W", color="#2D3142", size=12)
                                                            ], spacing=5),
                                                            bgcolor="#FFFFFFFF",
                                                            padding=8,
                                                            border_radius=20
                                                        ),
                                                        ft.Container(
                                                            content=ft.Row([
                                                                ft.Icon(ft.Icons.LIGHTBULB, color="#2D3142", size=16),
                                                                ft.Text("80%", color="#2D3142", size=12)
                                                            ], spacing=5),
                                                            bgcolor="#FFFFFFFF",
                                                            padding=8,
                                                            border_radius=20
                                                        ),
                                                    ],
                                                    spacing=8
                                                ),
                                                padding=ft.padding.only(left=20, top=60),
                                                alignment=ft.alignment.top_left
                                            )
                                        ]
                                    ),
                                    border_radius=30,
                                    clip_behavior=ft.ClipBehavior.HARD_EDGE,
                                    expand=2,
                                ),

                                # CARD DERECHA - Lista de habitaciones
                                ft.Container(
                                    content=ft.Column(
                                        controls=[
                                            ft.Row(
                                                controls=[
                                                    ft.Text("Rooms", size=18, weight=ft.FontWeight.BOLD, color="#2D3142"),
                                                    ft.Icon(ft.Icons.SEARCH, color="#2D3142", size=20)
                                                ],
                                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                                            ),
                                            ft.Container(height=5),
                                            ft.Container(
                                                content=ft.Row([
                                                    ft.Icon(ft.Icons.BED, color="#2D3142", size=20),
                                                    ft.Column([
                                                        ft.Text("Bedroom", weight=ft.FontWeight.W_500, color="#2D3142", size=13),
                                                        ft.Text("4 devices", size=10, color="#6B7280")
                                                    ], spacing=0),
                                                ], spacing=10),
                                                bgcolor="#E5E7EB",
                                                padding=10,
                                                border_radius=12
                                            ),
                                            ft.Container(
                                                content=ft.Row([
                                                    ft.Icon(ft.Icons.KITCHEN, color="#2D3142", size=20),
                                                    ft.Column([
                                                        ft.Text("Kitchen", weight=ft.FontWeight.W_500, color="#2D3142", size=13),
                                                        ft.Text("2 devices", size=10, color="#6B7280")
                                                    ], spacing=0),
                                                ], spacing=10),
                                                padding=10,
                                                border_radius=12
                                            ),
                                            ft.Container(
                                                content=ft.Row([
                                                    ft.Icon(ft.Icons.WEEKEND, color="#FFFFFF", size=20),
                                                    ft.Column([
                                                        ft.Text("Living Room", weight=ft.FontWeight.W_600, color="#FFFFFF", size=13),
                                                        ft.Text("6 devices", size=10, color="#E5E7EB")
                                                    ], spacing=0),
                                                ], spacing=10),
                                                bgcolor="#2D3142",
                                                padding=10,
                                                border_radius=12
                                            ),
                                            ft.Container(
                                                content=ft.Row([
                                                    ft.Icon(ft.Icons.BATHTUB, color="#2D3142", size=20),
                                                    ft.Column([
                                                        ft.Text("Bathroom", weight=ft.FontWeight.W_500, color="#2D3142", size=13),
                                                        ft.Text("2 devices", size=10, color="#6B7280")
                                                    ], spacing=0),
                                                ], spacing=10),
                                                padding=10,
                                                border_radius=12
                                            ),
                                            ft.Container(
                                                content=ft.Icon(ft.Icons.ADD, color="white", size=20),
                                                bgcolor="#000000",
                                                padding=10,
                                                border_radius=30,
                                                alignment=ft.alignment.center
                                            )
                                        ],
                                        spacing=8
                                    ),
                                    border_radius=20,
                                    padding=15,
                                    gradient=ft.LinearGradient(
                                        begin=ft.alignment.top_center,
                                        end=ft.alignment.bottom_center,
                                        colors=["#E0E7FF", "#FDE68A"]
                                    ),
                                    expand=1,
                                ),
                            ],
                            spacing=15,
                        ),

                        ft.Container(height=0.5),

                        # ===== FILA INFERIOR =====
                        ft.Row(
                            controls=[
                                # Card 1 - Robot Vacuum
                                ft.Container(
                                content=ft.Stack(
                                     controls=[
                                    ft.Image(
                                        src="imagen.png",
                                        fit=ft.ImageFit.COVER,
                                        width=float("inf"),   # Ocupará todo el ancho
                                        height=float("inf"),  # Ocupará toda la altura
                                        expand=True           # Se expande dentro del Stack
                                    ),
                                ],
                                expand=True,  # Asegura que el Stack llene el contenedor
                            ),
                                                        border_radius=20,
                            clip_behavior=ft.ClipBehavior.HARD_EDGE,
                            expand=2,
                            padding=0,
                            height=350,
                            width=300,  # puedes agregarlo si el contenedor está en un layout fijo
                            ),

                                # Card 2 - Smart Light Control con switch
                                (light_container := ft.Container(
                                    content=ft.Column(
                                        controls=[
                                            ft.Row([
                                                ft.Text("Living Room", size=14, weight=ft.FontWeight.BOLD, color="white"),
                                                (light_switch := ft.Switch(
                                                    value=True,
                                                    active_color="#FFFFFF",
                                                    on_change=toggle_light,
                                                )),
                                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                            ft.Text("Smart Lamp", size=11, color="#E5E7EB"),
                                            ft.Container(height=5),
                                            (light_icon := ft.Icon(
                                                ft.Icons.LIGHTBULB_ROUNDED,
                                                size=60,
                                                color="#FFFFFF"
                                            )),
                                            (light_slider := ft.Slider(
                                            min=0,
                                            max=100,
                                            value=70,
                                            active_color="#FFFFFF",
                                            inactive_color="#374151",
                                            on_change=change_light,
                                            )),
                                            ft.Container(height=5),
                                            (light_label := ft.Text("Brightness: 70%", color="white", size=12)),
                                        ],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    ),
                                    bgcolor="#6B7280",
                                    border_radius=20,
                                    padding=15,
                                    expand=1,
                                    height=350,
                                )),

                                # Card 3 - Music Player
                                ft.Container(
                                    content=ft.Column(
                                        controls=[
                                            ft.Row([
                                                ft.Text("Speakers", size=14, weight=ft.FontWeight.BOLD, color="white"),
                                                ft.Icon(ft.Icons.CIRCLE, size=8, color="white"),
                                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                            ft.Text("Room", size=11, color="white70"),
                                            ft.Container(height=5),
                                            ft.CircleAvatar(
                                                foreground_image_src="https://i.pravatar.cc/100",
                                                radius=30,
                                            ),
                                            ft.Container(height=5),
                                            (now_playing := ft.Text("Now Playing: 🎵 Song 1", color="white70", size=11)),
                                            ft.Row(
                                                [
                                                    ft.IconButton(
                                                        icon=ft.Icons.SKIP_PREVIOUS_ROUNDED,
                                                        icon_color="white",
                                                        icon_size=20,
                                                        on_click=prev_song,
                                                    ),
                                                    (play_button := ft.IconButton(
                                                        icon=ft.Icons.PLAY_ARROW_ROUNDED,
                                                        icon_color="white",
                                                        icon_size=24,
                                                        on_click=toggle_play,
                                                    )),
                                                    ft.IconButton(
                                                        icon=ft.Icons.SKIP_NEXT_ROUNDED,
                                                        icon_color="white",
                                                        icon_size=20,
                                                        on_click=next_song,
                                                    ),
                                                ],
                                                alignment=ft.MainAxisAlignment.CENTER,
                                            ),
                                        ],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        spacing=3,
                                    ),
                                    bgcolor="#828185",
                                    border_radius=20,
                                    padding=15,
                                    expand=1,
                                    height=350,
                                ),
                            ],
                            spacing=15,
                        ),
                    ],
                    expand=True,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=15,
        ),
        border_radius=20,
        bgcolor=ft.Colors.WHITE,
        padding=25,
        width=1200,
        height=800,
    )
    

    page.window.width = app_container.width + app_container.padding
    page.window.height = app_container.height + app_container.padding
    page.window.resizable = False
    page.add(app_container)

ft.app(target=main)