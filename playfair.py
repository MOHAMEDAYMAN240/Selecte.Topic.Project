ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  


def clean(text):
    return "".join(c for c in text.upper() if c.isalpha()).replace("J", "I")


def build_matrix(key):
    letters = []
    for ch in clean(key) + ALPHABET:
        if ch not in letters:
            letters.append(ch)
    return [letters[i:i + 5] for i in range(0, 25, 5)]


def find(matrix, ch):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == ch:
                return r, c


def make_pairs(text):
    text = clean(text)
    pairs, i = [], 0
    while i < len(text):
        a = text[i]
        b = text[i + 1] if i + 1 < len(text) else "X"
        if a == b:
            filler = "Q" if a == "X" else "X"
            pairs.append((a, filler))
            i += 1
        else:
            pairs.append((a, b))
            i += 2
    return pairs


def process(text, key, direction):
    matrix = build_matrix(key)
    result = []
    for a, b in make_pairs(text):
        r1, c1 = find(matrix, a)
        r2, c2 = find(matrix, b)
        if r1 == r2:                      # نفس الصف
            result.append(matrix[r1][(c1 + direction) % 5])
            result.append(matrix[r2][(c2 + direction) % 5])
        elif c1 == c2:                    # نفس العمود
            result.append(matrix[(r1 + direction) % 5][c1])
            result.append(matrix[(r2 + direction) % 5][c2])
        else:                             # مستطيل
            result.append(matrix[r1][c2])
            result.append(matrix[r2][c1])
    return "".join(result)


def encrypt(plaintext, key):
    return process(plaintext, key, +1)


def decrypt(ciphertext, key):
    return process(ciphertext, key, -1)


if __name__ == "__main__":
    key = "playfair"
    for row in build_matrix(key):
        print(" ".join(row))

    cipher = encrypt("Hide the gold in the tree stump", key)
    print("Encrypted:", cipher)
    print("Decrypted:", decrypt(cipher, key))