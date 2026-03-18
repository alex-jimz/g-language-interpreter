NB. Prova de variables i assignació

NB. Assignació bàsica:
x =: 2 4 6    NB. x = 2 4 6
y =: 10       NB. y = 10

NB. Operacions amb variables:
x + y        NB. suma vector + escalar → 12 14 16
y * x        NB. multiplica escalar * vector → 20 40 60

NB. Reassignació:
y =: x        NB. ara y = 2 4 6
x + y         NB. suma vector + vector → 4 8 12

NB. Ús de variable en fold:
sumX =: +/ x  NB. suma plegada de x → 12
sumX          NB. resultat: 12

NB. Algunes operacions amb variables
a =: 7 7
b =: 3
c =: 1 8 9 4
d =: 3 8 19 32 100
] a , # c           NB. resultat: 7 7 , 4 = 7 7 4
b { c               NB. resultat: 3 { 1 8 9 4 = 4
</ d                NB. resultat: 1 (creixent)
,/ i. b             NB. ,/ 0 1 2 = 0 1 2
a ,~ c              NB. 1 8 9 4 , 7 7  = 1 8 9 4 7 7
c = d               NB. Error: length error