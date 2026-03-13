def longitud_valida(contraseña):
    """Verifica si la contraseña tiene entre 8 y 20 caracteres."""
    return 8 <= len(contraseña) <= 20

def tiene_mayuscula(contraseña):
    """Verifica si la contraseña tiene al menos una letra mayúscula."""
    return any(c.isupper() for c in contraseña)

def tiene_minuscula(contraseña):
    """Verifica si la contraseña tiene al menos una letra minúscula."""
    return any(c.islower() for c in contraseña)

def tiene_numero(contraseña):
    """Verifica si la contraseña tiene al menos un número."""
    return any(c.isdigit() for c in contraseña)

def tiene_especial(contraseña):
    """Verifica si la contraseña tiene al menos un carácter especial: !@#$%^&*"""
    especiales = "!@#$%^&*"
    return any(c in especiales for c in contraseña)

def validar_contraseña(contraseña):
    """Valida la contraseña según todos los criterios."""
    return (longitud_valida(contraseña) and
            tiene_mayuscula(contraseña) and
            tiene_minuscula(contraseña) and
            tiene_numero(contraseña) and
            tiene_especial(contraseña))

def main():
    while True:
        contraseña = input("Ingresa una contraseña: ")
        if validar_contraseña(contraseña):
            print("Contraseña válida.")
            break
        else:
            errores = []
            if not longitud_valida(contraseña):
                errores.append("Debe tener entre 8 y 20 caracteres.")
            if not tiene_mayuscula(contraseña):
                errores.append("Debe tener al menos una letra mayúscula.")
            if not tiene_minuscula(contraseña):
                errores.append("Debe tener al menos una letra minúscula.")
            if not tiene_numero(contraseña):
                errores.append("Debe tener al menos un número.")
            if not tiene_especial(contraseña):
                errores.append("Debe tener al menos un carácter especial (!@#$%^&*).")
            print("Contraseña inválida. Le falta:")
            for error in errores:
                print(f"- {error}")

if __name__ == "__main__":
    main()
