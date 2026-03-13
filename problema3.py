import re

def total_caracteres(texto):
    """Calcula el total de caracteres en el texto."""
    return len(texto)

def total_palabras(texto):
    """Calcula el total de palabras en el texto."""
    palabras = texto.split()
    return len(palabras)

def total_oraciones(texto):
    """Calcula el total de oraciones en el texto (separadas por . ! ?)."""
    oraciones = re.split(r'[.!?]+', texto)
    oraciones = [o.strip() for o in oraciones if o.strip()]
    return len(oraciones)

def palabra_mas_larga(texto):
    """Encuentra la palabra más larga en el texto."""
    palabras = texto.split()
    if not palabras:
        return ""
    return max(palabras, key=len)

def palabra_mas_corta(texto):
    """Encuentra la palabra más corta en el texto."""
    palabras = texto.split()
    if not palabras:
        return ""
    return min(palabras, key=len)

def numero_vocales(texto):
    """Cuenta el número de vocales en el texto."""
    vocales = "aeiouAEIOU"
    return sum(1 for c in texto if c in vocales)

def numero_consonantes(texto):
    """Cuenta el número de consonantes en el texto."""
    return sum(1 for c in texto if c.isalpha() and c.lower() not in "aeiou")

def main():
    while True:
        texto = input("Ingresa un texto: ")
        if texto.strip():
            break
        print("El texto no puede estar vacío.")

    print("\nEstadísticas del texto:")
    print(f"Total de caracteres: {total_caracteres(texto)}")
    print(f"Total de palabras: {total_palabras(texto)}")
    print(f"Total de oraciones: {total_oraciones(texto)}")
    print(f"Palabra más larga: '{palabra_mas_larga(texto)}'")
    print(f"Palabra más corta: '{palabra_mas_corta(texto)}'")
    print(f"Número de vocales: {numero_vocales(texto)}")
    print(f"Número de consonantes: {numero_consonantes(texto)}")

if __name__ == "__main__":
    main()
