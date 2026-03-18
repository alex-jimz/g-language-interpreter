NB. Operacions diverses: concatenació, mida, identitat, i., swap, folds

NB. Concatenació:
1 , 2 3       NB. resultat: 1 2 3
4 5 , 6 7     NB. resultat: 4 5 6 7
(8 9 , 10 11) NB. resultat: 8 9 10 11

NB. Mida (#):
# 12 13 14    NB. resultat 3
1 0 1 # 21 22 23 24  NB. mask: 1 0 1 applied → 21 23

NB. Identitat (]):
] 42         NB. resultat: 42
] 3 2 1      NB. resultat: 3 2 1

NB. Naturals (i.):
i. 5         NB. resultat: 0 1 2 3 4

NB. Swap d’operands (~):
2 -~ 5 1    NB. 5 1 - 2 2 = 3 _1

NB. Fold (+/):
+ / 1 2 3    NB. 6
* / 2 3 4    NB. 24

NB. binOp :
+ : 2 3 4    NB. 2 3 4 + 2 3 4 = 4 6 8
* : 3 2 1    NB. 3 2 1 * 3 2 1 = 9 4 1

NB. Indexació
0 2 { 2 3 4   NB. resultat: 2 4
1 3 { i. 5    NB. (0 1 2 3 4)[0,1,2] = 1 3

