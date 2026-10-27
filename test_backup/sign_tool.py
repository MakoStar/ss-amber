#!/usr/bin/env python3
import base64
import textwrap
from typing import Any

from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15

from config.constants import SDKConstConfigs

class SignatureTool:
    PEM_BEGIN_STR: str = "-----BEGIN RSA PRIVATE KEY-----"
    PEM_END_STR: str = "-----END RSA PRIVATE KEY-----"
    PRIVATE_KEY: str = SDKConstConfigs.PRIVATE_KEY
    
    @staticmethod
    def _build_private_key_pem() -> str:
        key_body = "\n".join(textwrap.wrap(SignatureTool.PRIVATE_KEY, width=64))
        return f"{SignatureTool.PEM_BEGIN_STR}\n{key_body}\n{SignatureTool.PEM_END_STR}"

    @staticmethod
    def sign_sha256_base64(data_to_sign: Any) -> str:
        private_key_pem = SignatureTool._build_private_key_pem()
        key = RSA.import_key(private_key_pem)
        data_bytes = data_to_sign.encode("utf-8")
        hash_obj = SHA256.new(data_bytes)
        signature_bytes = pkcs1_15.new(key).sign(hash_obj)
        return base64.b64encode(signature_bytes).decode("utf-8")
    

if __name__ == '__main__':
    print(SignatureTool._build_private_key_pem())

