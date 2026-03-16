from flask import Flask
from datetime import datetime

app = Flask(__name__)



@app.route('/data/<data_recebida>')
def recebida(data_recebida):
    data_atual = (datetime.strptime(data_recebida, '%d-%m-%Y')).date()
    agora_today = (datetime.today()).date()
    if data_atual > agora_today:
        var_situacao = f'Futuro {data_atual}'
    elif data_atual < agora_today:
        var_situacao = f'Passado {data_atual}'
    else:
        var_situacao = f'Presente {data_atual}'


    dia = (data_atual - agora_today)
    ano = (data_atual.year - agora_today.year)
    mes = ((data_atual.month - agora_today.month)+(12 * ano))
    print(f'Tentando: {dia}')
    print(f'Tentando_mes: {mes}')
    print(f'Tentando_ano: {ano}')


    dados = {
        "situacao": var_situacao,
        "dias_diferenca":abs(dia),
        "mes_diferenca":abs(mes),
        "ano_diferenca":abs(ano)
    }


if __name__ == "__main__":
    app.run(debug=True, port=5003)




