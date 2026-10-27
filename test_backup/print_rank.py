from utils.file_utils import FileHandler
from utils.proto_utils import ProtoCodec

def unpad(msg_data: bytes) -> bytes:
        if not msg_data:
            return msg_data
        pad_len = msg_data[-1]
        if 1 <= pad_len <= 16 and msg_data[-pad_len:] == bytes([pad_len]) * pad_len:
            return msg_data[:-pad_len]
        return msg_data.rstrip(b"\x00")


def main():
    # rank_data = FileHandler.read_json("./test/score_boss_rank.json")
    # print(rank_data)

  

    rank_data_2 = FileHandler.read_binary("./test/rank_test_cache.bytes")
    proto_tool = ProtoCodec()
    rank_data2 = unpad(rank_data_2)
    decode_data = proto_tool.decode(11108, rank_data2, is_restore_byte_from_base64=False)

    print(decode_data)
    # FileHandler.write_json()

    # from google.protobuf.message import Message
    # from google.protobuf.json_format import ParseDict, MessageToDict

    # import modules.score_boss_rank_pb2 as rank_pb
    # # print(decode_data)
    # parser = rank_pb.ScoreBossRankInfo() # type: ignore
    # parser.ParseFromString(rank_data2)
    # # print(parser)

    # dict_msg = MessageToDict(parser)
    # print(dict_msg)

if __name__ == '__main__':
    main()
