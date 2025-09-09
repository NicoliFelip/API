#arquivo principal -- API
#pip install 
from flask import Flask, request, make_response, jsonify
from BD import carros
#esse módulo do Flask vai subur a API localmente
#instanciar o módulo Flask na variável app
app= Flask('carros')

#METODO 1 - VISUALIZAÇÃO DE DADOS (GET)
#1 onde ele vai fazer
#2 o que o método vai fazer

#ONDE:
@app.route('/car', methods= ['GET'])

#O QUE
def get_carros():
    return carros



#METODO 1.1 --- VISUALIZAÇÃO DE DADOS POR ID
@app.route('/car/<int:id_parametro>', methods= ['GET'])
def get_carros_id(id_parametro):
    for carro in carros:
        if carro.get('id')== id_parametro:
            return jsonify(carro)

#METODO 2- CADASTRO: CRIAR NOVOS REGISTROS/DADOS (POST)
# verificar os dados que estão sendo passados na requisião e passar na base e deixar disponível
@app.route('/car', methods=['POST'])
def criar_carro():
    carrr= request.json
    carros.append(carrr)
    return make_response(
        jsonify(
            recado= 'Carro cadastrado com sucesso.',
            car= carrr
        )
    )

#METODO 3 - DELETAR REGISTROS (DELETE)
@app.route('/car/<int:id>', methods= ['DELETE'])
def excluir_carro(id):
    for indice, carro in enumerate(carros):
        if carro.get('id')== id:
            del carros[indice]
            return jsonify(
                {'mensagem':"Carro excluído."}
            )
    

 #METODO 4 - EDITAR OS REGISTROS (PUT)   

@app.route('/car/<int:id>', methods= ['PUT'])
def editar_carro(id):
    carro_alterado= request.get_json()
    for indice, carro in enumerate(carros):
        if carro.get('id')== id:
            carros[indice].update(carro_alterado)
            return jsonify(
                carros[indice]
            )




app.run(port=5000, host='localhost', debug= True)
