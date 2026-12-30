from flask import Flask, render_template

app = Flask(__name__, static_folder="public/static", static_url_path="/static")

projetos = [
    {
        "titulo": "Control Financy",
        "descricao": "Controle financeiro com React e Supabase. Clique e teste a demonstração.",
        "link": "https://control-financy-demo.vercel.app",
        "imagem": "control-financy.png",
    },
    {
        "titulo": "Link bio",
        "descricao": "Cartão de visitas pessoal online.",
        "link": "https://leonardops.github.io/projetoDevLinks/",
        "imagem": "linkbio.png",
    },
]


@app.route("/")
def home():
    return render_template("index.html", projetos=projetos)


if __name__ == "__main__":
    app.run(debug=True)