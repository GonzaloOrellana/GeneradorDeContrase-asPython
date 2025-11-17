import string
import random
from colorama import Fore, Style, init

# Inicializar colorama 
init(autoreset=True)

print(Fore.CYAN + Style.BRIGHT + "---🔐 Generador de Contraseñas Seguras---")

# Pedir longitud
longitud = int(input("Ingrese el tamaño de la contraseña (longitud de caracteres): "))

while longitud <= 0:
    print(Fore.RED + "❌ La longitud debe ser mayor a 0.")
    longitud = int(input("Ingrese el tamaño de la contraseña: "))

# Generar contraseña
caracteres = string.ascii_letters + string.digits + string.punctuation 
contraseña = "".join(random.choice(caracteres) for i in range(longitud))

print("\n" + Fore.MAGENTA + Style.BRIGHT + "✅ Contraseña generada: " + Style.RESET_ALL + contraseña)

# Preguntar si se quiere guardar
guardar = input("\n💾 ¿Desea guardar esta contraseña? (si/no): ").lower()

if guardar == "si":
    sitio = input("💡 Ingrese el nombre del sitio o app: ").capitalize
    with open("contraseñas.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{sitio}: {contraseña}\n")
    print(Fore.GREEN + f"✔ Contraseña guardada en 'contraseñas.txt' para {sitio}.")
else:
    print(Fore.YELLOW + "⚠ La contraseña no se guardó.")

