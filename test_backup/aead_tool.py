#!/usr/bin/env python3
from typing import Tuple, Optional

from Crypto.Cipher import AES, ChaCha20_Poly1305
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat


class AeadConfig:
    function: int = 0
    KeySize: int = 32
    NonceSize: int = 12
    MacSize: int = 16
    _associated_data_buffer: bytearray = bytearray(12)


class AeadTool(AeadConfig):
    @staticmethod
    def get_aead_mark() -> bytes:
        return bytes(AeadTool._associated_data_buffer[12:])

    @staticmethod
    def set_function(func: int):
        AeadTool.function = func

    @staticmethod
    def _encrypt_chacha20(key: bytes, nonce: bytes, data: bytes, aad: Optional[bytes]) -> bytes:
        cipher = ChaCha20_Poly1305.new(key=key, nonce=nonce)
        if aad: cipher.update(aad)
        ciphertext, tag = cipher.encrypt_and_digest(data)
        return ciphertext + tag

    
    @staticmethod
    def _encrypt_aes_gcm(key: bytes, nonce: bytes, data: bytes, aad: Optional[bytes]) -> bytes:
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        if aad: cipher.update(aad)
        ciphertext, tag = cipher.encrypt_and_digest(data)
        return ciphertext + tag
    

    @staticmethod
    def _decrypt_chacha20(key: bytes, nonce: bytes, data: bytes, aad: Optional[bytes]) -> bytes:
        tag_size = 16
        if len(data) < tag_size: raise ValueError("Ciphertext too short")
        ciphertext = data[:-tag_size]
        tag = data[-tag_size:]
        cipher = ChaCha20_Poly1305.new(key=key, nonce=nonce)
        if aad: cipher.update(aad)
        return cipher.decrypt_and_verify(ciphertext, tag)


    @staticmethod
    def _decrypt_aes_gcm(key: bytes, nonce: bytes, data: bytes, aad: Optional[bytes]) -> bytes:
        tag_size = 16
        if len(data) < tag_size: raise ValueError("Ciphertext too short")
        ciphertext = data[:-tag_size]
        tag = data[-tag_size:]
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        if aad: cipher.update(aad)
        return cipher.decrypt_and_verify(ciphertext, tag)


    @staticmethod
    def encrypt(key: bytes, nonce: bytes, data: bytes, data_len: int, need_associated_data: bool = False) -> bytes:
        if len(key) != AeadTool.KeySize:
            raise ValueError(f"Key must be {AeadTool.KeySize} bytes")
        if len(nonce) != AeadTool.NonceSize:
            raise ValueError(f"Nonce must be {AeadTool.NonceSize} bytes")
        aad = None
        encrypt_data = data[:data_len]
        if need_associated_data:
            AeadTool._associated_data_buffer[:] = nonce
            aad = bytes(AeadTool._associated_data_buffer)
        if AeadTool.function == 1:
            return AeadTool._encrypt_chacha20(key, nonce, encrypt_data, aad)
        else:
            return AeadTool._encrypt_aes_gcm(key, nonce, encrypt_data, aad)


    @staticmethod
    def decrypt(key: bytes, nonce: bytes, data: bytes, data_len: int, need_associated_data: bool = False) -> Optional[bytes]:
        if len(key) != AeadTool.KeySize:
            raise ValueError(f"Key must be {AeadTool.KeySize} bytes")
        if len(nonce) != AeadTool.NonceSize:
            raise ValueError(f"Nonce must be {AeadTool.NonceSize} bytes")
        aad = None
        decrypt_data = data[:data_len]
        if need_associated_data:
            AeadTool._associated_data_buffer[:] = nonce
            aad = bytes(AeadTool._associated_data_buffer)
        try:
            if AeadTool.function == 1:
                return AeadTool._decrypt_chacha20(key, nonce, decrypt_data, aad)
            else:
                return AeadTool._decrypt_aes_gcm(key, nonce, decrypt_data, aad)
        except ValueError as e:
            print(f"Decrypt failed: {e}")
            return None


    @staticmethod
    def cal_info(client_public_key: bytes, server_public_key: bytes) -> bytes:
        if not client_public_key or not server_public_key:
            raise ValueError("Both public keys must be non-empty")
        client_public_key_len = len(client_public_key)
        mixed_info_buffer = bytearray(client_public_key_len)
        server_public_key_len = len(server_public_key)
        for i in range(client_public_key_len):
            server_public_key_byte = server_public_key[i % server_public_key_len]
            if client_public_key[i] > server_public_key_byte:
                transformed_byte = (server_public_key_byte * 2) & 0xFF
            else:
                transformed_byte = server_public_key_byte >> 1
            mixed_info_buffer[i] = client_public_key[i] ^ transformed_byte
        return bytes(mixed_info_buffer)


    @staticmethod
    def cal_secret_x(server_public_key: bytes, info: bytes, shared_key: bytes) -> bytes:
        key_material = bytearray(32)
        copy_len = min(len(shared_key), 32)
        key_material[32 - copy_len : 32] = shared_key[:copy_len] 
        hkdf = HKDF(algorithm=hashes.SHA256(), length=32, salt=server_public_key, info=info)
        return hkdf.derive(bytes(key_material))
    
    @staticmethod
    def get_ecdh_keypair() -> Tuple[bytes, bytes]:
        private_key = ec.generate_private_key(ec.SECP256R1())
        public_key_bytes = private_key.public_key().public_bytes(
            Encoding.X962, 
            PublicFormat.UncompressedPoint
        )
        private_numbers = private_key.private_numbers()
        private_key_bytes = private_numbers.private_value.to_bytes(32, "big")
        assert len(public_key_bytes) == 65 and public_key_bytes[0] == 0x04
        assert len(private_key_bytes) == 32
        return public_key_bytes, private_key_bytes


    @staticmethod
    def cal_ecdh_shared_key(client_private_key: bytes, server_public_key: bytes) -> bytes:
        server_pub = ec.EllipticCurvePublicKey.from_encoded_point(
            ec.SECP256R1(), server_public_key
        )
        private_value = int.from_bytes(client_private_key, "big")
        client_priv = ec.derive_private_key(private_value, ec.SECP256R1())
        shared_bytes = client_priv.exchange(ec.ECDH(), server_pub)
        shared_int = int.from_bytes(shared_bytes, "big")
        if shared_int == 0:
            return b"\x00"
        bit_len = shared_int.bit_length()
        byte_len = (bit_len + 7) // 8
        return shared_int.to_bytes(byte_len, "big")



