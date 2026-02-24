# Analizador Léxico - Práctica 2 
def es_letra(c):
    return ('a' <= c <= 'z') or ('A' <= c <= 'Z')

def es_digito(c):
    return '0' <= c <= '9'

# Tabla de símbolos para seguimiento de variables declaradas
tabla_simbolos = {}

def analizar_linea(linea, num_linea, salida):
    i = 0
    tokens = []
    longitud = len(linea)
    error_lexico = False

    while i < longitud:
        c = linea[i]

        if c in [' ', '\t', '\n']:
            i += 1
            continue

        # DETECCIÓN DE IDENTIFICADORES / PALABRAS RESERVADAS

        if es_letra(c):
            lexema = c
            i += 1
            while i < longitud and (es_letra(linea[i]) or es_digito(linea[i])):
                lexema += linea[i]
                i += 1
            if lexema == "int":
                tokens.append("PR(int)")
            else:
                tokens.append(f"ID({lexema})")

        # DETECCIÓN DE NÚMEROS

        elif es_digito(c):
            lexema = c
            i += 1
            while i < longitud and es_digito(linea[i]):
                lexema += linea[i]
                i += 1

            # ERROR LÉXICO: número seguido de letra (identificador mal formado)

            if i < longitud and es_letra(linea[i]):
                salida.append(f"Error léxico en línea {num_linea}, columna {i+1}: identificador mal formado")
                return tokens, True
            tokens.append(f"NUM({lexema})")

        # OPERADORES Y DELIMITADORES

        elif c == '=':
            tokens.append("ASIG(=)")
            i += 1
        elif c == ';':
            tokens.append("DELIM(;)")
            i += 1

        # ERROR LÉXICO: símbolo no reconocido

        else:
            salida.append(f"Error léxico en línea {num_linea}, columna {i+1}: símbolo inválido '{c}'")
            return tokens, True

    return tokens, error_lexico

def analizar_archivo():
    salida = []

    with open("entrada.txt", "r") as f:
        lineas = f.readlines()

    for num_linea, linea in enumerate(lineas, start=1):
        linea = linea.rstrip('\n')
        if linea.strip() == "":
            continue

        tokens, hubo_error = analizar_linea(linea, num_linea, salida)
        if tokens:
            salida.append(f"Tokens línea {num_linea}: " + " ".join(tokens))

        if hubo_error:
            continue

        # VERIFICACIÓN SEMÁNTICA

        partes = linea.split()
        # Declaraciones de variables
        if len(partes) >= 2 and partes[0] == "int":
            ident = partes[1].replace(';', '')
            if ident and es_letra(ident[0]):
                if ident not in tabla_simbolos:
                    tabla_simbolos[ident] = num_linea
                    salida.append(f"Línea {num_linea}: DECLARACIÓN válida")
                else:
                    salida.append(f"Línea {num_linea}: DECLARACIÓN duplicada")
        # Asignaciones
        elif '=' in linea:
            ident = linea.split('=')[0].strip()

            # ERROR SEMÁNTICO
            if ident not in tabla_simbolos:
                salida.append(f"Error semántico en línea {num_linea}: identificador '{ident}' no declarado")
            else:
                salida.append(f"Línea {num_linea}: ASIGNACIÓN válida")

    # TABLA DE SÍMBOLOS FINAL

    salida.append("\nTabla de símbolos:")
    for ident, linea_decl in tabla_simbolos.items():
        salida.append(f"{ident} int línea {linea_decl}")

    with open("salida.txt", "w") as f:
        for s in salida:
            f.write(s + "\n")

if __name__ == "__main__":
    analizar_archivo()