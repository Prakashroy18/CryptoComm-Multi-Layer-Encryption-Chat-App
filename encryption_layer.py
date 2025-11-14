# ===========================
#  ENCRYPTION LAYER MODULE
# ===========================

# --- Step 1: Generate Substitution Key ---
def generate_substitution_key(sentence):
    sentence = ''.join(filter(str.isalpha, sentence.lower()))
    seen = set()
    key = ''

    for char in sentence:
        if char not in seen:
            key += char
            seen.add(char)

    for char in "abcdefghijklmnopqrstuvwxyz":
        if char not in seen:
            key += char

    return key


# --- Step 2: Substitution Encrypt ---
def substitution_encrypt(text, key):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    table = str.maketrans(alphabet, key)
    return text.lower().translate(table)


# --- Step 3: Substitution Decrypt ---
def substitution_decrypt(text, key):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    table = str.maketrans(key, alphabet)
    return text.lower().translate(table)


# --- Step 4: Simple Numeric Pattern (for transposition) ---
def numeric_transform(char):
    a = ord(char) - ord("a")         # 0–25
    b = a * 3 + 7                    # modified formula for stability
    return (b * a + 11) % 3          # gives patterns 0, 1, or 2


# --- Step 5: Transposition Encrypt ---
def transposition_encrypt(text, key_sentence):
    pat = numeric_transform(key_sentence[0])

    if pat == 0:
        return text[::-1]            # reverse

    elif pat == 1:
        # even-odd shuffle
        ev = text[::2]
        od = text[1::2]
        return ev + od

    else:
        # rotate by 2
        return text[2:] + text[:2]


# --- Step 6: Transposition Decrypt ---
def transposition_decrypt(text, key_sentence):
    pat = numeric_transform(key_sentence[0])

    if pat == 0:
        return text[::-1]

    elif pat == 1:
        # reverse even-odd shuffle
        mid = len(text) // 2
        ev = text[:mid]
        od = text[mid:]

        result = []
        i = j = 0
        for k in range(len(text)):
            if k % 2 == 0:
                result.append(ev[i])
                i += 1
            else:
                if j < len(od):
                    result.append(od[j])
                    j += 1
        return "".join(result)

    else:
        # reverse rotation
        return text[-2:] + text[:-2]


# --- MASTER FUNCTIONS ---

def full_encrypt(message, key_sentence):
    sub_key = generate_substitution_key(key_sentence)
    sub = substitution_encrypt(message, sub_key)
    trans = transposition_encrypt(sub, key_sentence)
    return trans


def full_decrypt(message, key_sentence):
    sub_key = generate_substitution_key(key_sentence)
    trans = transposition_decrypt(message, key_sentence)
    sub = substitution_decrypt(trans, sub_key)
    return sub
