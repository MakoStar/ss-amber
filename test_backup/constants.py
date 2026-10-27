#!/usr/bin/env python3
from enum import Enum
from pathlib import Path
from dataclasses import dataclass
from typing import Any, Dict, List, Tuple

class RegionConfigs:
    CN: Dict[str, Any] = {}
    EN: Dict[str, Any] = {}
    JP: Dict[str, Any] = {}
    KR: Dict[str, Any] = {}
    TW: Dict[str, Any] = {}

class FileRuleConfigs:
    EXT_BIN: str    = ".bin"
    EXT_JSON: str   = ".json"
    EXT_LUA: str    = ".lua"
    EXT_BYTES: str  = ".bytes"
    EXT_ARCX: str   = ".arcx"
    EXT_ARCH: str   = ".arch"
    EXT_HTML: str   = ".html"
    EXT_TEXT: str   = ".txt"

    EXT_UPDATE_MANIFEST: str = ".ss_win.mani"

class DirectoryConfigs:
    SAVE_DATA_FOLDER: str =  "data_storage"  

class FilePathConfig:
    MSG_ID_MAP_JSON: str          = "config/msg_id_map.json"
    SDK_CONFIG_SETTINGS_JSON: str = "config/sdk_config/CN/SDKConfigSettings.json"

class SavePathConfigs:
    SERVER_LIST: str = f"{DirectoryConfigs.SAVE_DATA_FOLDER}/server_list" 
    NOTICE_LIST: str = f"{DirectoryConfigs.SAVE_DATA_FOLDER}/notice_list" 
    NOTICE_ITEM: str = "notice_items"

@dataclass(frozen=True)
class ServerConfig:
    url: str
    key: str

class StaticResourceServerConfigs(Enum):
    CN = ServerConfig("https://nova-static.yostar.cn", "Xf&FRcsYm48cJ2A@")
    EN = ServerConfig("https://nova-static.stellasora.global", "ma5Dn2FhC*Xhxy%c")
    JP = ServerConfig("https://nova-static.stellasora.jp", "ZnUFA@S9%4KyoryM")
    KR = ServerConfig("https://nova-static.stellasora.kr", "U9cjHuwGDDx&$drn")
    TW = ServerConfig("https://nova-static.stargazer-games.com", "owGYVDmfHrxi^4pm")


class ServerRouteConfigs:
    RES_WIN: str          = "/res/win/"
    META_WIN: str         = "/meta/win.html"
    META_SERVER_LIST: str = "/meta/serverlist.html"
    NOTICE_LIST: str      = "/notice/noticelist.html"

    
class RequestConfigs:
    SDK_POST_HEADERS: Dict[str, str] = {
        "Accept": "*/*",
        "Authorization": "",
        "Accept-Encoding": "deflate, gzip",
        "X-Unity-Version": "2022.3.62f2",
        "Content-Type": "application/json",
        "User-Agent": "UnityPlayer/2022.3.62f2 (UnityWebRequest/1.0, libcurl/8.10.1-DEV)"
    }

    STATIC_RESOURCE_SERVER_GET_HEADERS: Dict[str, str] = {
        "Accept-Encoding": "deflate, gzip",
        "X-Unity-Version": "2022.3.62f2",
        "User-Agent": "UnityPlayer/2022.3.25f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)"
    }

    NOVA_API_TCP_LINK_HEADERS: Dict[str, str] = {
        "User-Agent": "UnityPlayer/2022.3.62f2 (UnityWebRequest/1.0, libcurl/8.10.1-DEV)",
        "Accept": "*/*",
        "Accept-Encoding": "deflate, gzip",
        "Content-Type": "application/octet-stream",
        "X-Unity-Version": "2022.3.62f2",
    }
    
    TOTAL: int                  = 3
    VERIFY: bool                = False
    BACKOFF_FACTOR: int         = 1
    RAISE_ON_STATUS: bool       = True
    TIMEOUT: Tuple[int, int]    = (10, 15)
    ALLOWED_METHODS: List[str]  = ["GET", "POST"]
    STATUS_FORCELIST: List[int] = [429, 500, 502, 503, 504]


