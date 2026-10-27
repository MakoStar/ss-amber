import random

def hex_string_to_bytes(hex_str):
    hex_values = hex_str.strip().split(' ')
    byte_values = [int(hv, 16) for hv in hex_values]
    return bytes(byte_values)

class HttpNetworkManager_Statics:
    ARR_BYTE_HEX_STR = "61 62 63 64 65 66 67 68 69 6A 6B 6C 6D 6E 6F 70 71 72 73 74 75 76 77 78 79 7A 30 31 32 33 34 35 36 37 38 39 41 42 43 44 45 46 47 48 49 4A 4B 4C 4D 4E 4F 50 51 52 53 54 55 56 57 58 59 5A"
    arrByte = hex_string_to_bytes(ARR_BYTE_HEX_STR)
    
    random_instance = random.Random()
    byteNonce = bytearray(12)

print(f"Static arrByte content: {HttpNetworkManager_Statics.arrByte}")
print(f"Static arrByte length: {len(HttpNetworkManager_Statics.arrByte)}")

static_fields = HttpNetworkManager_Statics()

def generate_nonce_from_predefined_array(static_fields):
    for i in range(12):
        random_index = static_fields.random_instance.randint(0, len(static_fields.arrByte) - 1)
        selected_byte = static_fields.arrByte[random_index]
        static_fields.byteNonce[i] = selected_byte
    return static_fields.byteNonce

generated_nonce = generate_nonce_from_predefined_array(static_fields)
print(f"Generated Nonce: {generated_nonce.hex()}")