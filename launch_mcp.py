import os
import subprocess
import shutil
from dotenv import load_dotenv

def main():
    # Usar la ruta completa de npx
    npx_path = shutil.which("npx")
    if not npx_path:
        print("Error: 'npx' no está disponible en el PATH. Asegúrate de que Node.js esté instalado y configurado correctamente.")
        exit(1)

    # Cargar variables de entorno desde .env
    load_dotenv()

    app_id = os.getenv("TG_APP_ID")
    api_hash = os.getenv("TG_API_HASH")
    phone = os.getenv("TG_PHONE")

    if not all([app_id, api_hash, phone]):
        print("Error: Faltan variables de entorno necesarias en el archivo .env")
        return

    try:
        # Autenticación con Telegram MCP
        auth_command = [
            f'"{npx_path}"', "-y", "@chaindead/telegram-mcp", "auth",
            "--app-id", app_id,
            "--api-hash", api_hash,
            "--phone", phone
        ]
        # Imprimir el comando antes de ejecutarlo
        print("Ejecutando comando de autenticación:", " ".join(auth_command))

        # Ejecutar el comando con shell=True
        try:
            subprocess.run(" ".join(auth_command), shell=True, check=True)
        except FileNotFoundError as e:
            print("Error: No se encontró el comando especificado. Asegúrate de que 'npx' esté instalado y en el PATH.")
            print(f"Detalles del error: {e}")
            return
        except subprocess.CalledProcessError as e:
            print("Error al ejecutar el comando de autenticación.")
            print(f"Detalles del error: {e}")
            return

        # Levantar el servidor MCP en segundo plano
        server_command = [
            f'"{npx_path}"', "-y", "@chaindead/telegram-mcp"
        ]
        # Imprimir el comando del servidor antes de ejecutarlo
        print("Ejecutando comando del servidor:", " ".join(server_command))

        # Ejecutar el comando del servidor con shell=True
        try:
            subprocess.Popen(" ".join(server_command), shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except FileNotFoundError as e:
            print("Error: No se encontró el comando especificado para el servidor. Asegúrate de que 'npx' esté instalado y en el PATH.")
            print(f"Detalles del error: {e}")
            return
        except Exception as e:
            print("Error al intentar levantar el servidor MCP.")
            print(f"Detalles del error: {e}")
            return

        print("Servidor MCP levantado. Puedes seguir trabajando.")

    except subprocess.CalledProcessError as e:
        print(f"Error al ejecutar el comando: {e}")

if __name__ == "__main__":
    main()
