#!/usr/bin/env python3
import time
from typing import ClassVar
from datetime import datetime, timezone

from config.vendor_service import VendorKey, VendorService


class ClientManager:
    _instance = None
    DT197011: ClassVar[datetime] = datetime(1970, 1, 1, tzinfo=timezone.utc)
    
    def __init__(self):
        self.delta: int = 0
        self.server_time_stamp: int = 0
        self._client_sync_uptime: int = 0
        self.backupServerUrlPrefix: str = "bak-"
        self._cached_server_time_stamp: int = 0
        self._start_monotonic: float = time.monotonic()
          
    @property
    def realtime_since_startup(self) -> float:
        return time.monotonic() - self._start_monotonic
    
    @staticmethod
    def get_server_meta_key(region: str):
        return VendorService.get_key(region, VendorKey.SERVER_META)

    @staticmethod
    def get_server_garble_key(region: str):
        return VendorService.get_key(region, VendorKey.SERVER_GARBLE)

    @staticmethod
    def get_review_server_meta_key(region: str):
        return VendorService.get_key(region, VendorKey.REVIEW_SERVER_META)
    
    @staticmethod
    def get_review_server_garble_key(region: str):
        return VendorService.get_key(region, VendorKey.REVIEW_SERVER_GARBLE)

    @staticmethod
    def get_Instance():
        if not ClientManager._instance:
            ClientManager._instance = ClientManager()
        return ClientManager._instance


    @staticmethod
    def get_client_time_stamp() -> int:
        now_utc = datetime.now(timezone.utc)
        delta = now_utc - ClientManager.DT197011
        total_seconds = delta.total_seconds()
        return round(total_seconds)
    
    
    @staticmethod
    def get_server_time_stamp() -> int:
        manager = ClientManager.get_Instance()
        cache_server_ts = manager._cached_server_time_stamp
        cache_client_sync_ts = manager._client_sync_uptime
        if cache_server_ts == 0:
            raise RuntimeError("Unsynced. Call mark_server_timestamp")
        current_sync_time = int(manager.realtime_since_startup)
        elapsed = current_sync_time - cache_client_sync_ts
        return cache_server_ts + elapsed

    
    @staticmethod
    def get_backup_server_url(url: str) -> str:
        manager = ClientManager.get_Instance()
        if not manager:
            return url
        url_prefix = manager.backupServerUrlPrefix
        if not url_prefix or not url:
            return url
        separator = "://"
        index = url.find(separator)
        if index == -1:
            return url_prefix + url
        else:
            protocol_part = url[:index + len(separator)]
            path_part = url[index + len(separator):]
            return protocol_part + url_prefix + path_part
    
    
def main():
    from utils.logger_utils import logger
    original_url = "https://nova-static.yostar.cn"
    backup_url = ClientManager.get_backup_server_url(original_url)
    logger.info(original_url)
    logger.info(backup_url)
    server_meta_key = ClientManager.get_server_meta_key("CN")
    logger.info(server_meta_key)

if __name__ == "__main__":
    main()
