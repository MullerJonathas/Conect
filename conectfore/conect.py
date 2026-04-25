import random
import time

tabuleiro =[[0 for _ in range (6)] for _ in range (7)]

def jogar(coluna, jogador):
    if 0 in tabuleiro[coluna]:
        index_vazio = tabuleiro[coluna].index(0)
        tabuleiro[coluna][index_vazio] = jogador
    else:
        print("Coluna cheia. Escolha outra coluna.")

jogar(3, 1)
jogar(3, 2)        

for r in range(5, -1, -1):
    print([tabuleiro[c][r] for c in range(7)])       

tabuleiro =[
    [1, 0, 0, 0, 0, 0],
    [2, 1, 0, 0, 0, 0], 
    [0, 0, 0, 0, 0, 0], 
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0], 
    [0, 0, 0, 0, 0, 0], 
    [0, 0, 0, 0, 0, 0]
]
def exibir_tabuleiro(tab):
    colunas = len(tab)
    linhas = len(tab[0])
    print("\n  LIGUE 4")
    for r in range(linhas-1, -1, -1):
        linha_visual = ""
        for c in range(colunas):
            peça = tab[c][r]
            simbolo = "." if peça == 0 else ("x" if peça == 1 else "0")
            linha_visual += simbolo + " "
        print(f"| {linha_visual}|")
        for c in range(colunas):
            peca = tab[c][r]
            simbolo = "." if peca == 0 else ("X" if peca == 1 else "O")
            linha_visual += simbolo + " "
        print(f"| {linha_visual}|")
    
    print("-" * (colunas * 2 + 3))
    print("  " + " ".join(map(str, range(colunas))))
       
       



