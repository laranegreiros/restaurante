from oo_modelos.restaurante import Restaurante

def main() :
    ponto_da_esfira = Restaurante('ponto da esfira', 'arabe') 
    ponto_da_esfira.reavaliacao('miku',5)
    ponto_da_esfira.reavaliacao('mob',3.5)
    ponto_da_esfira.reavaliacao('lala',5)
    para_lanches = Restaurante('pará lanches','lanches')
    açai = Restaurante('açaí','sorvetes')
    para_lanches.alternar()
    Restaurante.listar()
   
 
if __name__ == '__main__':
  main()
