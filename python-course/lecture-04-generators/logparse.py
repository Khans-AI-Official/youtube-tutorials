"""One line of the NASA log -> a small dict, or None if the line is broken."""
import re

# host ident user [day/Mon/year:hh:mm:ss zone] "request" status bytes
LINE = re.compile(r'^(\S+) \S+ \S+ \[(\d\d)/\w{3}/\d{4}:(\d\d):\d\d:\d\d [^\]]+\] "(.*)" (\d{3}) (\S+)$')

def parse_line(line):
    m = LINE.match(line.rstrip("\n"))
    if m is None:
        return None
    host, day, hour, request, status, size = m.groups()
    return {"day": int(day), "hour": int(hour), "status": int(status)}
