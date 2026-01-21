from .avaliacao import Avaliacao
class Restaurante :
    restaurantes = []
    #define tudo q queremos da nossa class
    def __init__(self,nome,categoria):
        self.nome = nome.title()
        self.categoria = categoria
        self._ativo = False
        self._avaliacao = []
        Restaurante.restaurantes.append(self)
    #define aquilo q aparecera
    def __str__(self):
       return f' {self.nome} / {self.categoria} / {self.ativo} '
    # lista tudo presente nela de forma de coluna
    @classmethod
    def listar(cls):
       print('nome / categoria / status / avaliação')
       for restaurante in Restaurante.restaurantes:
          print(f'{restaurante.nome} / {restaurante.categoria} / {restaurante.ativo} / {restaurante.media}★s ')
    #caracteristica da classe
    # define o ativo e inativo      
    @property
    def ativo(self):
     return '✅'  if self._ativo == True else'❎'
    # muda a caracteristica
    def alternar(self):
       self._ativo = not self._ativo
   # coloca as avaliaçoes em uma lista
    def reavaliacao(self,cliente,nota):
     if 0 < nota <= 5:
       avaliacao = Avaliacao(cliente,nota)
       self._avaliacao.append(avaliacao)
    #caracteristica da class
    # define a média das notas e o q acontece quando n tem nenhuma
    @property
    def media(self):
       if not self._avaliacao:
          return '-'
       soma = sum(avaliacao._nota for avaliacao in self._avaliacao)
       media =round(soma/len(self._avaliacao), 1)
       return media