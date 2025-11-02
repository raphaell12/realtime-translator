import speech_recognition as sr
from deep_translator import GoogleTranslator
from colorama import init, Fore
from datetime import datetime
import os

# Inicializa colorama
init(autoreset=True)

# Configura idioma original e lista de idiomas de destino
IDIOMA_ORIGEM = "pt"
IDIOMAS_DESTINO = ["en", "es", "fr"]

# Pasta de saída
PASTA_SAIDA = "transcricoes"

# Cria pasta se não existir
if not os.path.exists(PASTA_SAIDA):
    os.makedirs(PASTA_SAIDA)

# Arquivo de saída com timestamp no nome
timestamp_arquivo = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
ARQUIVO_SAIDA = os.path.join(PASTA_SAIDA, f"reuniao_{timestamp_arquivo}.txt")

# Cria o reconhecedor
reconhecedor = sr.Recognizer()

def salvar_texto(texto):
    """Salva o texto no arquivo com timestamp"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(ARQUIVO_SAIDA, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {texto}\n")

def traduzir_audio():
    with sr.Microphone() as fonte:
        print(Fore.YELLOW + "🎤 Fale algo... estou ouvindo!")
        while True:
            try:
                audio = reconhecedor.listen(fonte, timeout=5, phrase_time_limit=10)
                texto = reconhecedor.recognize_google(audio, language=IDIOMA_ORIGEM)
                print(Fore.CYAN + f"Você disse: {texto}")
                salvar_texto(f"Você disse: {texto}")

                # Traduz para todos os idiomas
                for lang in IDIOMAS_DESTINO:
                    traducao = GoogleTranslator(source=IDIOMA_ORIGEM, target=lang).translate(texto)
                    print(Fore.GREEN + f"Tradução ({lang}): {traducao}")
                    salvar_texto(f"Tradução ({lang}): {traducao}")

                print()  # linha em branco entre falas

            except sr.WaitTimeoutError:
                print(Fore.MAGENTA + "⏱ Nenhuma fala detectada, tentando novamente...")
            except sr.UnknownValueError:
                print(Fore.RED + "❌ Não entendi o que foi dito.")
            except sr.RequestError:
                print(Fore.RED + "❌ Erro ao conectar ao serviço de reconhecimento ou tradução.")

if __name__ == "__main__":
    traduzir_audio()
