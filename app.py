from shiny import App, render, ui

app_ui = ui.page_fluid(
ui.input_slider("n", "点我改变 n", min=10, max=100, value=30),
    ui.output_text("txt")
)

def server(input, output, session):
    @output
    @render.text
    def txt():
        return f"当前 n ={input.n()}"

app = App(app_ui, server)