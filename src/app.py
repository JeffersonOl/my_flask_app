from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def main():
    return '''
    <h2>EnerSight Ecuador - Echo Service</h2>
    <form action="/echo_user_input" method="POST">
        <input name="user_input" placeholder="Ingrese dato de ARCONEL">
        <input type="submit" value="Enviar">
    </form>
    '''

@app.route("/echo_user_input", methods=["POST"])
def echo_input():
    input_text = request.form.get("user_input", "")
    return "Usted ingresó al sistema: " + input_text
