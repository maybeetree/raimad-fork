import raimad as rai
from raimad.reveal import reveal_recursive, reveal_toplevel, print_db

db = reveal_recursive(rai)
print_db(db)
print()
reveal_toplevel(rai)

