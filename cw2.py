'''
Faça um programa que lê um texto que contém o nome de um arquivo

Exemplo:

ENTRADA: teste-json.js
SAÍDA: .js

ENTRADA: teste-michael-jackson.php
SAÍDA: .php

'''

vtexto = input('Insira o nome do arquivo:')

indice = vtexto.index('.')

print(vtexto[indice:])