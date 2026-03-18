NB. Definició i ús de funcions

NB. Funcions bàsiques:
square =: *:                         NB. quadrat
sum_all =: +/                        NB. suma plegada
prod_all =: */                       NB. producte plegat
inc =: 1 + ]                         NB. increment
sum_inc =: +/ @: inc @: i.           NB. suma dels primers n naturals incrementats
mod2 =: 2 | ]                        NB. residu per 2
eq0 =: 0 = ]                         NB. igual a zero
even =: eq0 @: mod2                  NB. detecta parells
factorial =: */ @: 1 , ] @: inc @: i.        NB. factorial


NB. Proves:
square 2 3 4                         NB. resultat: 4 9 16
sum_all 1 2 3 4                      NB. resultat: 10
prod_all 1 2 3 4                     NB. resultat: 24
inc 5                                NB. resultat: 6
sum_inc 3                            NB. i. 3 → 0 1 2; inc → 1 2 3; suma → 6
even 1 2 3 4                         NB. resultat: 0 1 0 1
factorial 0                          NB. resultat: 1
factorial 1                          NB. resultat: 1
factorial 5                          NB. resultat: 120
