import base64
import struct

from dataclasses import dataclass
from typing import Any, Callable, Optional

from utils.proto_utils import ProtoCodec
from utils.file_utils import FileHandler
from utils.logger_utils import logger

from utils.aead_tool import AeadTool



@dataclass
class HttpNetMsg:
    msgId: int = 0
    msgBody: bytes = b''
    callback: Optional[Callable] = None
    receiveMsgId: int = 0


def decrypt_xor(key: bytes, data: bytes) -> bytes:
    data_len = len(data)
    ken_len = len(key)
    xor_arr = bytearray(data)
    xor_mask = data_len & 0xFF 
    for i in range(data_len):
        xor_arr[i] ^= xor_mask
        b = xor_arr[i]
        xor_arr[i] = ((b >> 1) | (b << 7)) & 0xFF
        xor_arr[i] ^= key[i % ken_len]
    return bytes(xor_arr)

def decrypt_data(key: bytes, data: bytes, use_func: int = 0, is_ike: bool = False) -> Optional[bytes]:
    logger.debug(f"[KEY]: {key} - {key.hex()}")
    if is_ike:
        data = decrypt_xor(key, data)
    nonce = data[:12]
    payload = data[12:]
    # logger.debug(f"[NONCE]: {nonce} -- {nonce.hex()}")
    # logger.debug(f"[PAYLOAD]: {payload} -- {payload.hex()}")
    if use_func:
        AeadTool.function = use_func
    decrypt_data = AeadTool.decrypt(key, nonce, payload, len(payload), True)
    return decrypt_data


def unpack_msg_data(msg_data: bytes, msg_id_len: int = 2) -> Optional[HttpNetMsg]:
    msg_id_bytes = msg_data[0:msg_id_len]
    msg_id = struct.unpack('>H', msg_id_bytes)[0]
    payload_len = len(msg_data) - msg_id_len
    if payload_len <= 0:
        return None
    payload_data = msg_data[msg_id_len:msg_id_len + payload_len]
    return HttpNetMsg(msgId=msg_id, msgBody=payload_data)

def pack_msg_obj(log_title: str, data: bytes) -> Optional[HttpNetMsg]:
    msg_obj = unpack_msg_data(data)
    if log_title:
        logger.info(f"[{log_title}]: {data.hex()}")
        logger.info(f"[{log_title}]: {msg_obj}")
    return msg_obj


def decode_proto_data(msg_obj: HttpNetMsg):
    proto_tool = ProtoCodec()
    # logger.debug(f"[MSG]: id={msg_obj.msgId} -- body={msg_obj.msgBody}")
    return proto_tool.decode(msg_obj.msgId, msg_obj.msgBody)


def log_ike_summay(ike_decrypt_data: Optional[bytes]):
    if  not ike_decrypt_data:
        return
    ike_msg_obj = pack_msg_obj("IKE", ike_decrypt_data)
    if ike_msg_obj is None:
        return
    decode_data = decode_proto_data(ike_msg_obj)
    if not decode_data or decode_data is None:
        return
    # logger.info(f"[IKE]: decode={decode_data}")
    token = decode_data.get("Token")
    if token and isinstance(token, bytes):
        b64_bytes = base64.b64encode(token)
        b64_str = b64_bytes.decode('ascii')
        logger.info(f"[IKE]: token={b64_str}")
    pub_key = decode_data.get("PubKey", "")
    if pub_key and isinstance(pub_key, bytes):
        logger.info(f"[IKE]: pubkey={str(pub_key)} hex={pub_key.hex()} len={len(pub_key)}")

def log_gacha_history_summay(gacha_history_decrypt_data: Optional[bytes]) -> None:
    if not gacha_history_decrypt_data:
        return
    gacha_history_msg_obj = pack_msg_obj("GACHA", gacha_history_decrypt_data)
    if gacha_history_msg_obj is None:
        return
    decode_data = decode_proto_data(gacha_history_msg_obj)
    if not decode_data or decode_data is None:
        return
    # logger.info(f"[GACHA]: decode={decode_data}")


def log_request_login_summay(data: Optional[bytes]) -> Optional[Any]:
    if not data:
        return None
    msg_obj = pack_msg_obj("LOGIN", data)
    if msg_obj is None:
        return None
    decode_data = decode_proto_data(msg_obj)
    if not decode_data or decode_data is None:
        return
    # logger.info(f"[LOGIN]: decode={decode_data}")
    return decode_data

def get_decode_proto_data(data: Optional[bytes]) -> Optional[Any]:
    if not data:
        return None
    msg_obj = pack_msg_obj("", data)
    if msg_obj is None:
        return None
    decode_data = decode_proto_data(msg_obj)
    if not decode_data or decode_data is None:
        return
    return decode_data

def main():
    ike_raw_data = FileHandler.read_binary("./test/ike_resp.bytes")
    ike_key = "QW*Wi7fKjLk!T82Qf2nEGZA%nSC!D9qV".encode("ascii")
    ike_decrypt_data = decrypt_data(ike_key, ike_raw_data, is_ike=True)
    log_ike_summay(ike_decrypt_data)

    print("==" * 100)

    # req_login_data = FileHandler.read_binary("./test/request_login.bytes")
    # req_login_key = bytes.fromhex("x")
    # req_login_decrypt_data = decrypt_data(req_login_key, req_login_data, use_func=0)
    # log_request_login_summay(req_login_decrypt_data)

    print("==" * 100)
    
    # gacha_history_data = FileHandler.read_binary("./test/gacha_history.bytes")
    # gacha_history_key = bytes.fromhex("x")
    # gacha_history_decrypt_data = decrypt_data(gacha_history_key, gacha_history_data, use_func=0)
    # log_gacha_history_summay(gacha_history_decrypt_data)




if __name__ == '__main__':
    main()
