"""
Session Analysis Module - Phân tích phiên cược xúc xắc
"""

import requests
import json
from datetime import datetime
from typing import Dict, Any, List


class BettingSession:
    """Lớp biểu diễn một phiên cược"""

    def __init__(self, data: Dict[str, Any]):
        """Khởi tạo phiên cược từ dữ liệu API"""
        self.data = data
        self.parse_data()

    def parse_data(self):
        """Parse dữ liệu từ API response"""
        self.phien = self.data.get("phien", "N/A")
        self.ket_qua = self.data.get("ket_qua", "N/A")
        self.xuc_xac = [
            self.data.get("xuc_xac_1", 0),
            self.data.get("xuc_xac_2", 0),
            self.data.get("xuc_xac_3", 0),
        ]
        self.tong = self.data.get("tong", 0)

        # Thông tin cược
        betting_info = self.data.get("betting_info", {})
        self.nguoi_cuoc = betting_info.get("nguoi_cuoc", {})
        self.tien_cuoc = betting_info.get("tien_cuoc", {})
        self.tong_nguoi_cuoc = betting_info.get("tong_nguoi_cuoc", 0)
        self.tong_tien_cuoc = betting_info.get("tong_tien_cuoc", "0")

        # Thời gian
        self.update_at = self.data.get("update_at", "N/A")
        self.tick_update_at = self.data.get("tick_update_at", "N/A")
        self.md5_raw = self.data.get("md5_raw", "N/A")

    def get_info(self) -> Dict[str, Any]:
        """Lấy thông tin phiên cược"""
        return {
            "phien": self.phien,
            "ket_qua": self.ket_qua,
            "xuc_xac": self.xuc_xac,
            "tong": self.tong,
            "nguoi_cuoc_tai": self.nguoi_cuoc.get("tai", 0),
            "nguoi_cuoc_xiu": self.nguoi_cuoc.get("xiu", 0),
            "tien_cuoc_tai": self.tien_cuoc.get("tai", "0"),
            "tien_cuoc_xiu": self.tien_cuoc.get("xiu", "0"),
            "tong_nguoi_cuoc": self.tong_nguoi_cuoc,
            "tong_tien_cuoc": self.tong_tien_cuoc,
            "update_at": self.update_at,
        }

    def __str__(self) -> str:
        """String representation"""
        return f"Phiên {self.phien}: Kết quả {self.ket_qua} ({self.xuc_xac}) = {self.tong}"
