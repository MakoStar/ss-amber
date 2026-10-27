#!/usr/bin/env python3

import base64
from dataclasses import dataclass, field
from typing import Any, ClassVar, Dict, List, Optional, Tuple
from utils.file_utils import FileHandler

@dataclass
class PotentialConfig:
    Id: int = 0
    MasterSpecificPotentialIds: List[int] = field(default_factory=list)
    AssistSpecificPotentialIds: List[int] = field(default_factory=list)
    CommonPotentialIds: List[int] = field(default_factory=list)
    MasterNormalPotentialIds: List[int] = field(default_factory=list)
    AssistNormalPotentialIds: List[int] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> PotentialConfig:
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})


CharPotentialMap = Dict[int, PotentialConfig]


def load_char_potential(json_path: str) -> Optional[CharPotentialMap]:
    char_potential_data = FileHandler.read_json(json_path)
    if not char_potential_data or not isinstance(char_potential_data, dict):
        return None
    return {
        int(str_id): PotentialConfig.from_dict(config_data)
        for str_id, config_data in char_potential_data.items()
    }

class PreselectionDataBuilder:
    BIT_BUFFER: ClassVar[List[int]] = [] 
    CHAR_POTENTIAL_MAP: CharPotentialMap = {}
    
    @classmethod
    def set_char_potential_data(cls, char_potential_data: Optional[CharPotentialMap]):
        if char_potential_data is None:
            raise RuntimeError("The char potential data is empty")
        cls.CHAR_POTENTIAL_MAP = char_potential_data

    @staticmethod
    def _to_uint32(num: Any) -> int:
        num = int(num or 0)
        return max(0, min(num, 4294967295))
    
    @classmethod
    def _add_bit(cls, bit: int):
        cls.BIT_BUFFER.append(bit & 1)

    @classmethod
    def _write_bits(cls, value: int, num_bits: int):
        for i in range(num_bits - 1, -1, -1):
            cls._add_bit((value >> i) & 1)

    @classmethod
    def _pack_potential(cls, all_ids: List[int], potentials: List[Dict[str, Any]], special: bool):
        for pid in all_ids:
            level = 0
            for data in potentials:
                if data.get("PotentialId") == pid: 
                    level = data.get("Level", 0)
                    break
            
            if special:
                cls._write_bits(1 if level > 0 else 0, 1)
            else:
                cls._write_bits(level, 3)

    @classmethod
    def write_char_id_bits(cls, team_obj: dict):
        chars: List[Dict[str, int]] = team_obj.get("Chars", [])
        for v in chars:
            char_id = v.get("Id", 0)
            if char_id == 0:
                return 
            cls._write_bits(cls._to_uint32(char_id), 32)

    @classmethod
    def get_potential_data_by_char_id(cls, char_id: int):
        return cls.CHAR_POTENTIAL_MAP.get(char_id)

    @classmethod
    def write_char_potential(cls, team_obj: dict):
        chars: List[Dict[str, int]] = team_obj.get("Chars", [])
        potentials: List[Dict[str, int]] = team_obj.get("Potentials", [])
        for k, v in enumerate(chars):
            id = v.get("Id", 0)
            if id == 0:
                return
            potential_cfg = cls.get_potential_data_by_char_id(id)
            # print(potential_cfg)
            if potential_cfg is not None:
                if k == 0:
                    cls._pack_potential(potential_cfg.MasterSpecificPotentialIds, potentials, True)
                    cls._pack_potential(potential_cfg.MasterNormalPotentialIds, potentials, False)
                    cls._pack_potential(potential_cfg.CommonPotentialIds, potentials, False)
                else:
                    cls._pack_potential(potential_cfg.AssistSpecificPotentialIds, potentials, True)
                    cls._pack_potential(potential_cfg.AssistNormalPotentialIds, potentials, False)
                    cls._pack_potential(potential_cfg.CommonPotentialIds, potentials, False)

    @classmethod
    def _bits_to_bytes(cls) -> bytes:
        bit_pos = len(cls.BIT_BUFFER)
        buf = bytearray()
        for i in range(0, bit_pos, 8):
            byte = 0
            for j in range(8):
                byte <<= 1
                if i + j < bit_pos:
                    byte |= cls.BIT_BUFFER[i + j]
            buf.append(byte)
        return bytes(buf)
                     
    @classmethod
    def get_preselection_data(cls):
        data = cls.BIT_BUFFER
        # cls._reset_buffer()
        return bytes(cls.BIT_BUFFER)
    
    @classmethod
    def get_preselection_base64(cls) -> str:
        compressed = cls._bits_to_bytes()
        return base64.b64encode(compressed).decode('ascii')

    @classmethod
    def _reset_buffer(cls):
        cls.BIT_BUFFER = []