class HttpNetworkManagerConfig:
    # 32 byte
    KEY_3: bytes = b"QW*Wi7fKjLk!T82Qf2nEGZA%nSC!D9qV"
    # 62 byte
    ARR_BYTE: bytes = b"abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    # 96 byte
    DH_P: bytearray = bytearray([
        0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF,
        0xC9, 0x0F, 0xDA, 0xA2, 0x21, 0x68, 0xC2, 0x34,
        0xC4, 0xC6, 0x62, 0x8B, 0x80, 0xDC, 0x1C, 0xD1, 
        0x29, 0x02, 0x4E, 0x08, 0x8A, 0x67, 0xCC, 0x74,
        0x02, 0x0B, 0xBE, 0xA6, 0x3B, 0x13, 0x9B, 0x22, 
        0x51, 0x4A, 0x08, 0x79, 0x8E, 0x34, 0x04, 0xDD,
        0xEF, 0x95, 0x19, 0xB3, 0xCD, 0x3A, 0x43, 0x1B, 
        0x30, 0x2B, 0x0A, 0x6D, 0xF2, 0x5F, 0x14, 0x37,
        0x4F, 0xE1, 0x35, 0x6D, 0x6D, 0x51, 0xC2, 0x45, 
        0xE4, 0x85, 0xB5, 0x76, 0x62, 0x5E, 0x7E, 0xC6,
        0xF4, 0x4C, 0x42, 0xE9, 0xA6, 0x3A, 0x36, 0x20, 
        0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF
    ])

@dataclass
class SDKApiConfigs:
	NET_SERVICE_APP_GETSETTING = "common/config";
	NET_SERVICE_APP_GETCODE = "common/client-code";
	NET_COMMON_USER_AGREEMENT = "common/agreement";
	NET_COMMON_GEO_IP = "common/geo-ip";
	NET_USER_LOGIN = "user/login";
	NET_ORDER_DETAIL = "order/detail";
	NET_USER_QUICK_LOGIN = "user/quick-login";
	NET_USER_IDENTITY_AUTH = "health-game/identity-auth";
	NET_ORDER_PRODUCTS = "order/products";
	NET_ORDER_CREATE = "order/create";
	NET_USER_LINK = "user/link";
	NET_USER_RELINK = "user/relink";
	NET_USER_SURVEY = "user/survey";
	NET_SERVICE_USER_DETAIL = "user/detail";
	NET_SERVICE_USER_SET_INFO = "user/set-info";
	NET_USER_SEND_SMS = "user/send-sms";
	NET_USER_SEND_EMAIL = "user/send-email";
	NET_HEALTH_GAME_DURATION = "health-game/duration";
	NET_USER_IDENTITY_AUTH_SEND = "user/identity-auth/send";
	NET_USER_IDENTITY_AUTH_VERIFY = "user/identity-auth/verify";
	NET_USER_DESTROY = "user/destroy";
	NET_USER_CANCEL_DESTROY = "user/cancel-destroy";
	NET_USER_CHECK_TEXT = "user/check-text";
	NET_HEARTBEAT_PULSE = "heartbeat/pulse";
	NET_USER_CHECK_CAPTCHA = "user/check-captcha";
	NET_USER_DEVICE_LIST = "user/device/list";
	NET_USER_DEVICE_REMOVE = "user/device/remove";
	NET_HEALTH_UPLOAD = "health-game/identity-auth/upload";
	NET_YOSTAR_TOKEN = "yostar/gen-token";
	NET_CUSTOMER_IP = "api/open/ip";
	THIRD_URL = "https://account.yostar.cn/cn-ba/shared_list";
	CHECK_TEXT = "user/check-text";
	CUSTOMER_QUIRY_URL = "api/open/red_point";


