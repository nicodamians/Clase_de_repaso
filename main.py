# 📌 Desafíos con Validaciones de Cadenas
# 1️⃣ Verificación de Cadena Alfabética
# 📌 Objetivo: Crear una función que determine si una cadena está compuesta únicamente por letras mayúsculas y minúsculas (sin espacios, números ni símbolos).
# 🔹 Restricciones:
#  ✅ Recorrer la cadena carácter por carácter.
#  ✅ Comparar los caracteres con los valores ASCII para determinar si son letras.
#  ✅ No se pueden usar métodos como .isalpha().


dato = "CadENa123"

def validar_cadena(ingreso):

    for i in range(len(ingreso)):
        if ingreso [i] >= "a" and ingreso [i] <= "z" or ingreso [i] >= "A" and ingreso [i] <= "Z":
            resultado = "Cadena alfabetica"
        else:
            return "La cadena no contiene caracteres alfabeticos en su totalidad" 
               
    return resultado


print(validar_cadena(dato))        
                