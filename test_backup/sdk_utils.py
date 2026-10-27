#!/usr/bin/env python3
from os import PathLike
from pathlib import Path
from typing import Any, Dict, Union
 
from utils.logger_utils import logger
from utils.func_utils import FuncUtils
from utils.file_utils import FileHandler
from config.constants import SDKCachePathMapping, SDKCustomConfigs

    
class SDKDataExtractor:
    @staticmethod
    def load_sdk_data(file_path: Path, encoding: str = "utf-8-sig") -> Dict[str, Any]:
        data = FileHandler.read_json(file_path, encoding=encoding)
        if not data or not isinstance(data, dict):
            raise RuntimeError("SDK data is empty or not a dict")
        return data
    

    @staticmethod
    def get_sdk_local_cache_path_by_region(region: str) -> Path:
        path_prefix = Path(SDKCustomConfigs.SAVE_PATH_PREFIX)
        return path_prefix / SDKCachePathMapping[region].value
    
    @staticmethod
    def parse_data_by_key(key: str, data: Dict[str, Any]) -> Any:
        return FuncUtils.get_json_nested_value(data, key)

    @classmethod
    def get_local_sdk_data(cls, region: str) -> Dict[str, Any]:
        file_path = cls.get_sdk_local_cache_path_by_region(region)
        return cls.load_sdk_data(file_path)
    

    @classmethod
    def get_local_cache_value_by_key(cls, region: str, data_key: str) -> Any:
        sdk_cache_data = cls.get_local_sdk_data(region)
        return cls.parse_data_by_key(data_key, sdk_cache_data)

    
    @classmethod
    def get_sdk_config_data(cls, file_path: Union[str, PathLike]) -> Dict[str, Any]:
        return cls.load_sdk_data(Path(file_path))
    
    @classmethod
    def get_sdk_config_data_from_file_path(cls, file_path: Union[str, PathLike], key: str) -> Any:
        sdk_config_data = cls.get_sdk_config_data(file_path)
        return cls.parse_data_by_key(key, sdk_config_data)
    

    @classmethod
    def get_sdk_config_value_by_key(cls, sdk_data: Dict[str, Any], key: str) -> Any:
        return cls.parse_data_by_key(key, sdk_data)


    @staticmethod
    def concat_sdk_config_path(region: str) -> Path:
        return Path(SDKCustomConfigs.SDK_CONFIG_PATH_PREFIX) / region / SDKCustomConfigs.SDK_CONFIG_NAME


def main():
    # Test: Get user login data from local cache directory
    cn_local_sdk_data = SDKDataExtractor.get_local_sdk_data("CN")
    logger.info(cn_local_sdk_data)
    cn_sdk_user_info = SDKDataExtractor.get_local_cache_value_by_key("CN", "UserInfo.ID")
    logger.info(cn_sdk_user_info)

    # # Overseas channel SDKs have different config data formats
    # jp_local_sdk_data = SDKDataExtractor.get_local_sdk_data("JP")
    # logger.info(jp_local_sdk_data)
    # jp_sdk_user_info = SDKDataExtractor.get_local_sdk_data_value_by_key("JP", "Cache_Info_Dict_Key")
    # logger.info(jp_sdk_user_info)
    # jp_login_uid = SDKDataExtractor.get_local_cache_value_by_key("JP", "ID")
    # logger.info(jp_login_uid)
    # jp_login_token = SDKDataExtractor.get_local_cache_value_by_key("JP", "Token")
    # logger.info(jp_login_token)
    # # jp_login_uid = SDKDataExtractor.get_local_sdk_data_value_by_key("JP", "Cache_Info_Dict_Key.LOGIN_UID")
    # # logger.info(jp_login_uid)
    # jp_all_user_login_history = SDKDataExtractor.get_local_cache_value_by_key("JP", "all_user_login_history")
    # logger.info(jp_all_user_login_history)
    # jp_login_first_user = SDKDataExtractor.get_local_cache_value_by_key("JP", "all_user_login_history.0")
    # logger.info(jp_login_first_user)
    # jp__login_name = SDKDataExtractor.get_local_cache_value_by_key("JP", "all_user_login_history.0.LOGIN_NAME")
    # logger.info(jp__login_name)

    # region = "CN"
    # sdk_config_path = Path(SDKCustomConfigs.SDK_CONFIG_PATH_PREFIX) / region / SDKCustomConfigs.SDK_CONFIG_NAME
    # sdk_config_data = SDKDataExtractor.get_sdk_config_data(sdk_config_path)
    # logger.info(sdk_config_data)
    # cn_sdk_url = SDKDataExtractor.get_sdk_config_data_from_file_path(sdk_config_path, "sdk_url")
    # logger.info(cn_sdk_url)


if __name__ == '__main__':
    main()