class SDKConstConfigs:
    SDK_VERSION_NAME: str = "1.14.4"
    PRIVATE_KEY: str      = "MIICXQIBAAKBgQDBdHUbBS5ZEnYbmLzUagVUD+WnG3h7vtPIb6lxLsIONtE35JEIPY3Q6+Klv+mMAR2f8yoxp/OAD2QGwOhpMVT7HK8HyDN6W4mjx6D61/5k3FhHRfokFk4pyJWxCiccqO6tzMgbyqNB8W2vH9qryGdKKmjoeKfyhCKjfI5mI5QSrQIDAQABAoGBALUUrn0xV1X26ukgCjkGWKB8FOpb02Z5lEG9C60vKGQnuaUI5R0CiRmzgz7FKfZsIO/UrH04ibwoK+gKcEHu9GxL0+qjqoq1KgNRhy3nqSqk1EhPmLxfUaaCdGBBI5p4Bb8RAvtCwRABzkYobeZBQcOwSa/az0lpx4+IJu1wZAsdAkEA7RVtp6ia/QAOJWg2ikQpYDAWB7XtVb8Q/kpGodkLCDbJbxS9+6iXHpnjoGQicwR/AnIqWyp8liPC6agU4hoGowJBANDj4sQj+F8l24KjM04aTf0V+NCXr0rhjvKNm1GEIhz56iNxlq5OdMcsv9B88puwvDMN7pvjm/4O3Pgt6tVlJm8CQHa9L7EzoYQq3ergOcigALT7AF2WQSqbyfAB1UREBuFzRwmKMuhydFVQL4/p9tLyIoZgFVSZf9JWUM1jcCoZbM8CQBc+A/FG/0+26qGyfvblvl+2niS3e+2dA0bBstJzHUiUFhUzgkyKtjujIwSTonroQ0h6+F2oCadPCA8lLMfppUkCQQCAUYlW1Ys3DgUi+3gDZbhWqQajojfYU5PbhxhlZwc52TnwB+07yrrBu1yzzb0LbDWSrJUlNL2UZ438GGqrWJ0l"

    SDK_VERSIONS_MAP: Dict[str, str] = {
        "CN": "1.14.4",
        "EN": "4.14.3",
        "JP": "4.14.3",
        "KR": "4.14.3",
        "TW": "4.14.3"
    }

    SDK_CHANNEL_MAP: Dict[str, str] = {
        "CN": "official",
        "EN": "pc",
        "JP": "pc",
        "KR": "pc",
        "TW": "pc"
    }

    SDK_LANG_MAP: Dict[str, str] = {
        "CN": "ChineseSimplified",
        "EN": "pc",
        "JP": "pc",
        "KR": "pc",
        "TW": "pc"
    }

    SDK_PLATFORM_MAP: Dict[str, str] = {
        "CN": "pc",
        "EN": "pc",
        "JP": "pc",
        "KR": "pc",
        "TW": "pc"
    }


class SDKCachePathMapping(Enum):
    CN = "RoamingStar/xtlr/CN_SDK_Cache/official/sdk_cn_official_userinfo"
    EN = "YOSTAR (HONG KONG) LIMITED/StellaSora/YoSDK_UserInfo_en"
    JP = "Yostar, Inc_/StellaSora/YoSDK_UserInfo_jp"
    KR = "YOSTAR (HONG KONG) LIMITED/StellaSora/YoSDK_UserInfo_kr"
    TW = "Stargazer HongKong Limited/StellaSora/YoSDK_UserInfo_tw"

class ServerChannelConfigs:
    OFFICIAL = "official"

class SDKCustomConfigs:
    APP_INFO_FILE_NAME: str     = "app.info"
    SAVE_PATH_PREFIX: Path      = Path.home() / "AppData/LocalLow"
    SDK_CONFIG_NAME: str        = "SDKConfigSettings"
    SDK_CONFIG_PATH_PREFIX: str = "config/sdk_config_settings/"

    SDK_URL_KEYS: Dict[str, str] = {
        "CN": "sdk_url",
        "EN": "Regions.En.Sdk_Url",
        "JP": "Regions.Jp.Sdk_Url",
        "KR": "Regions.Kr.Sdk_Url",
        "TW": "Regions.Tw.Sdk_Url",
    }

    SDK_PID_KEYS: Dict[str, str] = {
        "CN": "sdk_pid",
        "EN": "Regions.En.Sdk_Pid",
        "JP": "Regions.Jp.Sdk_Pid",
        "KR": "Regions.Kr.Sdk_Pid",
        "TW": "Regions.Tw.Sdk_Pid",
    }

    SDK_CHANNEL_KEYS: Dict[str, str] = {
        "CN": "channel",
        "EN": "",
        "JP": "",
        "KR": "",
        "TW": "",
    }