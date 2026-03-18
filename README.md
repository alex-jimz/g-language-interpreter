# Práctica LP: G

**Autor:** Álex Jiménez Sanso

Este proyecto implementa un intérprete para el lenguaje G, una versión simplificada del lenguaje J, derivado de APL. G es un lenguaje funcional especializado en la manipulación de listas y operaciones matemáticas. Este intérprete está desarrollado en Python utilizando ANTLR para la gramática.

## Preparación del entorno

Para preparar el entorno y generar los archivos necesarios para el intérprete, puedes usar `make` en sistemas Unix o `build.bat` en Windows.

### Usando `make` (Unix/Linux/MacOS)

1. Asegúrate de tener `antlr4` instalado y accesible desde la línea de comandos.
2. Ejecuta el siguiente comando en la terminal:

   ```bash
   make
   ```

   Esto generará los archivos necesarios para el lexer, parser y visitor.

### Usando `build.bat` (Windows)

1. Asegúrate de tener `antlr4` instalado y accesible desde la línea de comandos.
2. Ejecuta el siguiente comando en la terminal de Windows:

   ```cmd
   build.bat
   ```

   Esto generará los mismos archivos que el comando `make`.

## Ejecución de un programa `.j`

Para ejecutar un programa escrito en el lenguaje G (extensión `.j`), utiliza el archivo `g.py` pasando el nombre del archivo como argumento:

```bash
python3 g.py programa.j
```

Por ejemplo:

```bash
python3 g.py input.j
```

El intérprete leerá el archivo, evaluará las expresiones y mostrará los resultados en la salida estándar.

Si deseas redirigir la salida a un archivo, puedes usar:

```bash
python3 g.py programa.j > salida.txt
```

En caso de no proporcionar un archivo como argumento, el intérprete entrará en modo interactivo (REPL), donde podrás escribir y evaluar expresiones directamente.

## Ejecución de juegos de prueba

El proyecto incluye varios juegos de prueba para verificar el correcto funcionamiento del intérprete. Para ejecutarlos, utiliza el script `test_runner.py`:

```bash
python3 test_runner.py
```

El script ejecutará los juegos de prueba y comparará los resultados con las salidas esperadas. Al final, mostrará un resumen indicando cuántos tests han pasado.

## Juegos de prueba

El proyecto incluye varios juegos de prueba diseñados para verificar el correcto funcionamiento del intérprete. A continuación, se describe brevemente cada uno de ellos:

1. **`juegoPrueba1.j`**:
   - Prueba operaciones aritméticas básicas y comparaciones escalares.
   - Ejemplo: suma, resta, multiplicación, divisiones, potencias y operadores relacionales (`>`, `<`, `=`, `<>`, etc.).

2. **`juegoPrueba2.j`**:
   - Prueba operaciones aritméticas y comparaciones con listas.
   - Incluye casos de listas de diferentes tamaños y errores de longitud.

3. **`juegoPrueba3.j`**:
   - Prueba operaciones avanzadas como concatenación, tamaño de listas (`#`), identidad (`]`), generación de naturales (`i.`), swap de operandos (`~`), fold (`/`), e indexación con `{`.

4. **`juegoPrueba4.j`**:
   - Prueba la asignación y re-asignación de variables.
   - Incluye operaciones con variables y su uso en folds.

5. **`juegoPrueba5.j`**:
   - Prueba la definición y uso de funciones básicas.
   - Ejemplo: funciones como `square`, `sum_all`, `prod_all`, `inc`, `even`, y `factorial`.

6. **`juegoPrueba6.j`**:
   - Prueba funciones más complejas y su composición.
   - Ejemplo: funciones para verificar números primos, obtener índices de primos, y probar identidades entre funciones.

### Detalles adicionales

Para más detalles sobre cada juego de prueba, consulta los archivos `juegoPrueba{i}.j` (donde `{i}` es el número del juego) para ver el código del programa y `test{i}.out` para ver el output esperado.

## Gramática `g.g4`

La gramática `g.g4` define las reglas sintácticas del lenguaje G utilizando ANTLR. A continuación, se describen las principales reglas y conceptos:

### Reglas principales

- **`prog`**: Representa un programa completo. Consiste en una o más líneas (`line`) seguidas del final del archivo (`EOF`).

