import emoji

transforme = emoji.emojize

print("Emojis disponíveis:")
print("❤️  - :red_heart:")
print("👍 - :thumbs_up:")
print("🤔 - :thinking_face:")
print("🥳 - :partying_face:")

frase = input('Digite uma frase e ela será emojizada: ')

frase_transformada = transforme(frase)

print('Frase emojizada:')
print(frase_transformada)