from flask import Flask, render_template, request, redirect


app = Flask(__name__)

estoque = []

@app.route("/")
def index():
    total_geral = sum(p['total_item'] for p in estoque)
    return render_template("index.html", produtos = estoque, total_geral = total_geral)

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    nome = request.form.get("nome")
    codigo = request.form.get("codigo")
    quantidade = int(request.form.get("quantidade"))
    preco = float(request.form.get("preco"))

    novo_produto = {
        "nome":nome,
        "codigo":codigo,
        "quantidade":quantidade,
        "preco":preco,
        "total_item": quantidade * preco
    }
    estoque.append(novo_produto)
    return redirect("/")

@app.route("/remover/<int:indice>")
def remover(indice):
    if 0 <= indice < len(estoque):
        estoque.pop(indice)
    return redirect("/")

@app.route("/editar/<int:indice>/<acao>")
def editar(indice, acao):
    if 0 <= indice < len(estoque):
        if acao == 'aumentar':
            estoque[indice]['quantidade'] += 1
        elif acao == 'diminuir' and estoque[indice]['quantidade'] > 0:
            estoque[indice]['quantidade'] -= 1

        estoque[indice]['total_item'] = estoque[indice]['quantidade'] * estoque[indice]['preco']
        return redirect('/')

@app.route("/")
def pesquisaProdutos():
    # Captura o termo de busca e remove espaços extras
    termo = request.args.get("busca", "").strip().lower()
    
    if termo:
        # Filtra: o termo está no nome OU o termo está no código?
        produtos_filtrados = [
            p for p in estoque 
            if termo in p['nome'].lower() or termo in str(p['codigo']).lower()
        ]
    else:
        # Se não houver busca, mostra tudo
        produtos_filtrados = estoque

    # Recalcula o resumo baseado no que está sendo exibido
    total_geral = sum(p['total_item'] for p in produtos_filtrados)
    
    return render_template("index.html", produtos=produtos_filtrados, total_geral=total_geral)



if __name__ == "__main__":
    app.run(debug=True)