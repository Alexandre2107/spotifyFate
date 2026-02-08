# ========================================
# TESTE DE PERMISSÕES
# ========================================
# Script para testar quais permissões estão funcionando

import spotipy
from spotipy.oauth2 import SpotifyOAuth
import webbrowser
from config import (
    SPOTIFY_CLIENT_ID,
    SPOTIFY_CLIENT_SECRET,
    SPOTIFY_REDIRECT_URI
)

def testar_permissoes():
    """Testa diferentes níveis de permissões"""
    
    # Escopo mais amplo
    scope = " ".join([
        "user-read-playback-state",
        "user-modify-playback-state",
        "user-read-currently-playing",
        "streaming",
    ])
    
    print("\n" + "="*60)
    print("🧪 TESTE DE PERMISSÕES DO SPOTIFY")
    print("="*60)
    
    try:
        auth_manager = SpotifyOAuth(
            client_id=SPOTIFY_CLIENT_ID,
            client_secret=SPOTIFY_CLIENT_SECRET,
            redirect_uri=SPOTIFY_REDIRECT_URI,
            scope=scope,
            open_browser=False
        )
        
        auth_url = auth_manager.get_authorize_url()
        
        print("\n1️⃣  Copie a URL abaixo e cole no navegador:")
        print("-" * 60)
        print(auth_url)
        print("-" * 60)
        
        try:
            webbrowser.open(auth_url)
            print("\n✓ Navegador abrindo...\n")
        except:
            pass
        
        print("\n2️⃣  Clique em 'Agree'")
        print("3️⃣  Copie a URL que aparecer (com code=...)\n")
        
        redirect_response = input("Cole a URL completa aqui: ").strip()
        
        code = auth_manager.parse_response_code(redirect_response)
        
        if code:
            print("\n✓ Obtendo token...")
            token = auth_manager.get_access_token(code)
            print("✓ Token obtido!\n")
            
            sp = spotipy.Spotify(auth_manager=auth_manager)
            
            # Testar conexão básica
            print("="*60)
            print("TESTES:")
            print("="*60)
            
            try:
                user = sp.current_user()
                print(f"✓ Usuário: {user['display_name']}")
                print(f"✓ Premium: {user.get('product', 'N/A')}")
            except Exception as e:
                print(f"✗ Erro ao obter usuário: {e}")
            
            # Testar playback
            try:
                playback = sp.current_playback()
                if playback:
                    print(f"✓ Lendo reprodução: OK")
                    if playback.get('item'):
                        print(f"  Música: {playback['item']['name']}")
                else:
                    print("⚠️  Nenhuma música tocando")
            except Exception as e:
                print(f"✗ Erro ao ler reprodução: {e}")
            
            # Testar devices
            try:
                devices = sp.devices()
                print(f"✓ Dispositivos disponíveis: {len(devices.get('devices', []))}")
                for dev in devices.get('devices', []):
                    print(f"  - {dev['name']} ({'ativo' if dev['is_active'] else 'inativo'})")
            except Exception as e:
                print(f"✗ Erro ao listar dispositivos: {e}")
            
            print("\n" + "="*60)
            
            if user.get('product') != 'premium':
                print("\n⚠️  ATENÇÃO: Você NÃO tem Spotify Premium!")
                print("   Controlar reprodução (pular música) requer Premium.")
            
        else:
            print("✗ Código inválido")
            
    except Exception as e:
        print(f"✗ Erro: {e}")


if __name__ == "__main__":
    testar_permissoes()
