from supergrok_oauth import SuperGrokClient

# Simple example: login once, then generate
client = SuperGrokClient()

# First time login (opens browser)
client.login()

# Generate text
result = client.generate("Write a short romantic scene.")
print(result)
