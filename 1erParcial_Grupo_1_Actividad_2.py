import flet as ft

def main(page: ft.Page):
    page.title = "Mi PC"
    page.window_width = 500
    page.window_height = 700
    page.padding = 20
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ft.Colors.BLACK

    # --- Campos de formulario ---
    nombre = ft.TextField(label="Nombre")
    apellidos = ft.TextField(label="Apellidos")

    # --- Lista simulada de tareas ---
    tareas_simuladas = []

    # --- Contenedor para la lista de carpetas dinámicas ---
    tareas_list_column = ft.Column()

    # --- Función para actualizar dinámicamente el menú ---
    def actualizar_tareas_menu():
        tareas_list_column.controls.clear()
        for idx, item in enumerate(tareas_simuladas, start=1):
            tareas_list_column.controls.append(
                ft.ListTile(
                    title=ft.Text(item),
                    leading=ft.Icon(ft.Icons.DESCRIPTION),
                    subtitle=ft.Text(f"Actividad: {idx}")
                )
            )
        page.update()

    # --- Función para "guardar" tarea simulada ---
    def guardar_tarea(e):
        if not nombre.value or not apellidos.value:
            page.open(ft.SnackBar(ft.Text("⚠️ Por favor completa todos los campos")))
            return

        # Número de actividad consecutivo
        num_actividad = len(tareas_simuladas) + 1

        # Crear nombre dinámico de carpeta
        nombre_carpeta = f"1erParcial_{nombre.value}_{apellidos.value}_Grupo_9_Actividad_{num_actividad}"
        tareas_simuladas.append(nombre_carpeta)

        # Actualizar menú
        actualizar_tareas_menu()

        # Mostrar SnackBar
        page.open(ft.SnackBar(ft.Text(f"✅ Carpeta simulada de la Actividad {num_actividad} creada")))
        page.update()

    # --- Botón guardar ---
    boton_guardar = ft.ElevatedButton(
        "Guardar",
        icon=ft.Icons.SAVE,
        on_click=guardar_tarea
    )

    # --- Funciones visuales ---
    def crear_titulo_carpeta(texto: str) -> ft.Row:
        return ft.Row([
            ft.Icon(ft.Icons.FOLDER, color=ft.Colors.AMBER),
            ft.Text(texto, weight=ft.FontWeight.BOLD)
        ])

    def crear_nodo_con_linea(content: ft.Control, indent_level: int) -> ft.Row:
        total_padding_left = (indent_level - 1) * 30
        return ft.Row(
            controls=[
                ft.Container(width=2, bgcolor=ft.Colors.GREY_700, margin=ft.padding.only(left=total_padding_left)),
                ft.Container(expand=True, content=content)
            ],
            spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.START
        )

    # --- Menú principal ---
    menu = ft.Column(
        controls=[
            ft.ExpansionTile(
                title=crear_titulo_carpeta("Exámenes finales"),
                controls=[
                    crear_nodo_con_linea(
                        indent_level=2,
                        content=ft.ListTile(
                            title=ft.ExpansionTile(
                                title=crear_titulo_carpeta("Windows"),
                                controls=[
                                    crear_nodo_con_linea(
                                        indent_level=3,
                                        content=ft.ListTile(
                                            title=ft.ExpansionTile(
                                                title=crear_titulo_carpeta("Prácticos"),
                                                controls=[
                                                    ft.ListTile(title=ft.Text("Comprimidos"),
                                                                leading=ft.Icon(ft.Icons.DESCRIPTION),
                                                                content_padding=ft.padding.only(left=90)),
                                                    ft.ListTile(title=ft.Text("Sistemas"),
                                                                leading=ft.Icon(ft.Icons.DESCRIPTION),
                                                                content_padding=ft.padding.only(left=90)),
                                                ],
                                            ),
                                        ),
                                    ),
                                    crear_nodo_con_linea(
                                        indent_level=3,
                                        content=ft.ListTile(
                                            title=ft.ExpansionTile(
                                                title=crear_titulo_carpeta("Teóricos"),
                                                controls=[
                                                    ft.ListTile(title=ft.Text("BackUp"),
                                                                leading=ft.Icon(ft.Icons.DESCRIPTION),
                                                                content_padding=ft.padding.only(left=90)),
                                                    ft.ListTile(title=ft.Text("Comprimir"),
                                                                leading=ft.Icon(ft.Icons.DESCRIPTION),
                                                                content_padding=ft.padding.only(left=90)),
                                                    ft.ListTile(title=ft.Text("Hardware"),
                                                                leading=ft.Icon(ft.Icons.DESCRIPTION),
                                                                content_padding=ft.padding.only(left=90)),
                                                ],
                                            ),
                                        ),
                                    ),
                                ],
                            ),
                        ),
                    ),
                    crear_nodo_con_linea(
                        indent_level=2,
                        content=ft.ListTile(
                            title=ft.ExpansionTile(
                                title=crear_titulo_carpeta("Word"),
                                controls=[
                                    ft.ListTile(title=ft.Text("Pantallazos"),
                                                leading=ft.Icon(ft.Icons.DESCRIPTION),
                                                content_padding=ft.padding.only(left=60)),
                                ],
                            ),
                        ),
                    ),
                    crear_nodo_con_linea(
                        indent_level=2,
                        content=ft.ListTile(
                            title=ft.ExpansionTile(
                                title=crear_titulo_carpeta("Tareas"),
                                controls=[tareas_list_column],
                            ),
                        ),
                    ),
                ],
            ),
        ],
    )

    # --- Layout principal ---
    page.add(
        ft.Text("💻 Mi PC", size=22, weight=ft.FontWeight.BOLD),
        nombre,
        apellidos,
        boton_guardar,
        ft.Divider(),
        ft.Text("📁 Menú de Archivos", size=18, weight=ft.FontWeight.BOLD),
        menu
    )


ft.app(target=main)
