#!/usr/bin/env python3
from pathlib import Path
from typing import Any, Dict, List, Optional,get_type_hints

from utils.logger_utils import logger
from utils.sdk_utils import SDKDataExtractor
from config.constants import RegionConfigs, SDKConstConfigs, SDKCustomConfigs


class SDKManager(SDKDataExtractor):
    def __init__(self) -> None:
        self.all_region_key: List[str] = list(get_type_hints(RegionConfigs).keys())
        self.all_region_sdk_configs: Dict[str, Dict[str, Any]] = {}
        self.load_all_region_sdk_config()

    def load_all_region_sdk_config(self):
        for region in self.all_region_key:
            sdk_config_path = self.concat_sdk_config_path(region)
            sdk_data = self.get_sdk_config_data(sdk_config_path)
            self.all_region_sdk_configs[region] = sdk_data

    
    def get_all_region_sdk_configs(self) -> Dict[str, Any]:
        return self.all_region_sdk_configs or {}
    

    def get_config_data_by_region(self, region: str) -> Dict[str, Any]:
        if not self.all_region_sdk_configs:
            raise ValueError("All region sdk config data is empty")
        if region not in self.all_region_sdk_configs:
            raise KeyError("The region key not in sdk data")
        return self.all_region_sdk_configs.get(region, {})
    

    def get_sdk_config_value(self, region: str, key: Optional[str], log: str = "") -> Any:
        sdk_config_data = self.get_config_data_by_region(region)
        if key is None:
            logger.warning(log or f"The {region} sdk config key required")
            return None
        return self.get_sdk_config_value_by_key(sdk_config_data, key)
    

    def get_sdk_url(self, region: str) -> Optional[str]:
        sdk_url_key = SDKCustomConfigs.SDK_URL_KEYS.get(region)
        log = f"The {region} sdk url config key required"
        return self.get_sdk_config_value(region, sdk_url_key, log=log)


    def get_sdk_pid(self, region: str) -> Optional[str]:
        sdk_pid_key = SDKCustomConfigs.SDK_PID_KEYS.get(region)
        log = f"The {region} sdk pid config key required"
        return self.get_sdk_config_value(region, sdk_pid_key, log=log)
    

    def get_sdk_channel(self, region: str) -> Optional[str]:
        sdk_channel_key = SDKCustomConfigs.SDK_CHANNEL_KEYS.get(region)
        log = f"The {region} sdk channel config key required"
        sdk_channel_name = self.get_sdk_config_value(region, sdk_channel_key, log=log)
        if sdk_channel_name is None:
            sdk_channel_name = SDKConstConfigs.SDK_CHANNEL_MAP.get(region)
        return sdk_channel_name
    

    def get_sdk_version(self, region: str) -> Optional[str]:
        return SDKConstConfigs.SDK_VERSIONS_MAP.get(region)


    def get_sdk_platform(self, region: str) -> Optional[str]:
        return SDKConstConfigs.SDK_PLATFORM_MAP.get(region)




def main():
    from utils.file_utils import FileHandler
    sdk_manager = SDKManager()
    cn_sdk_configs = sdk_manager.get_config_data_by_region("CN")
    # logger.info(cn_sdk_configs)

    all_region_sdk_configs = sdk_manager.get_all_region_sdk_configs()
    # FileHandler.write_json(all_region_sdk_configs, "./test/all_region_sdk_configs.json")

    # SDK api url
    logger.info(sdk_manager.get_sdk_url("CN")) # https://sdk-api.yostar.cn
    logger.info(sdk_manager.get_sdk_url("EN")) # https://en-sdk-api.yostarplat.com
    logger.info(sdk_manager.get_sdk_url("JP")) # https://jp-sdk-api.yostarplat.com
    logger.info(sdk_manager.get_sdk_url("KR")) # https://jp-sdk-api.yostarplat.com
    logger.info(sdk_manager.get_sdk_url("TW")) # https://jp-sdk-api.yostarplat.com

    # SDK pid
    logger.info(sdk_manager.get_sdk_pid("CN")) # CN-NOVA
    logger.info(sdk_manager.get_sdk_pid("EN")) # US-NOVA
    logger.info(sdk_manager.get_sdk_pid("JP")) # JP-NOVA
    logger.info(sdk_manager.get_sdk_pid("KR")) # KR-NOVA
    logger.info(sdk_manager.get_sdk_pid("TW")) # TW-NOVA

    # SDK channel
    logger.info(sdk_manager.get_sdk_channel("CN")) # official
    logger.info(sdk_manager.get_sdk_channel("EN")) # None
    logger.info(sdk_manager.get_sdk_channel("JP")) # None
    logger.info(sdk_manager.get_sdk_channel("KR")) # None
    logger.info(sdk_manager.get_sdk_channel("TW")) # None



if __name__ == '__main__':
    main()
