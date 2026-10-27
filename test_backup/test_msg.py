from dataclasses import dataclass
import os
import struct
from typing import Callable, Optional
from utils.aead_tool import AeadTool
from Crypto.Cipher import AES, ChaCha20_Poly1305
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

from utils.proto_utils import ProtoCodec

@dataclass
class HttpNetMsg:
	msgId: int = 0
	msgBody: bytes = b''
	callback: Optional[Callable] = None
	receiveMsgId: int = 0
	time: int  = 0
	seq: int = 0

def encrypt_xor(data: bytes, key: bytes) -> bytes:
	key_byte_arr = bytearray(key)
	ken_len = len(key_byte_arr)
	xor_data_arr = bytearray(data)
	xor_data_len = len(xor_data_arr)
	for i in range(xor_data_len):
		xor_data_arr[i] ^= key_byte_arr[i % ken_len]
		b = xor_data_arr[i]
		xor_data_arr[i] = ((b >> 7) | (b << 1)) & 0xFF
		xor_data_arr[i] ^= xor_data_len
	return bytes(xor_data_arr)

def decrypt_xor(data: bytes, key: bytes) -> bytes:
	ken_len = len(key)
	xor_data_arr = bytearray(data)
	xor_data_len = len(xor_data_arr)
	length_xor_mask = xor_data_len & 0xFF 
	for i in range(xor_data_len):
		xor_data_arr[i] ^= length_xor_mask
		b = xor_data_arr[i]
		xor_data_arr[i] = ((b >> 1) | (b << 7)) & 0xFF
		xor_data_arr[i] ^= key[i % ken_len]
	return bytes(xor_data_arr)

def encrypt_test(key: bytes, nonce: bytes, data: bytes, data_len: int, use_func: int = 0, is_ike: bool = False):
	print(f"[加密认证数据]: {nonce.hex()}")
	payload_data = data[:data_len]
	print(f"[协议加密数据]: {payload_data.hex()}")
	associated_data = bytearray(12)
	copy_len = min(len(nonce), 12)
	associated_data[:copy_len] = nonce[:copy_len]
	print(f"[加密关联数据]: {associated_data.hex()}")
	AeadTool.function = use_func
	encrypt_data = AeadTool.encrypt(key, nonce, payload_data, data_len, True)
	print(f"[加密载荷数据]: {encrypt_data.hex()}")
	final_encrypt_data = nonce + encrypt_data
	if is_ike:
		xor_encrypt_data = encrypt_xor(final_encrypt_data, key)
		print(f"[异或加密数据]: {xor_encrypt_data.hex()}")
		return xor_encrypt_data
	print(f"[最终加密数据]: {final_encrypt_data.hex()}")
	return final_encrypt_data

def decrypt_test(key: bytes, data: bytes, use_func: int = 0, is_ike: bool = False):
	if is_ike:
		data = decrypt_xor(data, key)
		print(f"[异或解密数据]: {data.hex()} len={len(data)}")
	nonce = bytes(data[:12])
	print(f"[解密认证数据]: {nonce.hex()}")
	payload_data = bytes(data[12:])
	print(f"[解密载荷数据]: {payload_data.hex()}")

	associated_data = bytearray(12)
	copy_len = min(len(nonce), 12)
	associated_data[:copy_len] = nonce[:copy_len]
	print(f"[解密关联数据]: {associated_data.hex()}")

	AeadTool.function = use_func
	decrypt_data = AeadTool.decrypt(key, nonce, payload_data, len(payload_data), True)
	if not decrypt_data or decrypt_data is None:
		print("[解密协议数据]: The decrypt data is empty")
		return None
	print(f"[最终解密数据]: {decrypt_data.hex()}")
	return decrypt_data

def unpack_msg_data(msg_data: bytes, is_ike: bool = False) -> Optional[HttpNetMsg]:
	msg_id_len = 2
	msg_seq_len = 2
	msg_ts_len = 8

	if is_ike:
		msg_id_bytes = msg_data[0:msg_id_len]
		msg_id = struct.unpack('>H', msg_id_bytes)[0]
		payload_len = len(msg_data) - msg_id_len
		if payload_len <= 0:
			return None
		payload_data = msg_data[msg_id_len:msg_id_len + payload_len]
		return HttpNetMsg(msgId=msg_id, msgBody=payload_data)
	else:
		msg_ts_bytes = msg_data[:msg_ts_len]
		msg_ts = struct.unpack(">Q", msg_ts_bytes)[0]
		seq_offset = msg_ts_len + msg_seq_len
		msg_seq_bytes = msg_data[msg_ts_len:seq_offset]
		msg_seq = struct.unpack(">H", msg_seq_bytes)[0]
		id_offset = seq_offset + msg_id_len
		msg_id_bytes = msg_data[seq_offset:id_offset]
		msg_id = struct.unpack('>H', msg_id_bytes)[0]
		payload_len = len(msg_data) - id_offset
		payload_data = msg_data[id_offset: id_offset + payload_len]
		return HttpNetMsg(msgId=msg_id, msgBody=payload_data, time=msg_ts, seq=msg_seq)

def pack_msg_obj(log_title: str, data: Optional[bytes], is_ike: bool = False) -> Optional[HttpNetMsg]:
	if not data or data is None:
		print("[打包消息对象]: The proto msg data is empty")
		return None
	msg_obj = unpack_msg_data(data, is_ike=is_ike)
	print(f"[{log_title}]: {msg_obj}")
	return msg_obj

def decode_proto_data(msg_obj: HttpNetMsg, is_restore_bytes: bool = True):
    proto_tool = ProtoCodec()
    print(f"[MSG]: id={msg_obj.msgId} -- body={msg_obj.msgBody}")
    return proto_tool.decode(msg_obj.msgId, msg_obj.msgBody, is_restore_bytes)

def main():
	req_raw_body = bytearray([])
	# print(req_raw_body.hex())
	print(f"[正常加密数据]: {req_raw_body.hex()} len={len(req_raw_body)}")

	key = bytes([])

	nonce = bytes([])

	pack_payload_data = bytes([
  ])

	is_ike = False
	use_func = 0
	encrypt_data = encrypt_test(key, nonce, pack_payload_data, 134, use_func=use_func, is_ike=is_ike)
	print("==" * 100)
	decrypt_data = decrypt_test(key, encrypt_data, use_func=use_func,is_ike=is_ike)

	msg_obj = pack_msg_obj("msg-id-4", decrypt_data, is_ike)
	if msg_obj:
		decode_data = decode_proto_data(msg_obj, is_restore_bytes=False)
		print(f"[协议解码数据]: {decode_data}")

	
	test_bytes = bytes([])
	dd = ProtoCodec().decode(4, test_bytes, is_restore_byte_from_base64=False)
	print(dd)

if __name__ == '__main__':
    main()