def get_team_build_score(team_obj: Dict[str, Any]) -> int:
    return team_obj.get("BuildScore", 0)

def pack_potential_data(char_potential: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    result_list: List[Dict[str, Any]] = []
    for team_map in char_potential:
        team_map_cache = team_map.copy()
        PreselectionDataBuilder.write_char_id_bits(team_map)
        PreselectionDataBuilder.write_char_potential(team_map)
        data = PreselectionDataBuilder.get_preselection_data()
        base64_str = PreselectionDataBuilder.get_preselection_base64()
        PreselectionDataBuilder._reset_buffer()
        # print(data.hex())
        print(base64_str)
        build_score = get_team_build_score(team_map)
        build_level = PlayerBuildData.get_build_rank_level(build_score)
        team_map_cache.update({
            "RecordRank": str(build_level),
            "BuildCode": base64_str
        })
        result_list.append(team_map_cache)
    return result_list
        



class PlayerBuildData:
    BUILD_RANK: list[Dict[str, Any]] = []
    BUILD_RANK_COUNT: int = 0


    @classmethod
    def load_rank_data(cls, path: str) -> None:
        data = FileHandler.read_json(path)
        if not data or not isinstance(data, dict):
            raise RuntimeError("The start tower build rank data is empty")
        cls.BUILD_RANK = list(data.values())
        cls.BUILD_RANK_COUNT = len(cls.BUILD_RANK)

    @classmethod
    def cal_build_rank(cls, n_score: int) -> Optional[Dict[str, Any]]:
        if cls.BUILD_RANK_COUNT == 0:
            return None
        map_rank = cls.BUILD_RANK[0]
        
        n_min = 0
        n_max = cls.BUILD_RANK_COUNT - 1
        
        while n_min <= n_max:
            n_middle = (n_min + n_max) // 2
            
            current = cls.BUILD_RANK[n_middle]
            is_last = (n_middle == cls.BUILD_RANK_COUNT - 1)
            in_range = (
                n_score >= current["MinGrade"] and 
                n_score < cls.BUILD_RANK[n_middle + 1]["MinGrade"]
            )
            
            if is_last or in_range:
                map_rank = current
                break
            elif n_score < current["MinGrade"]:
                n_max = n_middle - 1
            else:
                n_min = n_middle + 1
                
        return map_rank
    
    @classmethod
    def get_build_rank_level(cls, score: int) -> int:
        rank_data_map = cls.cal_build_rank(score)
        if not rank_data_map:
            return 0
        return rank_data_map.get("Level", 0)



def main():

    # max_build_rank, build_rank_level_data = load_star_tower_build_rank_json("./StarTowerBuildRank.json")
    
    PlayerBuildData.load_rank_data("./StarTowerBuildRank.json")

    char_potential_data = load_char_potential("./CharPotential.json")
    PreselectionDataBuilder.set_char_potential_data(char_potential_data)

    score_boss_rank_data = FileHandler.read_json("./score_boss_rank.json")
    if score_boss_rank_data and isinstance(score_boss_rank_data, dict):
        score_boss_rank_data_copy = score_boss_rank_data.copy()
        my_rank_data = score_boss_rank_data.get("Self")
        if my_rank_data and isinstance(my_rank_data, dict):
            teams = my_rank_data.get("Teams", [])
            update_teams = pack_potential_data(teams)
            score_boss_rank_data_copy["Self"]["Teams"] = update_teams

        other_rank_data = score_boss_rank_data.get("Rank")
        if other_rank_data and isinstance(other_rank_data, list):
            for key, rank_data_map in enumerate(other_rank_data):
                if not isinstance(rank_data_map, dict):
                    continue
                teams = rank_data_map.get("Teams", [])
                update_teams = pack_potential_data(teams)
                score_boss_rank_data_copy["Rank"][key]["Teams"] = update_teams
        FileHandler.write_json(score_boss_rank_data_copy, "./test/test_build_rank_data.json")


if __name__ == "__main__":
    main()
