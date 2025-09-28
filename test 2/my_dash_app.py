import subprocess
import dash
from dash import html

# Define Dash app
app = dash.Dash(__name__)

# Define layout
app.layout = html.Div([
    html.H1("Running test8.py, v_test_1.py, and Time_code.py and final_2.py"),
    html.Button("Run Scripts", id="run-button"),
    html.Div(id="output-div")
])

# Define callback to run scripts
@app.callback(
    dash.dependencies.Output("output-div", "children"),
    [dash.dependencies.Input("run-button", "n_clicks")]
)
def run_scripts(n_clicks):
    if n_clicks:
        subprocess.run(["python", "test8.py"], capture_output=True, text=True)
        subprocess.run(["python", "v_test_1.py"], capture_output=True, text=True)
        subprocess.run(["python", "Time_code.py"], capture_output=True, text=True)
        subprocess.run(["python", "final_2.py"], capture_output=True, text=True)

        return "Scripts executed successfully!"

# Run the app
if __name__ == '__main__':
    app.run_server(debug=True)
