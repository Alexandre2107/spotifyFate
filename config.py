# ========================================
# ARQUIVO DE CONFIGURAÇÃO - config.py
# ========================================
# Este arquivo armazena suas credenciais do Spotify
# IMPORTANTE: Nunca compartilhe estas informações!

# Seus dados de autenticação do Spotify Developer
SPOTIFY_CLIENT_ID = ""
SPOTIFY_CLIENT_SECRET = ""
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8000"

# Escopo de permissões (não mude isto)
SPOTIFY_SCOPE = [
    "user-read-playback-state",        # Permite ler estado da reprodução
    "user-modify-playback-state",      # Permite pular e controlar reprodução
    "user-read-currently-playing",     # Permite ver o que está tocando
    "streaming"                        # Permissão adicional para streaming
]

# ========================================
# COMO OBTER SUAS CREDENCIAIS:
# ========================================
# 1. Acesse: https://developer.spotify.com/dashboard
# 2. Faça login com sua conta Spotify (crie uma se não tiver)
# 3. Clique em "Create an App"
# 4. Dê um nome (ex: "Meu Pula Música")
# 5. Aceite os termos e crie
# 6. Você verá "Client ID" e "Client Secret" - copie ambos
# 7. Cole os valores abaixo (entre as aspas)
# 8. Salve este arquivo
