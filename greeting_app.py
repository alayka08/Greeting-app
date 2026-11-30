import flet as ft


def main(page: ft.Page):
    page.title = "Greeting App"
    page.padding = 30

    # Input for the user's name
    name_field = ft.TextField(label="Enter your name", width=300)

    # Text control that will show the greeting
    greeting_text = ft.Text(value="", size=20)

    # Runs when the button is clicked
    def on_greet_click(e):
        name = name_field.value.strip()
        greeting_text.value = f"Hello, {name}!"
        page.update()  # refresh the UI so the greeting appears immediately

    greet_button = ft.ElevatedButton(text="Greet Me", on_click=on_greet_click)

    # Column stacks the controls vertically
    page.add(
        ft.Column(
            controls=[name_field, greet_button, greeting_text],
            spacing=20,
        )
    )


ft.app(target=main)
