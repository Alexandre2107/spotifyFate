# ========================================
# SCRIPT COM AUTENTICAÇÃO MANUAL
# ========================================
# Versão que não abre navegador automaticamente
# Você controla tudo manualmente

import spotipy
from spotipy.oauth2 import SpotifyOAuth
import time
import webbrowser
from config import (
    SPOTIFY_CLIENT_ID,
    SPOTIFY_CLIENT_SECRET,
    SPOTIFY_REDIRECT_URI,
    SPOTIFY_SCOPE
)

MUSICAS = [
    {
        "nome": "Fate - Enhypen",
        "track_id": "0iLyNDLTsBkqB8SLAzNGxF",
        "posicao_salto_ms": 89000,  # Pula para 1:29 (89 segundos)
    },
]


def converter_ms_para_tempo_legivel(ms):
    """Converte milissegundos para formato MM:SS"""
    segundos = ms // 1000
    minutos = segundos // 60
    segundos = segundos % 60
    return f"{minutos:02d}:{segundos:02d}"


def autenticar_manualmente():
    """Autenticação manual sem abrir navegador automaticamente"""
    try:
        auth_manager = SpotifyOAuth(
            client_id=SPOTIFY_CLIENT_ID,
            client_secret=SPOTIFY_CLIENT_SECRET,
            redirect_uri=SPOTIFY_REDIRECT_URI,
            scope=SPOTIFY_SCOPE,
            open_browser=False  # IMPORTANTE: Não abre navegador automaticamente
        )
        
        # Gerar URL de autenticação
        auth_url = auth_manager.get_authorize_url()
        
        print("\n" + "="*60)
        print("1️⃣  COPIE a URL abaixo")
        print("2️⃣  ABRA SEU NAVEGADOR e COLE a URL")
        print("3️⃣  CLIQUE em 'Agree' no Spotify")
        print("4️⃣  O navegador vai redirecionar (pode dar erro 404)")
        print("5️⃣  COPIE A URL QUE APARECE NO NAVEGADOR DEPOIS")
        print("6️⃣  COLE AQUI NO CONSOLE\n")
        
        print("URL PARA COPIAR E COLAR NO NAVEGADOR:")
        print("-" * 60)
        print(auth_url)
        print("-" * 60)
        
        # Tentar abrir no navegador
        try:
            webbrowser.open(auth_url)
            print("\n✓ Navegador deve estar abrindo agora...\n")
        except:
            print("\n⚠️  Não consegui abrir o navegador automaticamente.")
            print("   Copie e cole a URL acima manualmente.\n")
        
        # Pedir o código/URL de volta
        print("\n⚠️  IMPORTANTE:")
        print("Depois de clicar em 'Agree', você será redirecionado.")
        print("A URL no navegador vai ficar algo como:")
        print("   http://127.0.0.1:8000/?code=AQBFkZAq...&state=...\n")
        print("COPIE ESSA URL COMPLETA (a que aparece DEPOIS do Agree):\n")
        
        redirect_response = input("Cole a URL completa aqui: ").strip()
        
        # Processar a resposta
        code = auth_manager.parse_response_code(redirect_response)
        
        if code:
            print("\n✓ Código recebido! Obtendo token...")
            token = auth_manager.get_access_token(code)
            print("✓ Token obtido com sucesso!")
            
            sp = spotipy.Spotify(auth_manager=auth_manager)
            user = sp.current_user()
            print(f"✓ Conectado como: {user['display_name']}\n")
            
            return sp
        else:
            print("✗ Erro ao processar resposta.")
            return None
            
    except Exception as e:
        print(f"✗ Erro na autenticação: {e}")
        return None


def main():
    """Função principal"""
    
    if SPOTIFY_CLIENT_ID == "SEU_CLIENT_ID_AQUI":
        print("⚠️  Credenciais não preenchidas em config.py")
        return
    
    # Autenticar
    sp = autenticar_manualmente()
    
    if not sp:
        print("✗ Falha na autenticação. Verifique as credenciais.")
        return
    
    print("\n" + "="*50)
    print("🎵 SPOTIFY CONTROLLER INICIADO")
    print("="*50)
    print(f"Monitorando {len(MUSICAS)} música(s)")
    print("Pressione CTRL+C para parar\n")
    
    try:
        while True:
            try:
                playback = sp.current_playback()
                
                if not playback or not playback.get("item"):
                    print("❌ Nenhuma música tocando no Spotify")
                    time.sleep(5)
                    continue
                
                musica = {
                    "id": playback["item"]["id"],
                    "nome": playback["item"]["name"],
                    "artista": playback["item"]["artists"][0]["name"],
                    "progresso_ms": playback["progress_ms"],
                    "duracao_ms": playback["item"]["duration_ms"],
                    "esta_tocando": playback["is_playing"],
                }
                
                # Procurar na lista
                config_encontrada = None
                for config in MUSICAS:
                    if config["track_id"] == musica["id"]:
                        config_encontrada = config
                        break
                
                if config_encontrada:
                    tempo_atual = converter_ms_para_tempo_legivel(musica["progresso_ms"])
                    tempo_salto = converter_ms_para_tempo_legivel(config_encontrada["posicao_salto_ms"])
                    duracao = converter_ms_para_tempo_legivel(musica["duracao_ms"])
                    
                    print(f"🎵 {musica['nome']}")
                    print(f"   {musica['artista']}")
                    print(f"   {tempo_atual} / {duracao}")
                    
                    if musica["progresso_ms"] < 3000 and musica["esta_tocando"]:
                        print(f"   ⏩ Pulando para {tempo_salto}...")
                        try:
                            sp.seek_track(config_encontrada["posicao_salto_ms"])
                            print(f"   ✓ Sucesso!")
                        except Exception as e:
                            print(f"   ✗ Erro ao pular: {e}")
                
                time.sleep(2)
                print()
                
            except Exception as e:
                print(f"Erro: {e}")
                time.sleep(5)
                
    except KeyboardInterrupt:
        print("\n\n❌ Script interrompido")
        print("Até logo! 👋")


if __name__ == "__main__":
    main()
