# logger.py
"""
项目日志模块。
所有关键事件、FFmpeg 命令、错误追踪写入 lrc2video.log。
"""

import logging
import os
from datetime import datetime
from pathlib import Path

_LOG_FILE = Path(__file__).parent / "lrc2video.log"
_MAX_SIZE = 5 * 1024 * 1024  # 5 MB，超出后轮转

_logger = None


def _setup_logger() -> logging.Logger:
    """初始化文件日志记录器（首次调用时创建）。"""
    global _logger
    if _logger is not None:
        return _logger

    _logger = logging.getLogger("lrc2video")
    _logger.setLevel(logging.DEBUG)

    # 文件 handler: 轮转（旧日志保留 .log.1）
    if _LOG_FILE.exists() and _LOG_FILE.stat().st_size > _MAX_SIZE:
        backup = Path(str(_LOG_FILE) + ".1")
        backup.unlink(missing_ok=True)
        _LOG_FILE.rename(backup)

    fh = logging.FileHandler(_LOG_FILE, encoding="utf-8")
    fh.setLevel(logging.DEBUG)

    fmt = logging.Formatter(
        "%(asctime)s [%(levelname)-7s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    fh.setFormatter(fmt)
    _logger.addHandler(fh)

    # 也输出到 stderr（方便控制台查看）
    sh = logging.StreamHandler()
    sh.setLevel(logging.WARNING)
    sh.setFormatter(fmt)
    _logger.addHandler(sh)

    _logger.info("=" * 60)
    _logger.info("LRC-Video-Generator 启动")
    return _logger


def get_logger() -> logging.Logger:
    return _setup_logger()


def log_ffmpeg_command(cmd: list, context: str = "") -> None:
    """记录 FFmpeg 完整命令行。"""
    lg = get_logger()
    full_cmd = " ".join(str(c) for c in cmd)
    label = f"[{context}] " if context else ""
    lg.info(f"{label}FFmpeg 命令:\n{full_cmd}")


def log_error(error: Exception, context: str = "") -> None:
    """记录异常及完整堆栈。"""
    lg = get_logger()
    label = f"[{context}] " if context else ""
    import traceback
    tb = traceback.format_exc()
    lg.error(f"{label}{error}\n{tb}")


def log_event(message: str) -> None:
    """记录一般事件。"""
    get_logger().info(message)