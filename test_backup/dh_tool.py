import random
from typing import Optional

import sympy
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives.serialization import (
    Encoding, ParameterFormat, PrivateFormat, PublicFormat, NoEncryption
)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.bindings.openssl import binding
from cryptography.hazmat.primitives import serialization


from config.messages import LogMsg
from .logger_utils import LogHelper

class SimulatedMonoDHKey:
    def __init__(self, computed_x, computed_y, params_obj):
        self.computed_private_value = computed_x
        self.computed_public_value = computed_y
        self.params_obj = params_obj
    
    def exchange(self, other_public_key_bytes):
        other_y = int.from_bytes(other_public_key_bytes, "big")
        p = self.params_obj.parameter_numbers().p
        shared_secret = pow(other_y, self.computed_private_value, p)
        return shared_secret.to_bytes(
            (shared_secret.bit_length() + 7) // 8, "big"
        )
        
    def get_public_key_bytes(self):
        return self.computed_public_value.to_bytes(
            (self.computed_public_value.bit_length() + 7) // 8, "big"
        )
        
    def get_private_key_bytes(self):
        return self.computed_private_value.to_bytes(
            (self.computed_private_value.bit_length() + 7) // 8, "big"
        )

class DiffieHellmanManaged:
    def __init__(self, p_bytes: bytes, g_bytes: bytes, x_bytes: Optional[bytes] = None) -> None:
        if p_bytes is None or g_bytes is None:
            raise RuntimeError(LogMsg.E702)

        p: int = self._bytes_to_int(p_bytes)
        g: int = self._bytes_to_int(g_bytes)
        x: int = self._bytes_to_int(x_bytes) if x_bytes is not None else 0

        self._secret_len: int = 0
        self._check_input: bool = True

        self._initialize(p, g, x)

    def _bytes_to_int(self, b: bytes) -> int:
        return int.from_bytes(b, byteorder="big", signed=False)


    def _initialize(self, p: int, g: int, x: int):
        if self._check_input:
            self._check_pgx(p, g, x)

        if self._secret_len == 0:
            self._secret_len = p.bit_length()

        self.m_P = p
        self.m_G = g

        if x is None or x == 0:
            self._generate_random_x(p)
        else:
            self.m_X = x


    def _generate_random_x(self, p: int):
        print("  - x is NULL or 0. Generating random private key...")
        p_minus_1 = p - 1
        while True:
            rand_x = random.getrandbits(self._secret_len)
            if 1 <= rand_x < p_minus_1:
                self.m_X = rand_x
                break

    def _check_pgx(self, p: int, g: int, x: Optional[int]):
        # check p
        if p is None:
            raise ValueError("p cannot be null")
        
        # check p is prime
        if not sympy.isprime(p):
            raise ValueError(f"p ({hex(p)}) must be a probable prime")
        
        # check g
        if not (0 < g < p):
            raise ValueError(f"g must satisfy 0 < g < p (p is {hex(p)})")

        # check x
        if x is not None and x != 0:
            if not (0 < x < (p - 1)):
                raise ValueError(f"x must satisfy 0 < x < p-1 (p-1 is {hex(p-1)})")



def main():
    from config.constants import HttpNetworkManagerConfig
    from utils.bit_converter import BitConverter
    n_random: int = -1
    p: bytes = bytes(HttpNetworkManagerConfig.DH_P)
    g: bytes = BitConverter.get_ini_reverse_bytes(2)
    x: bytes = BitConverter.get_ini_reverse_bytes(random.randint(0, 2**31 - 1))

    try:
        dh_obj: DiffieHellmanManaged = DiffieHellmanManaged(p, g, x)
        LogHelper.info(dh_obj.m_X)
    except ValueError as e:
        print(f"Initialization failed due to validation error: {e}")
        exit(1)


if __name__ == '__main__':
    main()

