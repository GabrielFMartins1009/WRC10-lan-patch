import base64, json

token = open("connect.txt").read().strip()

def decode(part):
    part += "=" * (-len(part) % 4)
    return base64.urlsafe_b64decode(part).decode("utf-8", errors="replace")

header, payload, signature = token.split(".")
print("HEADER:", decode(header))
print("PAYLOAD:")
try:
    print(json.dumps(json.loads(decode(payload)), indent=2))
except json.JSONDecodeError:
    print(decode(payload))