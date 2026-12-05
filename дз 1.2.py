def show_arsenal(agent, *gadgets):
    print(f"=== АРСЕНАЛ АГЕНТА: {agent} ===")
    for gadget in gadgets:
        print("-", gadget)
    print(f"Усього гаджетів: {len(gadgets)}")


show_arsenal("Станіслав", "дрон", "сканер")
show_arsenal("Петрик", "шифратор", "GPS-маяк", "міні-камера", "жучок")




def _ui_header(agent):
    print(f"\n✦ АГЕНТ: {agent.upper()} ────────────────────────")


def _ui_item(gadget):
    print(f"  ▸ {gadget}")


def _ui_footer(count):
    print(f"  ◈ Разом спорядження: {count}\n")


def show_arsenal(agent, *gadgets):
    _ui_header(agent)
    for gadget in gadgets:
        _ui_item(gadget)
    _ui_footer(len(gadgets))


show_arsenal("Станіслав", "дрон", "сканер")
show_arsenal("Петрик", "шифратор", "GPS-маяк", "міні-камера", "жучок")
