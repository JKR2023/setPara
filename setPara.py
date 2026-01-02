import os
import socket

HOST = ''
PORT = 0
APPNAME = ""
Codepage = 'utf-8'
CONFIG_FILE = "SetPara_Config.txt"   # hier stehen der Host, der Port und die Programme welche mit der Server kommunizieren dürfen


def load_config():   # Lädt Host, Port und erlaubte Apps aus der Config-Datei
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r", encoding=Codepage) as f:
            lines = [line.strip() for line in f if line.strip()]
    if len(lines) < 3:
        print("error: Config-File has not enough information ")  # Falls die Datei korrupt ist, nutzen wir Defaults
    try:
        host = lines[0]
        port = int(lines[1])
        appname = lines[2].lower() #  App-Namen mit selchem der Client sich beim Server anmelden soll
        return host, port, appname
    except ValueError:
        print("error: Port in line 2 has to be an number")


def send_data(app_name, command, data_input):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:  # Verbindung zum Ticketmaster Server aufbauen
            s.connect((HOST, PORT))
            # 1. Schritt: Identifikation senden
            s.sendall(f"{app_name}\n".encode(Codepage))  # Wir fügen ein \n an, damit der Server weiß, dass der Name zu Ende ist
            response = s.recv(1024).decode(Codepage)  # Antwort vom Server abwarten (z.B. "OK: Welcome")
            if "OK" in response:
                full_message = f"{command}|{data_input}"  # 2. Schritt: Befehl und Input senden
                s.sendall(full_message.encode(Codepage))
                print(f"Server accepted. {APPNAME}. Info sent.")
                final_ack = s.recv(1024).decode(Codepage) # Optionale Bestätigung vom Server lesen
                print(f"Server answer: {final_ack}")
            else:
                print(f"Access denied: {response}")
    except ConnectionRefusedError:
        print("error:  Server-Ticketmaster is not running or port 18180 is occupied.")
    except Exception as e:
        print(f"an error is occured: {e}")


if __name__ == "__main__":
    HOST, PORT, APPNAME = load_config()  # Konfiguration beim Start laden
    print(APPNAME+":")
    #send_data(APPNAME, "set", "Agent Mulder is coming ...")
    #send_data(APPNAME, "memory", "")
    send_data(APPNAME, "get"," " )

