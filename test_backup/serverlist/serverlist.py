#!/usr/bin/env python3
import json
import sys
import gzip
from Crypto.Cipher import AES
import Pb_pb2 as Pb
from google.protobuf.json_format import MessageToDict

SERVER_META_KEY = "Xf&FRcsYm48cJ2A@"
IV_SIZE = 16

def decode_chunked(data: bytes) -> bytes:
    result = b''
    i = 0
    while i < len(data):
        end = data.find(b'\r\n', i)
        if end == -1:
            break
        chunk_size_hex = data[i:end].decode('ascii', errors='ignore')
        try:
            chunk_size = int(chunk_size_hex.strip(), 16)
        except ValueError:
            break
        i = end + 2
        if chunk_size == 0:
            break
        if i + chunk_size > len(data):
            break
        result += data[i:i+chunk_size]
        i += chunk_size + 2
    return result

def decrypt_aes_cbc(key: bytes, iv: bytes, ciphertext: bytes) -> bytes:
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    plain_padded = cipher.decrypt(ciphertext)
    pad_len = plain_padded[-1]
    # if 1 <= pad_len <= 16 and all(plain_padded[-pad_len:] == bytes([pad_len]) * pad_len):
    if 1 <= pad_len <= 16 and all(b == pad_len for b in plain_padded[-pad_len:]):
        return plain_padded[:-pad_len]
    else:
        return plain_padded.rstrip(b'\x00')

def main():

    with open("./serverlist.html", 'rb') as f:
        raw = f.read()
    print(f"原始文件大小: {len(raw)} 字节")

    decoded = raw
    print(f"Chunked 解码后大小: {len(decoded)} 字节")

    try:
        decompressed = gzip.decompress(decoded)
        print(f"Gzip 解压后大小: {len(decompressed)} 字节")
    except Exception:
        decompressed = decoded
        print("不是 gzip 压缩，使用解码数据")

    if len(decompressed) < IV_SIZE:
        print("数据太小，无法提取 IV")
        return

    iv = decompressed[:IV_SIZE]
    ciphertext = decompressed[IV_SIZE:]
    key = SERVER_META_KEY.encode('utf-8')

    plain = decrypt_aes_cbc(key, iv, ciphertext)
    plain = plain.rstrip(b'\x00')  # 模拟 TrimEnd
    print(f"解密后明文大小: {len(plain)} 字节")

    meta = Pb.ServerListMeta()
    try:
        meta.ParseFromString(plain)
    except Exception as e:
        print(f"Protobuf 解析失败: {e}")
        print("前200字节 hex:", plain[:200].hex())
        sys.exit(1)

    msg_meta = MessageToDict(meta, preserving_proto_field_name=True)
    with open("./serverList.json", mode="w", encoding="utf-8") as f:
        # f.write(json.dumps(msg_meta))
        json.dump(msg_meta, f, ensure_ascii=False, indent=4)



if __name__ == "__main__":
    main()