- **`line`**: Define una línea del programa. Puede ser:
  - Una asignación (`assignment`) opcionalmente seguida de un comentario.
  - Una expresión (`expr`) opcionalmente seguida de un comentario.

- **`assignment`**: Permite asignar valores o funciones a variables.

- **`expr`**: Define expresiones que pueden incluir:
  - Literales de listas (`listLiteral`).
  - Expresiones entre paréntesis (`( expr )`)
  - Operaciones binarias (`expr binOp expr`).
  - Llamadas a funciones (`function expr`).
  - Identificadores de variables (`ID`).

- **`function`**: Representa funciones que toman listas como entrada y devuelven listas como salida. Ejemplos:
  - Funciones constantes (`listLiteral`). Aquí lo interesante sería poner `expr` en lugar de `listLiteral` para admitir mayor generalidad, pero la gramática se queja entonces de posible recursión infinita. 
  - Composición de funciones (`function @: function`).
  - `]` (identidad).
  - `#` (mide el tamaño de una lista).
  - `i.` (genera una lista de números naturales).
  - `binOp (':' | '/')` (operación binaria seguida de `:` o `/`).
  - Una función ya definida (`ID`).
  - `(listLiteral | ID) binOp ']'`. Una vez más, aquí lo suyo sería tener `expr binOp ']'`, pero encontramos el mismo problema de antes. Inicialmente solo se incluyo la opción con `listLiteral`, pero haciendo pruebas, acabé incluyendo la otra porque no costaba mucho.

Nota: puesto que todas las funciones que aparecen en los ejemplos tienen un único argumento (es decir, cogen una lista y devuelven una lista), se ha tomado la decisión de diseño de fusionar el concepto de función con el de operador unario, ya que estos hacen exactamente esto.

- **`binOp`**: Define operadores binarios como `+`, `-`, `*`, `%`, `|`, `^`, `>`, `<`, `>=`, `<=`, `=`, `<>`, `,`, `#`, `{`. También admite la inversión de operandos con `~`.

- **`listLiteral`**: Representa listas de números separados por espacios. Ejemplo: `1 2 3`.

### Tokens principales

- **`SCALAR`**: Representa números enteros positivos o negativos.
- **`ID`**: Identificadores para variables o funciones.
- **`COMMENT`**: Comentarios que comienzan con `NB.`.
- **`NEWLINE`**: Representa saltos de línea.

## Archivo `eval_visitor.py`

El archivo `eval_visitor.py` contiene la implementación de la clase `EvalVisitor`, que extiende la clase `gVisitor` generada por ANTLR. Esta clase es responsable de interpretar el árbol de sintaxis generado por el parser y ejecutar las instrucciones del lenguaje G.

### Principales características

- **Variables (`self.vars`)**: Un diccionario que almacena las variables definidas en el programa. Las claves son los nombres de las variables, y los valores son sus respectivos contenidos listas.

- **Funciones (`self.funcs`)**: Un diccionario que almacena las funciones definidas en el programa. Las claves son los nombres de las funciones, y los valores son funciones que implementan su comportamiento.

### Métodos principales

- **`visitProg`**: Recorre todas las líneas del programa y evalúa cada una de ellas. Si una línea produce un resultado, lo imprime.

- **`visitAssignLine`**: Evalúa una línea de asignación. Puede asignar valores a variables o definir funciones.

- **`visitExprLine`**: Evalúa una línea que contiene una expresión y devuelve el resultado.

- **`visitExpr`**: Evalúa expresiones. Soporta:
  - Operaciones binarias (`expr binOp expr`): Aplica el operador binario entre dos expresiones evaluadas.
  - Literales de listas (`listLiteral`): Devuelve directamente la lista literal.
  - Llamadas a funciones (`function expr`): Evalúa la función y la aplica al argumento evaluado.
  - Referencias a variables (`ID`): Busca el valor de la variable en el diccionario `self.vars`.
  - Expresiones entre paréntesis (`'(' expr ')'`): Evalúa la expresión dentro de los paréntesis.
  - Expresiones con una sola función (`function`): Evalúa y devuelve el resultado de la función.

