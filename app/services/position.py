def get_position(hero_seat: int, button_seat: int, max_players: int = 8) -> str:
    order = []
    seat = button_seat

    for _ in range(max_players):
        order.append(seat)
        seat += 1
        if seat > max_players:
            seat = 1

    position_map = {
        order[0]: "BTN",
        order[1]: "SB",
        order[2]: "BB",
        order[3]: "UTG",
        order[4]: "UTG+1",
        order[5]: "MP",
        order[6]: "MP+1",
        order[7]: "CO",
    }

    return position_map.get(hero_seat, "UNKNOWN")
