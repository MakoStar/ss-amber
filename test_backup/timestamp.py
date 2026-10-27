import time

class GameTimeSync:
    def __init__(self):
        self._cached_server_ts: int = 0
        self._sync_monotonic_base: int = 0
        self._time_offset: int = 0

    # HttpNetworkManager.MarkServerTimeStamp
    def mark_server_timestamp(self, server_timestamp: int, client_timestamp: int):
        self._cached_server_ts = server_timestamp
        self._time_offset = server_timestamp - client_timestamp
        raw_realtime = time.monotonic()
        self._sync_monotonic_base = int(raw_realtime)

    # ClientManager.get_serverTimeStamp
    def get_server_timestamp(self) -> int:
        if self._cached_server_ts == 0:
            raise RuntimeError("未初始化，请先调用 mark_server_timestamp")
        elapsed = time.monotonic() - self._sync_monotonic_base
        return self._cached_server_ts + int(elapsed)
    
    @property
    def display_time_offset(self) -> int:
        return self._time_offset
    

if __name__ == "__main__":
    # 1780096859
    sync_mgr = GameTimeSync()
    
    # 假设抓包/解密得到服务端下发的时间戳为 1748567220
    sync_mgr.mark_server_timestamp(1748567220, int(time.time()))
    
    # 模拟游戏运行 5.8 秒后获取时间
    time.sleep(5.8)
    current_server_ts = sync_mgr.get_server_timestamp()
    
    # 预期输出: 1748567225 (1748567220 + int(5.8))
    print(f"当前还原的服务器时间戳: {current_server_ts}") 