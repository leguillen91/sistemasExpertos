<<<<<<< HEAD
#ACTIVIDAD 3 Interface en Flet usando Cards
import flet as ft

def main(page: ft.Page):
    page.scroll = ft.ScrollMode.AUTO
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.title_bar_hidden = True  # Oculta la barra de titulo default del OS
    page.window.frameless = True         # Quita el marco de la ventana
    page.bgcolor = "transparent"         # Bg transparente
    page.window.bgcolor = ft.Colors.TRANSPARENT  # ventana transparente
    page.window.min_height = 800
    page.window.min_width = 1200

    page.update()

    app_container = ft.Container(
        content=ft.Row(
            controls=[
                ft.Column(controls=[
                    ft.WindowDragArea( #componente arrastrable para mover la ventana en la pantalla
                        ft.Container(
                            content=ft.Icon(ft.Icons.GRID_VIEW_ROUNDED, color="orange", size=50),
                            bgcolor=ft.Colors.TRANSPARENT,
                        )
                    ),
                    ft.Column(controls=[ft.IconButton(icon=ft.Icons.AUTO_AWESOME_MOSAIC_ROUNDED, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.IconButton(icon=ft.Icons.LIGHTBULB_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.IconButton(icon=ft.Icons.MUSIC_NOTE_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.IconButton(icon=ft.Icons.KEY_ROUNDED, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.IconButton(icon=ft.Icons.SHIELD_MOON_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.IconButton(icon=ft.Icons.NOTIFICATIONS_NONE_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30,),]),
                    ft.Column(controls=[ft.IconButton(icon=ft.Icons.EXIT_TO_APP, icon_color=ft.Colors.BLACK, icon_size=30, on_click=lambda e: page.window.close()),
                                        ft.IconButton(icon=ft.Icons.SETTINGS, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.Container(content=ft.Image(src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ4YreOWfDX3kK-QLAbAL4ufCPc84ol2MA8Xg&s"), 
                                                     border_radius=20,
                                                     width=50, height=50)]),
                ], width=60, alignment=ft.MainAxisAlignment.SPACE_BETWEEN, horizontal_alignment=ft.CrossAxisAlignment.START),               
                ft.Column(controls=[
                    ft.ResponsiveRow(controls=[
                        ft.Container(content=ft.Column(
                            #Contenido primer container fila superior

                        ), col=8, border_radius=20, bgcolor=ft.Colors.AMBER),#cambiar background de los containers segun sea necesario
                        ft.Container(content=ft.Column(
                            #Contenido segundo container fila superior
                            
                        ), col=4, border_radius=20, bgcolor=ft.Colors.RED),#cambiar background de los containers segun sea necesario
                    ], expand=True),
                    ft.ResponsiveRow(controls=[
                        ft.Container(content=ft.Column(
                            #Contenido primer container fila inferior
                            
                        ), col=6, border_radius=20, bgcolor=ft.Colors.BLACK),#cambiar background de los containers segun sea necesario
                        ft.Container(content=ft.Column(
                            #Contenido segundo container fila inferior
                            
                        ), col=3, border_radius=20, bgcolor=ft.Colors.PURPLE),#cambiar background de los containers segun sea necesario
                        ft.Container(content=ft.Column(
                            #Contenido tercer container fila inferior
                            
                        ), col=3, border_radius=20, bgcolor=ft.Colors.YELLOW), #cambiar background de los containers segun sea necesario
                    ], expand=True),
                ], expand=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        border_radius=20,
        bgcolor=ft.Colors.WHITE, 
        padding=30,
        width=1200,
        height=800,
    )

    page.window.width = app_container.width + app_container.padding
    page.window.height = app_container.height + app_container.padding #ancho y alto de la ventana igual al del container principal
    page.window.resizable = False #tamaño de la ventana fijo, no se puede cambiar
    page.add(app_container)

    

# Llamar a Funcion Main para ejecutar su contenido
ft.app(target=main)
=======
#ACTIVIDAD 3 Interface en Flet usando Cards
import flet as ft

def main(page: ft.Page):
    page.scroll = ft.ScrollMode.AUTO
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.title_bar_hidden = True  # Oculta la barra de titulo default del OS
    page.window.frameless = True         # Quita el marco de la ventana
    page.bgcolor = "transparent"         # Bg transparente
    page.window.bgcolor = ft.Colors.TRANSPARENT  # ventana transparente
    page.window.min_height = 800
    page.window.min_width = 1200

    page.update()

    app_container = ft.Container(
        content=ft.Row(
            controls=[
                ft.Column(controls=[
                    ft.WindowDragArea( #componente arrastrable para mover la ventana en la pantalla
                        ft.Container(
                            content=ft.Icon(ft.Icons.GRID_VIEW_ROUNDED, color="orange", size=50),
                            bgcolor=ft.Colors.TRANSPARENT,
                        )
                    ),
                    ft.Column(controls=[ft.IconButton(icon=ft.Icons.AUTO_AWESOME_MOSAIC_ROUNDED, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.IconButton(icon=ft.Icons.LIGHTBULB_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.IconButton(icon=ft.Icons.MUSIC_NOTE_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.IconButton(icon=ft.Icons.KEY_ROUNDED, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.IconButton(icon=ft.Icons.SHIELD_MOON_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.IconButton(icon=ft.Icons.NOTIFICATIONS_NONE_OUTLINED, icon_color=ft.Colors.BLACK, icon_size=30,),]),
                    ft.Column(controls=[ft.IconButton(icon=ft.Icons.EXIT_TO_APP, icon_color=ft.Colors.BLACK, icon_size=30, on_click=lambda e: page.window.close()),
                                        ft.IconButton(icon=ft.Icons.SETTINGS, icon_color=ft.Colors.BLACK, icon_size=30,),
                                        ft.Container(content=ft.Image(src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ4YreOWfDX3kK-QLAbAL4ufCPc84ol2MA8Xg&s"), 
                                                     border_radius=20,
                                                     width=50, height=50)]),
                ], width=60, alignment=ft.MainAxisAlignment.SPACE_BETWEEN, horizontal_alignment=ft.CrossAxisAlignment.START),               
                ft.Column(controls=[
                    ft.ResponsiveRow(controls=[
                        ft.Container(content=ft.Column(
                            #Contenido primer container fila superior

                        ), col=8, border_radius=20, bgcolor=ft.Colors.AMBER),#cambiar background de los containers segun sea necesario
                        ft.Container(content=ft.Column(
                            #Contenido segundo container fila superior
                            
                        ), col=4, border_radius=20, bgcolor=ft.Colors.RED),#cambiar background de los containers segun sea necesario
                    ], expand=True),
                    ft.ResponsiveRow(controls=[
                        ft.Container(content=ft.Column(
                            #Contenido primer container fila inferior
                            
                        ), col=6, border_radius=20, bgcolor=ft.Colors.BLACK),#cambiar background de los containers segun sea necesario
                        ft.Container(content=ft.Column(
                            #Contenido segundo container fila inferior
                            
                        ), col=3, border_radius=20, bgcolor=ft.Colors.PURPLE),#cambiar background de los containers segun sea necesario
                        ft.Container(content=ft.Column(
                            #Contenido tercer container fila inferior
                            
                        ), col=3, border_radius=20, bgcolor=ft.Colors.YELLOW), #cambiar background de los containers segun sea necesario
                    ], expand=True),
                ], expand=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER)
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        border_radius=20,
        bgcolor=ft.Colors.WHITE, 
        padding=30,
        width=1200,
        height=800,
    )

    page.window.width = app_container.width + app_container.padding
    page.window.height = app_container.height + app_container.padding #ancho y alto de la ventana igual al del container principal
    page.window.resizable = False #tamaño de la ventana fijo, no se puede cambiar
    page.add(app_container)

    

# Llamar a Funcion Main para ejecutar su contenido
ft.app(target=main)
>>>>>>> 3adef3cf66146859598e0bea2927279788ddd497
