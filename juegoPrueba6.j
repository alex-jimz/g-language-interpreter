NB. Més proves amb funcions
NB. list of primes between (0, 500)
primes =: 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97 101 103 107 109 113 127 131 137 139 149 151 157 163 167 173 179 181 191 193 197 199 211 223 227 229 233 239 241 251 257 263 269 271 277 281 283 293 307 311 313 317 331 337 347 349 353 359 367 373 379 383 389 397 401 409 419 421 431 433 439 443 449 457 461 463 467 479 487 491 499
total_primes =: # primes

NB. function that checks if the number is a prime smaller than 500
isPrime =: +/ @: primes = ]
isPrime 7
isPrime 101
isPrime 400
isPrime 499

NB. function that given p_n < 500 (the n-th prime), return n
index =: (i. total_primes) + 1
primeToN =: index #~ ] @: primes = ]
primeToN 7
primeToN 101
primeToN 499

NB. function that given n, returns p_n ,the n-th prime (only for p_n < 500)
nToPrime =: primes {~ ] @: 1 -~ ]
nToPrime 4
nToPrime 26
nToPrime 95

NB. since those functions are the inverse of each other, test it
identity =: primeToN @: nToPrime
identity 11
identity 56
identity 70

NB. identity only works with numbers smaller than total_primes
total_primes            NB. is 95
identity 100            NB. does not work, gives error
