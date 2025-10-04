# Faça um programa que lê uma matrícula (texto) com 4 dígitos e
# mostra essa matrícula com 7 dígitos, preenchidos com zero.
# Ex: matrícula = 9038
# Saída na tela: 0009038


vmatricula = input('Digite sua matrícula: ')

full_matricula = '000' + vmatricula

print('Sua matrícula: ' + full_matricula)