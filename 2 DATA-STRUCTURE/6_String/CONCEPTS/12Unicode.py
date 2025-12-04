# Unicode characters
print(ord('あ'))     # 12354 (Japanese Hiragana)
print(ord('😊'))     # 128522 (Emoji)

# Unicode to character
print(chr(12354))    # 'あ'
print(chr(128522))   # '😊'


"""
Unicode

Universal character encoding system.
Supports ALL characters from all writing systems: English, Chinese, Arabic, emojis, symbols, etc.
Python 3 uses Unicode by default for all strings (str type).
"""