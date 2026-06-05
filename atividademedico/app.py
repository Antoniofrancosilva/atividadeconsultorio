from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods = ['GET', 'POST'])
def painel():
    dados_especialidades = {
        "Cardiologia": [
            {"nome": "Dr. André Souza", "crm": "CRM/MG 18432", "planos": ["Unimed", "Amil", "SulAmérica"]},
            {"nome": "Dra. Fernanda Melo", "crm": "CRM/MG 22105", "planos": ["Bradesco Saúde", "Unimed"]},
        ],
        "Pediatria": [
            {"nome": "Dra. Carla Nunes", "crm": "CRM/MG 15780", "planos": ["Unimed", "Hapvida", "Amil"]},
            {"nome": "Dr. Lucas Ribeiro", "crm": "CRM/MG 31209", "planos": ["SulAmérica", "NotreDame"]},
        ],
        "Dermatologia": [
            {"nome": "Dra. Juliana Costa", "crm": "CRM/MG 29801", "planos": ["Amil", "Bradesco Saúde"]},
        ],
    }
    categoria_selecionada = None
    erro = None
    
    if request.method == 'POST':
        categoria_selecionada = request.form.get('cat_selecionada')
        
        if categoria_selecionada in dados_especialidades:
            categoria_selecionada = dados_especialidades[categoria_selecionada]
        else:
            erro = f"A especialidade '{categoria_selecionada}'nâo foi localizada no sistema"
            
    return render_template('painel.html', categoria = categoria_selecionada, erro = erro)       


if __name__ == '__main__':
    app.run(debug=True)


