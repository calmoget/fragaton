from fragaton.parser import Kill, parse_kill_line


def test_basic_kill():
    line = "Cheddar killed Bot03 with letranger."
    assert parse_kill_line(line) == Kill("Cheddar", "Bot03", "letranger")

def test_names_with_spaces():
    line = "Cheddar Pyro killed Bot 03 with flamethrower."
    assert parse_kill_line(line) == Kill("Cheddar Pyro", "Bot 03", "flamethrower")

def test_crit_kill():
    line = "Cheddar killed Bot01 with big_earner. (crit)"
    assert parse_kill_line(line) == Kill("Cheddar", "Bot01", "big_earner", True)

def test_not_a_kill():
    assert parse_kill_line("Cheddar connected") is None