- **`visitFunction`**: Evalúa funciones. Soporta:
  - Literales de listas (`listLiteral`): Devuelve una función constante que siempre retorna la lista literal.
  - Composición de funciones (`function '@:' function`): Devuelve una función que aplica las dos funciones en composición.
  - Identidad (`']'`): Devuelve una función que retorna su argumento sin cambios.
  - Tamaño (`'#'`): Devuelve una función que calcula el tamaño de una lista.
  - Naturales (`'i.'`): Devuelve una función que genera una lista de los primeros `n` números naturales.
  - Operadores unarios (`binOp ':'`): Devuelve una función que aplica el operador binario entre un argumento y sí mismo.
  - Fold (`binOp '/'`): Devuelve una función que aplica el operador binario en un fold sobre una lista.
  - Literales con operadores (`listLiteral binOp ']'`): Devuelve una función que aplica el operador binario entre la lista literal y un argumento.
  - Variables con operadores (`ID binOp ']'`): Devuelve una función que aplica el operador binario entre el valor de la variable y un argumento.
  - Referencias a funciones (`ID`): Busca la función en el diccionario `self.funcs`.

- **`evaluateBinaryOp`**: Realiza operaciones binarias entre dos listas o escalares. Soporta operadores como `+`, `-`, `*`, `%`, `|`, `^`, `>`, `<`, `>=`, `<=`, `=`, `<>`, `,`, `#`, `{`. Controla que el tamaño de las listas coincida o que una de las dos listas sea de un solo elemento. Además, invierte los operandos si la operación va seguida de `~`.

- **`fold`**: Implementa el fold (`/`) para aplicar un operador binario sobre una lista.

- **`format_result`**: Da formato a los resultados para que sean compatibles con la notación del lenguaje G (por ejemplo, convierte números negativos a su representación con `_`).

## Archivo `g.py`

El archivo `g.py` contiene el punto de entrada principal del intérprete. Su función principal es procesar el programa en dos modos:

1. **Modo interactivo (REPL)**:
   - Si no se proporciona un archivo como argumento, el intérprete entra en un bucle interactivo.
   - Permite escribir y evaluar expresiones directamente en la consola.
   - Para salir, se puede escribir `exit` o `quit`.

2. **Modo archivo**:
   - Si se proporciona un archivo `.j` como argumento, el intérprete lo lee, evalúa las expresiones y muestra los resultados en la salida estándar.
   - Ejemplo: `python3 g.py programa.j`.

El `main` utiliza la clase `EvalVisitor` para recorrer y evaluar el árbol de sintaxis generado por ANTLR.

## Valoraciones y Consideraciones

El intérprete es compatible con la síntaxis y características descritas en el enunciado y todos los ejemplos incluidos en este funcionan (de hecho, forman parte de los juegos de prueba).

Por limitación de tiempo, hay ciertas cosas que me hubiese gustado mejorar o desarrollar más. A continuación explico las principales:
- Control de errores: el enunciado dice que solo se ha de controlar los errores sintácticos. Cuando el intérprete no es capaz de interpretar una expresión, este ya da un error y sigue interpretando las siguientes expresiones. Aún así, hubiese estado bien hacer un control más robusto y, de paso, añadir el control de errores de ejecución o semánticos.
- Mejoras en la gramática: a uno le gustaría que el intérprete soportara todo aquello que sea razonable. Por ejemplo, igual que podemos hacer `1 = ]`, sería razonable que también se admitiera `] = 1`. Este es solo un ejemplo. En general, se ha mirado de asegurar que todos los ejemplos funcionen y por limitación de tiempo, hay cosas como estas que se han quedado pendientes. Otro ejemplo: todas las funciones de los ejemplos tienen un único argumento, y por esto solo se permite eso. He llegado a estas conclusiones sobretodo después de pensar el último juego de prueba, donde he intentado jugar con el lenguaje y ser algo más creativo. Rápidamente uno nota que hay funcionalidades que uno echa de menos. 

Me he quedado con ganas de hacer estas mejoras, pero tengo que atender otras asignaturas. Aún así, estoy satisfecho con la práctica y ha sido un proyecto interesante.

Observación: he usado listas de python en lugar de vectores de `numpy`, pues las operaciones que se hacen son bastante básicas y las dos opciones resultan bastante equivalentes.