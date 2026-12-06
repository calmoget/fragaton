import re
from dataclasses import dataclass

@dataclass
class Kill:
    killer: str
    victim: str
    weapon: str
    crit: bool = False

KILL_PATTERN = re.compile(
    r"^(?P<killer>.+) killed (?P<victim>.+) with (?P<weapon>\S+)\.(?P<crit> \(crit\))?$"
)

def parse_kill_line(line: str) -> Kill | None:
    match = KILL_PATTERN.match(line.strip())
    if match is None:
        return None
    return Kill(match["killer"], match["victim"], match["weapon"], match["crit"] is not None)