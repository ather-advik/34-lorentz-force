import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Compute nonrelativistic Lorentz force vector q(E+v cross B).')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
