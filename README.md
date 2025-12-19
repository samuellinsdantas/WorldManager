# WorldManager - Gerenciador de Países e Pessoas

Este é um aplicativo web Flask para gerenciar Países e Pessoas, demonstrando uma implementação completa de CRUD com um relacionamento de um para muitos e lógica de negócio automatizada.

## Entidades

### País (Country)
- **Atributos**: `id`, `nome`, `pib`, `população`.
- **Relacionamento**: Um País pode ter várias Pessoas.
- **Lógica Automática**: A população do país é atualizada automaticamente quando pessoas são adicionadas, removidas ou mudam de país.

### Pessoa (Person)
- **Atributos**: `id`, `nome`, `idade`, `ocupação`, `country_id`.
- **Relacionamento**: Uma Pessoa pertence a um País.

## Arquitetura

O projeto segue uma arquitetura em camadas para separação de responsabilidades:
- **Models**: Modelos SQLAlchemy definindo o esquema do banco de dados.
- **Repositories**: Camada de acesso a dados abstraindo operações de banco de dados.
- **Services**: Camada de lógica de negócio (gerencia a atualização automática da população).
- **Routes (Blueprints)**: Camada de apresentação lidando com requisições HTTP.

## Como Executar

1.  **Configurar Ambiente**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # No Windows: venv\Scripts\activate
    pip install flask flask-sqlalchemy
    ```

2.  **Popular Banco de Dados (Opcional)**:
    O script `seed.py` limpa o banco e adiciona dados iniciais em português.
    ```bash
    python seed.py
    ```

3.  **Executar o Aplicativo**:
    ```bash
    python run.py
    ```

4.  **Acessar**:
    Abra o navegador em `http://127.0.0.1:5000`.

## Desenvolvedor
**Samuel Lins**
- [GitHub](https://github.com/samuellinsdantas)
