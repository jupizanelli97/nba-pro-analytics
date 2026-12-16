
import json
from datetime import datetime, timezone

from nba_api.stats.endpoints import playergamelog

JOGADOR_ID = 201939
TEMPORADA = "2026-27"

def buscar_jogos():
    print("Buscando jogos de Stephen Curry...")

    resposta = playergamelog.PlayerGameLog(
        player_id=JOGADOR_ID,
        season=TEMPORADA,
        season_type_all_star="Regular Season",
        timeout=120
    )

    jogos = resposta.get_data_frames()[0]

    if jogos.empty:
        raise Exception(
            f"Nenhum jogo encontrado para {TEMPORADA}."
        )

    dados = []

    for _, jogo in jogos.iterrows():
        dados.append({
            "data": str(jogo["GAME_DATE"]),
            "adversario": str(jogo["MATCHUP"]),
            "pontos": int(jogo["PTS"]),
            "rebotes": int(jogo["REB"]),
            "assistencias": int(jogo["AST"]),
            "bolas3": int(jogo["FG3M"]),
            "minutos": str(jogo["MIN"])
        })

    resultado = {
        "jogador": "Stephen Curry",
        "temporada": TEMPORADA,
        "atualizado_em": datetime.now(
            timezone.utc
        ).isoformat(),
        "total_jogos": len(dados),
        "jogos": dados
    }

    with open("dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(
            resultado,
            arquivo,
            ensure_ascii=False,
            indent=2
        )

    print(f"Sucesso! {len(dados)} jogos salvos.")

if __name__ == "__main__":
    buscar_jogos()