def main():
    from utils.file_utils import FileHandler
    from utils.logger_utils import LogHelper, logger
    
    LogHelper.log_header("TEST P-256")

    # Generate key pair
    public_key, private_key = AeadTool.get_ecdh_keypair()
    # Public key not use compressed -> len = 65 first bytes="\x04" 
    logger.info(f"Publick key: {public_key.hex()} -- {len(public_key)}")
    # Private key use compressed    -> len = 32
    # This private key is used as the value of the key3 attribute in HttpNetworkManager
    logger.info(f"Private key: {private_key.hex()} -- {len(private_key)}")


    # Calculation shared key
    # shared_a = AeadTool.cal_ecdh_shared_key(priv_a, pub_b)
    # shared_b = AeadTool.cal_ecdh_shared_key(priv_b, pub_a)
    client_private_key_bytes = FileHandler.read_binary("./test/client_private_key.bytes")
    server_public_key_bytes = FileHandler.read_binary("./test/server_public_key.bytes")
    shared_key = AeadTool.cal_ecdh_shared_key(client_private_key_bytes, server_public_key_bytes)
    logger.info(f"Shared key: {shared_key.hex()} -- {len(shared_key)}")
    
    # print(f"共享密钥 A: {shared_a.hex()}")
    # print(f"共享密钥 B: {shared_b.hex()}")
    # print(f"匹配: {shared_a == shared_b}")

if __name__ == "__main__":
    main()
