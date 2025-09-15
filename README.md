# Dashboard de Monitoramento IoT

Este projeto é um dashboard web para visualização de dados de sensores IoT enviados para o ThingSpeak. Utiliza Python (Flask) no backend e Chart.js no frontend para exibir gráficos de **Umidade** e **Temperatura** em tempo real.

## Funcionalidades

- Visualização dos dados dos campos "Umidade" e "Temperatura" do ThingSpeak
- Filtros de período (últimas leituras, última hora, últimas 24h, etc)
- Gráficos dinâmicos e responsivos
- Interface simples e intuitiva

## Como rodar o projeto

1. **Clone o repositório:**
   ```sh
   git clone https://github.com/seu-usuario/seu-repo.git
   cd seu-repo
   ```

2. **Crie e ative um ambiente virtual:**
   ```sh
   python -m venv venv
   venv\Scripts\activate   # No Windows
   # ou
   source venv/bin/activate  # No Linux/Mac
   ```

3. **Instale as dependências:**
   ```sh
   pip install flask requests
   ```

4. **Configure sua chave do ThingSpeak:**
   - No arquivo `app.py`, substitua `'tokenaquicolocar'` pela sua chave de leitura do canal ThingSpeak.

5. **Execute o servidor:**
   ```sh
   python app.py
   ```

6. **Acesse no navegador:**
   ```
   http://localhost:5000
   ```

## Estrutura do Projeto

```
iot Rebeca/
│
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
└── .gitignore
```

## Observações

- Não suba a pasta `.venv` para o repositório. Use o `.gitignore` para ignorá-la.
- O dashboard foi desenvolvido por **Rebeca Lyra da Silva, TADS033**.

---

Sinta-se à vontade para contribuir ou adaptar este projeto!