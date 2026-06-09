import ollama

# This script passes text to Ollama. 
# Ollama automatically routes the math to your 2080 Ti.
response = ollama.generate(
    model='llama3', 
    prompt='Confirm if you are running on hardware acceleration.'
)

print(response['response'])
