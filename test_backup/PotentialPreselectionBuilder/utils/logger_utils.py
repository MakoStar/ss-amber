#!/usr/bin/env python3
import logging

import coloredlogs


logging.addLevelName(logging.DEBUG, "DEBU")
logging.addLevelName(logging.INFO, "INFO")
logging.addLevelName(logging.WARNING, "WARN")
logging.addLevelName(logging.ERROR, "ERRO")
logging.addLevelName(logging.CRITICAL, "CRIT")

logger_level_styles = {
    "debu": {"color": "white", "faint": True},
    "info": {"color": "green", "bold": True},
    "warn": {"color": "yellow", "faint": True},
    "erro": {"color": "red", "bold": True},
    "crit": {"color": "red", "background": "white"}
}

coloredlogs.install(
    level="DEBUG",
    fmt="[%(asctime)s][%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    level_styles=logger_level_styles,
    isatty=True
)

logger = logging.getLogger(__name__)

class LogHelper:
    COLOR_CYAN = "\033[96m"
    COLOR_RESET = "\033[0m"

    @classmethod
    def log_text(cls, text: str):
        message = f"{cls.COLOR_CYAN}{text}{cls.COLOR_RESET}"
        logger.info(message)

    @classmethod
    def log_header(cls, title: str, sep_count: int = 17):
        message = f"{cls.COLOR_CYAN}{"="*sep_count}[ {title} ]{"="*sep_count}{cls.COLOR_RESET}"
        logger.info(message)