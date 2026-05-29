from app import create_app, db

# Cria a instância do aplicativo chamando a função definida no __init__.py
app = create_app()

if __name__ == "__main__":
    # O modo debug=True permite que o Flask reinicie 
    # automaticamente ao detectar mudanças no código.
    app.run(debug=True)

    