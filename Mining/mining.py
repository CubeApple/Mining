import json
import os
import pygame
from pygame.font import SysFont
from pygame.surface import Surface
from pygame.color import Color
from typing import Tuple, List, Dict, Union, Sequence, overload
import random
import math
import numpy as np
import time
from itertools import product
import decimal
from decimal import Decimal


SAVE_FILE_NAME = "mining_data.json"

ColorValue = Union[Color, int, str, Tuple[int, int, int], Tuple[int, int, int, int], Sequence[int]]
decimal.getcontext().prec = 100
pygame.init()

surface_width, surface_height = 1280, 720
dis_width, dis_height = 1080, 620
info_width, info_height = surface_width, surface_height-dis_height
menu_width, menu_height = surface_width-dis_width, dis_height
dis_x, dis_y = 0, info_height
info_x, info_y = 0, 0
menu_x, menu_y = dis_width, info_height
surface = pygame.display.set_mode((surface_width, surface_height), pygame.SRCALPHA)
pygame.display.set_caption("Mining Rect Ore")
_font = pygame.sysfont.SysFont('font/Jua-Regular.ttf', 30)


sound_break_ore = pygame.mixer.Sound("Sound/Break-Ore.mp3")
sound_coin = pygame.mixer.Sound("Sound/Collect-Coin.mp3")
sound_buy_upgrade = pygame.mixer.Sound("Sound/Buy-Upgrade.mp3")
sound_move_tab = pygame.mixer.Sound("Sound/Move-Tab.mp3")
sound_equip_pick = pygame.mixer.Sound("Sound/Equip-Pickaxe.mp3")
sound_break_pick = pygame.mixer.Sound("Sound/Break-Pickaxe.mp3")
sound_guide_text = pygame.mixer.Sound("Sound/Tutorial-Jump.mp3")
sound_careful_text = pygame.mixer.Sound("Sound/Not-Unlocked.mp3")
sound_cave_main = pygame.mixer.Sound("Sound/Cave-Main.mp3")
sound_cave_wind1 = pygame.mixer.Sound("Sound/Cave-Wind1.mp3")
sound_cave_jumpsacre1 = pygame.mixer.Sound("Sound/Cave-JumpScare1.mp3")

dis = pygame.Surface((dis_width, dis_height), pygame.SRCALPHA)
info = pygame.Surface((info_width, info_height), pygame.SRCALPHA)
menu = pygame.Surface((menu_width, menu_height), pygame.SRCALPHA)
ore_upgrade_mask_dis = pygame.Surface((250, 30), pygame.SRCALPHA)
menu_mask_dis = pygame.Surface((menu_width, 80), pygame.SRCALPHA)
ore_info_dis = pygame.Surface((200, 150), pygame.SRCALPHA)
pickaxe_dis = pygame.Surface((300, 300), pygame.SRCALPHA)
pickhead_dis = pygame.Surface((300, 300), pygame.SRCALPHA)
pick_craft_dis = pygame.Surface((200, 50), pygame.SRCALPHA)
equipped_pickaxe_dis = pygame.Surface((300, 300), pygame.SRCALPHA)
st_dis = pygame.Surface((dis_width*2, dis_height*2), pygame.SRCALPHA)
st_line_dis = pygame.Surface((dis_width*2, dis_height*2), pygame.SRCALPHA)
st_info_dis = pygame.Surface((250, 250), pygame.SRCALPHA)
ach_info_dis = pygame.Surface((250, 250), pygame.SRCALPHA)
relic_paint = pygame.Surface((80, 80), pygame.SRCALPHA)
mouse_text = None

img_coin = pygame.transform.scale_by(pygame.image.load("image/Coin.png"), 4)
img_coin_s = pygame.transform.scale_by(pygame.image.load("image/Coin.png"), 3)
img_p_a_upgrade = pygame.image.load("image/Pa_upgrade.png")
img_p_m_upgrade = pygame.image.load("image/Pm_upgrade.png")
img_p_s_upgrade = pygame.image.load("image/Ps_upgrade.png")
img_cooldown = pygame.image.load("image/time_cooldown.png")



def draw_pickaxe():
    global equipped_pickaxe_dis
    pygame.draw.rect(ore_upgrade_mask_dis, (0, 0, 0, 128), (0, 0, 250, 30), 0, 5)
    pygame.draw.rect(ore_upgrade_mask_dis, (0, 0, 0, 0), (0, 0, 250, 30), 2, 5)
    menu_mask_dis.fill((0, 0, 0, 100))
    pygame.draw.rect(pick_craft_dis, (0, 0, 0, 128), (0, 0, 200, 50), 0, 5)
    pickaxe_dis.fill(pygame.SRCALPHA)
    pickhead_dis.fill(pygame.SRCALPHA)
    pygame.draw.circle(pickhead_dis, turn_brightness(pickaxe_list["wood"][-1], .8), (150, 210), 200)
    pygame.draw.circle(pickhead_dis, pickaxe_list["wood"][-1], (150, 210), 197)
    pygame.draw.circle(pickhead_dis, turn_brightness(pickaxe_list["wood"][-1], .8), (150, 210+50*(math.sqrt(40)-math.sqrt(7))), 353)
    pygame.draw.circle(pickhead_dis, (0, 0, 0, 0), (150, 210+50*(math.sqrt(40)-math.sqrt(7))), 350)
    pygame.draw.circle(pickhead_dis, (0, 0, 0, 0), (150, 210), 203, 3)
    pygame.draw.rect(pickaxe_dis, brown, (140, 0, 20, 300))
    pygame.draw.rect(pickaxe_dis, turn_brightness(brown, .8), (140, 0, 20, 300), 3)
    pickaxe_dis.blit(pickhead_dis, (0, 0))
    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 2), (140, 10), (160, 50*(math.sqrt(40)-math.sqrt(7))-140), 5)
    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 2), (160, 10), (140, 50*(math.sqrt(40)-math.sqrt(7))-140), 5)
    equipped_pickaxe_dis = pickaxe_dis.copy()

def save_data():
    data_to_save = {
        "coin": coin,
        "infinity": infinity,
        "pickaxe_list": pickaxe_list,
        "equipped_pickaxe": equipped_pickaxe,
        "skill_tree_lvl": skill_tree_lvl,
        "mineable": mineable,
        "ore_list": ore_list,
        "total_ore_info_list": total_ore_info_list,
        "ore_upgrade_list": ore_upgrade_list,
        "ore_respawn_time": ore_respawn_time,
        "ore_get_multiple_list": ore_get_multiple_list,
        "field": field,

        "ore_add": ore_add,
        "ore_multiple": ore_multiple,
        "ore_square": ore_square,

        "relic_value": relic_value,
        "relic_value_min": relic_value_min,
        "relic_value_max": relic_value_max,
        "relic_value_change_min": relic_value_change_min,
        "relic_value_change_max": relic_value_change_max,
        "relic_m_value": relic_m_value,
        "relic_m_value_min": relic_m_value_min,
        "relic_m_value_max": relic_m_value_max,
        "relic_m_value_change_min": relic_m_value_change_min,
        "relic_m_value_change_max": relic_m_value_change_max,
        "relic_s_value": relic_s_value,
        "relic_s_value_min": relic_s_value_min,
        "relic_s_value_max": relic_s_value_max,
        "relic_s_value_change_min": relic_s_value_change_min,
        "relic_s_value_change_max": relic_s_value_change_max,
        
        "right_click": right_click,
        "playtime": playtime,
        "menu_list": menu_list,
        "current_menu": current_menu,
        "is_tutorial": is_tutorial,
        "tuto_stage": tuto_stage
    }

    try:
        serializable_data = convert_decimal_to_serializable(data_to_save)
        with open(SAVE_FILE_NAME, "w", encoding="utf-8") as f:
            json.dump(serializable_data, f, indent=4, ensure_ascii=False)
        print("💾 게임 데이터가 성공적으로 저장되었습니다!")
    except Exception as e:
        print(f"⚠️ 저장 중 오류 발생: {e}")

def load_data():
    global coin, infinity, pickaxe_list, equipped_pickaxe, skill_tree_lvl, mineable, ore_list, total_ore_info_list, ore_upgrade_list, ore_respawn_time, ore_get_multiple_list, field
    global ore_add, ore_multiple, ore_square
    global relic_value, relic_value_min, relic_value_max, relic_value_change_min, relic_value_change_max
    global relic_m_value, relic_m_value_min, relic_m_value_max, relic_m_value_change_min, relic_m_value_change_max
    global relic_s_value, relic_s_value_min, relic_s_value_max, relic_s_value_change_min, relic_s_value_change_max
    global right_click, playtime, start_time, menu_list, current_menu, is_tutorial, tuto_stage
    
    if os.path.exists(SAVE_FILE_NAME):
        try:
            with open(SAVE_FILE_NAME, "r", encoding="utf-8") as f:
                loaded_data = json.load(f)

                loaded_data_decimal = dec(loaded_data)
                
                coin = loaded_data_decimal.get("coin", coin)
                infinity = loaded_data_decimal.get("infinity", infinity)
                pickaxe_list = loaded_data.get("pickaxe_list", pickaxe_list)
                equipped_pickaxe = loaded_data.get("equipped_pickaxe", equipped_pickaxe)
                skill_tree_lvl = loaded_data.get("skill_tree_lvl", skill_tree_lvl)
                mineable = loaded_data.get("mineable", mineable)
                ore_list = loaded_data_decimal.get("ore_list", ore_list)
                total_ore_info_list = loaded_data_decimal.get("total_ore_info_list", total_ore_info_list)
                ore_upgrade_list = loaded_data_decimal.get("ore_upgrade_list", ore_upgrade_list)
                ore_respawn_time = loaded_data.get("ore_respawn_time", ore_respawn_time)
                ore_get_multiple_list = loaded_data_decimal.get("ore_get_multiple_list", ore_get_multiple_list)
                field = loaded_data.get("field", field)

                ore_add = loaded_data_decimal.get("ore_add", ore_add)
                ore_multiple = loaded_data_decimal.get("ore_multiple", ore_multiple)
                ore_square = loaded_data_decimal.get("ore_square", ore_square)
                
                relic_value = loaded_data_decimal.get("relic_value", relic_value)
                relic_value_min = loaded_data_decimal.get("relic_value_min", relic_value_min)
                relic_value_max = loaded_data_decimal.get("relic_value_max", relic_value_max)
                relic_value_change_min = loaded_data_decimal.get("relic_value_change_min", relic_value_change_min)
                relic_value_change_max = loaded_data_decimal.get("relic_value_change_max", relic_value_change_max)

                relic_m_value = loaded_data_decimal.get("relic_m_value", relic_m_value)
                relic_m_value_min = loaded_data_decimal.get("relic_m_value_min", relic_m_value_min)
                relic_m_value_max = loaded_data_decimal.get("relic_m_value_max", relic_m_value_max)
                relic_m_value_change_min = loaded_data_decimal.get("relic_m_value_change_min", relic_m_value_change_min)
                relic_m_value_change_max = loaded_data_decimal.get("relic_m_value_change_max", relic_m_value_change_max)

                relic_s_value = loaded_data_decimal.get("relic_s_value", relic_s_value)
                relic_s_value_min = loaded_data_decimal.get("relic_s_value_min", relic_s_value_min)
                relic_s_value_max = loaded_data_decimal.get("relic_s_value_max", relic_s_value_max)
                relic_s_value_change_min = loaded_data_decimal.get("relic_s_value_change_min", relic_s_value_change_min)
                relic_s_value_change_max = loaded_data_decimal.get("relic_s_value_change_max", relic_s_value_change_max)

                right_click = loaded_data.get("right_click", right_click)
                start_time = loaded_data.get("playtime", playtime)
                menu_list = loaded_data.get("menu_list", menu_list)
                current_menu = loaded_data.get("current_menu", current_menu)
                is_tutorial = loaded_data.get("is_tutorial", is_tutorial)
                tuto_stage = loaded_data.get("tuto_stage", tuto_stage)

                if ore_list["relic"][4] != 0: pygame.time.set_timer(relic_value_change, 1000*10)
                
            print("📦 이전 기록을 불러왔습니다!")
        except Exception as e:
            print(f"⚠️ 불러오기 중 오류 발생: {e}")
            init_default_decimals()
    else:
        init_default_decimals()

        print("🆕 저장된 파일이 없어 새로 시작합니다.")

def init_default_decimals():
    global coin, infinity, ore_list, total_ore_info_list, ore_upgrade_list, ore_get_multiple_list
    global ore_add, ore_multiple, ore_square
    global relic_value, relic_value_min, relic_value_max, relic_value_change_min, relic_value_change_max
    global relic_m_value, relic_m_value_min, relic_m_value_max, relic_m_value_change_min, relic_m_value_change_max
    global relic_s_value, relic_s_value_min, relic_s_value_max, relic_s_value_change_min, relic_s_value_change_max

    coin = dec(coin)
    infinity = dec(infinity)
    ore_list = dec(ore_list)
    total_ore_info_list = dec(total_ore_info_list)
    ore_upgrade_list = dec(ore_upgrade_list)
    ore_get_multiple_list = dec(ore_get_multiple_list)
    ore_add = dec(ore_add)
    ore_multiple = dec(ore_multiple)
    ore_square = dec(ore_square)

    relic_value = dec(relic_value)
    relic_value_min = dec(relic_value_min)
    relic_value_max = dec(relic_value_max)
    relic_value_change_min = dec(relic_value_change_min)
    relic_value_change_max = dec(relic_value_change_max)

    relic_m_value = dec(relic_m_value)
    relic_m_value_min = dec(relic_m_value_min)
    relic_m_value_max = dec(relic_m_value_max)
    relic_m_value_change_min = dec(relic_m_value_change_min)
    relic_m_value_change_max = dec(relic_m_value_change_max)

    relic_s_value = dec(relic_s_value)
    relic_s_value_min = dec(relic_s_value_min)
    relic_s_value_max = dec(relic_s_value_max)
    relic_s_value_change_min = dec(relic_s_value_change_min)
    relic_s_value_change_max = dec(relic_s_value_change_max)

def reset_data():
    global Running
    if os.path.exists(SAVE_FILE_NAME):
        os.remove(SAVE_FILE_NAME)
        Running = False
        print("파일이 삭제되었습니다.")
    
    print("🧹 모든 데이터가 초기화되었습니다!")


class Text:
    def __init__(self, text: Union[Dict, List]) -> None:
        global _text_cache
        
        key = str(text)
        if key in _text_cache:
            self._full_surface = _text_cache[key]
            self._rect = self._full_surface.get_rect()
        else:
            self.data = text if isinstance(text, list) else [text]

            self._lines = self._split_lines(self.data)

            self._line_surfaces = [self._render_recursive(line) for line in self._lines]

            self._full_surface = self._combine_lines(self._line_surfaces)
            self._rect = self._full_surface.get_rect()
            _text_cache[key] = self._full_surface
    
    @property
    def lines(self) -> list: return self._lines
    @property
    def width(self) -> int: return self._rect.width
    @property
    def height(self) -> int: return self._rect.height

    def _get_font(self, size: int, bold: bool, italic: bool) -> SysFont:
        global _font_cache
        key = (size, bold, italic)
        if key not in _font_cache:
            _font_cache[key] = pygame.sysfont.SysFont('font/Jua-Regular.ttf', size, bold, italic)
        return _font_cache[key]
    
    def _split_lines(self, data_list: List) -> List[List]:
        lines = [[]]
        
        for item in data_list:
            display = item.get("display", {})
            content = display.get("text", "")
            
            if isinstance(content, dict): content = [content]
            if isinstance(content, list):
                nested_lines = self._split_lines(content)
                
                for i, line in enumerate(nested_lines):
                    new_item = item.copy()
                    new_item["display"] = display.copy()
                    new_item["display"]["text"] = line
                    lines[-1].append(new_item)
                    
                    if i < len(nested_lines) - 1:
                        lines.append([])

            elif isinstance(content, str) and "\n" in content:
                parts = content.split("\n")
                for i, part in enumerate(parts):
                    new_item = item.copy()
                    new_item["display"] = display.copy()
                    new_item["display"]["text"] = part
                    lines[-1].append(new_item)
                    if i < len(parts) - 1:
                        lines.append([])
            
            else:
                lines[-1].append(item)
                
        return lines
    
    def _combine_lines(self, surfaces: List[Surface]) -> Surface:
        total_w = max(s.get_width() for s in surfaces)
        total_h = sum(s.get_height() for s in surfaces)

        final_surf = pygame.Surface((total_w, total_h), pygame.SRCALPHA)
        curr_y = 0
        for s in surfaces:
            final_surf.blit(s, (0, curr_y))
            curr_y += s.get_height()
        return final_surf
    
    def _render_recursive(self, data_list: List, parent_style: Dict = None) -> Surface:
        surfaces = [] 
        
        if parent_style is None:
            parent_style = {
                "color": white,
                "font": {"size": 30, "bold": False, "italic": False},
                "angle": 0
            }

        for item in data_list:
            display = item.get("display", {})
            
            current_font = parent_style["font"].copy()
            current_font.update(item.get("font", {}))
            current_color = display.get("color", parent_style["color"])
            current_angle = parent_style["angle"]+item.get("angle", 0)

            current_style = {
                "color": current_color,
                "font": current_font,
                "angle": current_angle
            }

            content = display.get("text", "")
            
            if isinstance(content, dict): content = [content]
            if isinstance(content, list):
                item_surf = self._render_recursive(content, parent_style=current_style)
            else:
                font = self._get_font(current_style["font"]["size"], current_style["font"]["bold"], current_style["font"]["italic"])
                item_surf = font.render(str(content), True, current_style["color"][:3])
                
                if len(current_style["color"]) == 4:
                    item_surf.set_alpha(current_style["color"][3])
            
            if current_style["angle"] != 0:
                item_surf = pygame.transform.rotate(item_surf, current_style["angle"])

            surfaces.append(item_surf)

        if not surfaces: return pygame.Surface((0, 0), pygame.SRCALPHA)
        tw = sum(s.get_width() for s in surfaces)
        th = max(s.get_height() for s in surfaces)
        line_surf = pygame.Surface((tw, th), pygame.SRCALPHA)
        cx = 0
        for s in surfaces:
            line_surf.blit(s, (cx, (th-s.get_height())//2))
            cx += s.get_width()
        return line_surf

    def draw(
        self,
        surface: Surface,
        position: Tuple[int, int],
        locate: Tuple[str, str] = ["left", "top"]
        ):
        self._loc_x = locate[0] if locate[0] != "center" else "centerx"
        self._loc_y = locate[1] if locate[1] != "middle" else "centery"

        setattr(self._rect, self._loc_x, position[0])
        setattr(self._rect, self._loc_y, position[1])
        
        surface.blit(self._full_surface, self._rect)


def dec(data) -> Decimal:
    if isinstance(data, dict):
        return {key: dec(value) for key, value in data.items()}
    
    elif isinstance(data, list):
        return [dec(element) for element in data]
    
    elif isinstance(data, (float, int)):
        if isinstance(data, bool):
            return data
        return Decimal(str(data))
    
    return data

def dec_from(data) -> float:
    if isinstance(data, dict):
        return {key: dec_from(value) for key, value in data.items()}
    
    elif isinstance(data, list):
        return [dec_from(element) for element in data]
    
    elif isinstance(data, Decimal):
        return float(data)

    elif isinstance(data, bool):
        return data
    
    return data

def convert_decimal_to_serializable(data):
    if isinstance(data, dict):
        return {k: convert_decimal_to_serializable(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [convert_decimal_to_serializable(elem) for elem in data]
    elif isinstance(data, Decimal):
        return str(data)
    return data

def make_grayscale(src: pygame.Surface) -> pygame.Surface:
    s = src.copy().convert_alpha()
    arr = pygame.surfarray.pixels3d(s)
    # float 연산으로 밝기 계산
    gray = (0.299 * arr[:,:,0] + 0.587 * arr[:,:,1] + 0.114 * arr[:,:,2]).astype('uint8')
    arr[:,:,0] = gray
    arr[:,:,1] = gray
    arr[:,:,2] = gray
    del arr
    return s

_grayscale_cache = {}
def get_pickaxe_image(name, src):
    if name not in _grayscale_cache:
        _grayscale_cache[name] = make_grayscale(src)
    return _grayscale_cache[name]

def turn_brightness(
    color: ColorValue,
    factor: int = 1
    ) -> tuple[int, int, int]:
    return tuple(min(255, max(0, round(c * dec(factor)))) for c in color)

def set_alpha(
    color: ColorValue,
    alpha: int = 255
    ) -> tuple[int, int, int, int]:
    return (color[0], color[1], color[2], min(255, max(0, int(alpha))))

def log(num: Union[float, Decimal], base: float=10) -> int:
    _cnt = 0
    while num >= base:
        num //= base
        _cnt += 1
    return _cnt

def draw_on_mouse(surf: Surface):
    if mouse_pos[0] <= surface_width-surf.get_width():
        if mouse_pos[1] >= surf.get_height(): surface.blit(surf, surf.get_rect(left=mouse_pos[0], bottom=mouse_pos[1]))
        else: surface.blit(surf, surf.get_rect(left=mouse_pos[0], top=mouse_pos[1]))
    else:
        if mouse_pos[1] >= surf.get_height(): surface.blit(surf, surf.get_rect(right=mouse_pos[0], bottom=mouse_pos[1]))
        else: surface.blit(surf, surf.get_rect(right=mouse_pos[0], top=mouse_pos[1]))

def draw_text_on_mouse(surf: Surface):
    if mouse_pos[0] <= surface_width-surf.width:
        if mouse_pos[1] >= surf.height: surf.draw(surface, (mouse_pos[0], mouse_pos[1]), ("left", "bottom"))
        else: surf.draw(surface, (mouse_pos[0], mouse_pos[1]), ("left", "top"))
    else:
        if mouse_pos[1] >= surf.height: surf.draw(surface, (mouse_pos[0], mouse_pos[1]), ("right", "bottom"))
        else: surf.draw(surface, (mouse_pos[0], mouse_pos[1]), ("right", "top"))

def get_format_time(time: float) -> str: return f"{time//3600:.0f}h {(time%3600)//60:.0f}m {time%60:.2f}s"

def turn_str_unit(num : Union[float, Decimal]) -> str:
    """
먼저 num을 1000을 단위로 나눕니다. 그 후 단위가 씌어진 num에서 소수점 2번째자리까지 내림하여 돌려줍니다.
단위는 K, M, B, T, Qa, ..., NNn 입니다

>>> turn_str_unit(1)
"1"
>>> turn_str_unit(1234)
"1.23K"
>>> turn_str_unit(20260123)
"20.26B"
    """
    return str(round(num/10**(log(num)//3*3 if log(num) <= 300 else log(num)), 2))+str(UNIT_LIST[log(num)//3] if log(num) <= 300 else f"e{log(num)}")

def tutorial() -> None:
    """
튜토리얼은 Mining Rect Ore를 처음 시작한 유저에게 주어지는 가이드입니다.
가장 먼저, 광석을 채굴할 Field를 구매하는 방법을 알려줍니다.
그 후 광석을 채굴하여 Coin을 버는 방법을 알려줍니다.
    """
    global is_tutorial, tuto_stage, tuto_text_alpha
    if tuto_stage == 1:
        Text({"display":{"text":"Move the mouse over here.  -- >", "color":light_gray}}).draw(surface, (dis_x+dis_width/2-80, dis_y+dis_height/2), ("right", "middle"))
    elif tuto_stage == 2:
        tuto_text = Text({"display":{"text":"Move the mouse over here.  -- >", "color":green}})
        tuto_text_alpha -= 255/tps*2
        tuto_text._full_surface.set_alpha(tuto_text_alpha)
        tuto_text.draw(surface, (dis_x+dis_width/2-80, dis_y+dis_height/2), ("right", "middle"))
        if tuto_text_alpha <= 0:
            tuto_stage = 3
            tuto_text_alpha = 255
    elif tuto_stage == 3:
        Text({"display":{"text":"Buy a mining area by Right-Click.", "color":light_gray}}).draw(surface, (dis_x+dis_width/2-80, dis_y+dis_height/2), ("right", "middle"))
        if mineable[2][2]:
            tuto_stage = 4
            sound_guide_text.play()
    elif tuto_stage == 4:
        tuto_text = Text({"display":{"text":"Buy a mining area by Right-Click.", "color":green}})
        tuto_text_alpha -= 255/tps*2
        tuto_text._full_surface.set_alpha(tuto_text_alpha)
        tuto_text.draw(surface, (dis_x+dis_width/2-80, dis_y+dis_height/2), ("right", "middle"))
        if tuto_text_alpha <= 0:
            tuto_stage = 5
            tuto_text_alpha = 255
    elif tuto_stage == 5:
        Text({"display":{"text":"Get Coin by mining ore with Left-Click.", "color":light_gray}}).draw(surface, (dis_x+dis_width/2-80, dis_y+dis_height/2), ("right", "middle"))
        if field[2][2][0] == ORE_WAIT_STATE:
            tuto_stage = 6
            sound_guide_text.play()
    elif tuto_stage == 6:
        tuto_text = Text({"display":{"text":"Get Coin by mining ore with Left-Click.", "color":green}})
        tuto_text_alpha -= 255/tps*2
        tuto_text._full_surface.set_alpha(tuto_text_alpha)
        tuto_text.draw(surface, (dis_x+dis_width/2-80, dis_y+dis_height/2), ("right", "middle"))
        if tuto_text_alpha <= 0:
            tuto_stage = 7
            is_tutorial = False
            tuto_text_alpha = 255

class OreParticle:
    def __init__(
        self,
        x: float,
        y: float,
        color: ColorValue
        ):
        self.x = x
        self.y = y
        self.color = color
        self.dx = random.uniform(-4, 4)
        self.dy = random.uniform(-5, -1)
        self.gravity = 0.2
        self.alpha = 255
        self.size = [random.randint(3, 7), random.randint(3, 7)]
        self._dis = pygame.Surface(self.size, pygame.SRCALPHA)
        self._dis.fill(self.color)
    
    def update(self):
        self.x += self.dx
        self.y += self.dy
        self.dy += self.gravity
        self.alpha -= 255/tps*.5
    
    def draw(
        self
        ):
        self._dis.set_alpha(self.alpha)
        dis.blit(self._dis, (self.x, self.y))

class Button:
    @overload
    def __init__(self, x: int, y: int, width: int, height: int, color: ColorValue, surf: str) -> None: ...
    @overload
    def __init__(self, rect: Tuple[int, int, int, int], color: ColorValue, surf: str) -> None: ...
    def __init__(self, *args, **kwargs):
        self.rect_value = args[0] if len(args) == 1 and isinstance(args[0], tuple) and len(args[0]) == 4 else kwargs.get("rect")
        
        if self.rect_value is None:
            self.x = args[0] if len(args) > 0 else kwargs.get("x", 0)
            self.y = args[1] if len(args) > 1 else kwargs.get("y", 0)
            self.w = args[2] if len(args) > 2 else kwargs.get("width", 0)
            self.h = args[3] if len(args) > 3 else kwargs.get("height", 0)
            self.rect_value = (self.x, self.y, self.w, self.h)
            self.color = args[4] if len(args) > 4 else kwargs.get("color", red)
            self._surf_btn = args[5] if len(args) > 5 else kwargs.get("surf", "dis")
        else:
            self.color = kwargs.get("color", red)
            self._surf_btn = kwargs.get("surf", "dis")

        self._rect = pygame.Rect(self.rect_value)
    
    @property
    def is_hover(self) -> bool: return self._rect.collidepoint((mouse_surf_pos)) and current_surface is self._surf_btn
    def pos_is_hover(self, position: Tuple[int, int]) -> bool: return self._rect.collidepoint((position)) and current_surface is self._surf_btn
    @property
    def on_surface(self) -> bool: return self._rect.collidepoint((mouse_pos))
    
    @property
    def width(self) -> int: return 2 if self.is_hover else 1
    def pos_width(self, position: Tuple[int, int]) -> int: return 2 if self.pos_is_hover(position) else 1
    def show(self, surface: Surface): pygame.draw.rect(surface, self.color, self._rect, self.width)
    def pos_show(self, surface: Surface, position: Tuple[int, int]): pygame.draw.rect(surface, self.color, self._rect, self.pos_width(position))

    def add_or_draw(rect: Tuple[int, int, int, int], surf: str = "dis"):
        if rect in buttons:
            if hitbox: buttons[rect].show(info if surf == "info" else menu if surf == "menu" else dis)
        else: buttons[rect] = Button(rect, surf=surf)

class Dis:
    class Cave:
        def event():
            global coin, pickaxe_list, equipped_pickaxe, ore_list, total_ore_info_list, ore_upgrade_list, tuto_stage, mouse_text, mouse_text_alpha
            chosen_ore = [(mouse_surf_pos[0]-(dis_width//2-250))//100, (mouse_surf_pos[1]-(dis_height//2-250))//100]
            chosen_ore_upgrade = (mouse_surf_pos[1]-10)//40 if 0 <= (mouse_surf_pos[1]-10)%40 <= 30 else -1
            field_rect = (dis_width//2-250, dis_height//2-250, 500, 500)
            if is_tutorial and tuto_stage == 1 and chosen_ore[0] == 2 and chosen_ore[1] == 2:
                tuto_stage = 2
                sound_guide_text.play()
            if mouse_press[2] and current_surface == "dis":
                if buttons[field_rect].is_hover and mine_buyable[chosen_ore[1]][chosen_ore[0]] and not mineable[chosen_ore[1]][chosen_ore[0]]:  # Buy Field
                    mineable[chosen_ore[1]][chosen_ore[0]] = 1
                    coin -= mine_price[chosen_ore[1]][chosen_ore[0]]
                    sound_buy_upgrade.play()
                elif buttons[field_rect].is_hover and not mineable[chosen_ore[1]][chosen_ore[0]]:
                    mouse_text = Text({"display":{"text":f"Not enough Coin ({turn_str_unit(coin)}/{turn_str_unit(mine_price[chosen_ore[1]][chosen_ore[0]])})", "color":light_gray}})
                    mouse_text_alpha = 255*2
                    sound_careful_text.play()
            if ((mouse_press[0] or (mouse_press[2] if right_click else False)) or False) and current_surface == "dis":
                if buttons[field_rect].is_hover and field[chosen_ore[1]][chosen_ore[0]][0] != ORE_WAIT_STATE and mineable[chosen_ore[1]][chosen_ore[0]]:  # Mining Ore
                    crit_probability = random.uniform(0, 100)
                    crit = 10 if crit_probability <= pickaxe_list[equipped_pickaxe][2] else 1
                    field[chosen_ore[1]][chosen_ore[0]][1] += pickaxe_list[equipped_pickaxe][1]*crit
                    total_ore_info_list[field[chosen_ore[1]][chosen_ore[0]][0]][1] += 1
                    pickaxe_list[equipped_pickaxe][3] -= 1
                    if pickaxe_list[equipped_pickaxe][3] == 0:
                        equipped_pickaxe = "wood"
                        draw_pickaxe()
                        sound_break_pick.play()
                    for _ in range(5):
                        ore_particles.append(OreParticle(dis_width//2-200+chosen_ore[0]*100, dis_height//2-200+chosen_ore[1]*100, ore_list[field[chosen_ore[1]][chosen_ore[0]][0]][-1]))
                        if crit != 1: ore_particles.append(OreParticle(dis_width//2-200+chosen_ore[0]*100, dis_height//2-200+chosen_ore[1]*100, red))
                    sound_break_ore.play()
            if mouse_press[0] and current_surface == "dis":
                ore_pa_upgrade_rect = (10, 10+chosen_ore_upgrade*40, 250, 30)
                ore_pm_upgrade_rect = (dis_width-260, 10+chosen_ore_upgrade*40, 250, 30)
                if ore_pa_upgrade_rect in buttons and buttons[ore_pa_upgrade_rect].is_hover:  # Ore P'a Upgrade
                    ore_keys_ou = list(ore_list.keys())[chosen_ore_upgrade]
                    if coin >= ore_upgrade_list[ore_keys_ou][0]:
                        coin -= ore_upgrade_list[ore_keys_ou][0]
                        ore_upgrade_list[ore_keys_ou][-2] += 1
                        ore_list[ore_keys_ou][1] += ore_upgrade_list[ore_keys_ou][2]
                        set_ore_prise_add(ore_keys_ou)
                        sound_buy_upgrade.play()
                    else:
                        mouse_text = Text({"display":{"text":"Not enough Coin", "color":light_gray}})
                        mouse_text_alpha = 255*2
                        sound_careful_text.play()
                if ore_pm_upgrade_rect in buttons and buttons[ore_pm_upgrade_rect].is_hover:  # Ore P'm Upgrade
                    ore_keys_ou = list(ore_list.keys())[chosen_ore_upgrade]
                    if coin >= ore_upgrade_list[ore_keys_ou][1]:
                        coin -= ore_upgrade_list[ore_keys_ou][1]
                        ore_upgrade_list[ore_keys_ou][-1] += 1
                        ore_list[ore_keys_ou][2] += ore_upgrade_list[ore_keys_ou][3]
                        set_ore_prise_mul(ore_keys_ou)
                        sound_buy_upgrade.play()
                    else:
                        mouse_text = Text({"display":{"text":"Not enough Coin", "color":light_gray}})
                        mouse_text_alpha = 255*2
                        sound_careful_text.play()
                if buttons[field_rect].is_hover and not mineable[chosen_ore[1]][chosen_ore[0]]:
                    mouse_text = Text({"display":{"text":f"{turn_str_unit(coin)}/{turn_str_unit(mine_price[chosen_ore[1]][chosen_ore[0]])}", "color":light_gray}})
                    mouse_text_alpha = 255*2
                    sound_careful_text.play()

        def draw():
            global buttons
            dis.fill(turn_brightness(dark_gray, 1.1))

            # Ore Field
            start_x = dis_width//2-250
            start_y = dis_height//2-250
            field_rect = (start_x, start_y, 500, 500)
            pygame.draw.rect(dis, dark_gray, field_rect)
            for col, row in GRID_POSITION:
                x, y = start_x+row*100, start_y+col*100
                # Field
                if mineable[col][row]:  # Unlocked
                    pygame.draw.rect(dis, turn_brightness(dark_gray, .5), (x, y, 100, 100), 1)
                    if field[col][row][0] == ORE_WAIT_STATE:
                        Text({"display":{"text":f"{round(field[col][row][1]/tps, 1)}s", "color":gray}}).draw(dis, (x+50, y+50), ("center", "middle"))
                    else:  # Ore
                        ore_name, current_hp = field[col][row]
                        max_hp = dec_from(ore_list[ore_name][5])
                        color = ore_list[ore_name][-1]
                        current_hp = min(max_hp, current_hp)
                        pygame.draw.rect(dis, color, (x+50-(ORE_SIZE-60*(current_hp/max_hp))/2, y+50-(ORE_SIZE-60*(current_hp/max_hp))/2, ORE_SIZE-60*(current_hp/max_hp), ORE_SIZE-60*(current_hp/max_hp)))
                elif mine_buyable[col][row]:
                    pygame.draw.rect(dis, set_alpha(light_gray, 50), (x, y, 100, 100), 2)
                else:  # Locked
                    pygame.draw.rect(dis, set_alpha(turn_brightness(dark_gray, .5), 50), (x, y, 100, 100), 1)
            pygame.draw.rect(dis, black, (dis_width/2-250, dis_height/2-250, 500, 500), 2)  # Field border line
            Button.add_or_draw(field_rect, "dis")

            # Ore Upgrade
            ore_keys = ore_list.keys()
            for n, ore_info in enumerate(list(ore_list.values())):
                ore_name = list(ore_keys)[n]
                ore_pa_upgrade_rect = (10, 10+n*40, 250, 30)
                ore_pm_upgrade_rect = (dis_width-260, 10+n*40, 250, 30)
                if ore_info[3] != 0 and not is_tutorial:
                    # P'a
                    pygame.draw.rect(dis, ore_info[-1], ore_pa_upgrade_rect, 0, 5)
                    pygame.draw.rect(dis, turn_brightness(ore_info[-1], 1.2), ore_pa_upgrade_rect, 2, 5)
                    dis.blit(img_coin_s, img_coin_s.get_rect(center=(25, 25+n*40)))
                    Text({"display":{"text":turn_str_unit(ore_upgrade_list[ore_name][0]), "color":yellow}}).draw(dis, (40, 25+n*40), ("left", "middle"))
                    Text({"display":{"text":f"P'a +{turn_str_unit(ore_upgrade_list[ore_name][2])}"}, "font":{"size":25, "italic":True}}).draw(dis, (255, 25+n*40), ("right", "middle"))
                    if coin < ore_upgrade_list[ore_name][0]:
                        dis.blit(ore_upgrade_mask_dis, ore_pa_upgrade_rect[:2])
                    Button.add_or_draw(ore_pa_upgrade_rect, "dis")

                    # P'm
                    if ore_upgrade_list[ore_name][-2] >= 7:
                        pygame.draw.rect(dis, ore_info[-1], ore_pm_upgrade_rect, 0, 5)
                        pygame.draw.rect(dis, turn_brightness(ore_info[-1], 1.2), ore_pm_upgrade_rect, 2, 5)
                        dis.blit(img_coin_s, img_coin_s.get_rect(center=(dis_width-245, 25+n*40)))
                        Text({"display":{"text":turn_str_unit(ore_upgrade_list[ore_name][1]), "color":yellow}}).draw(dis, (dis_width-230, 25+n*40), ("left", "middle"))
                        Text({"display":{"text":f"P'm +{turn_str_unit(ore_upgrade_list[ore_name][3])}"}, "font":{"size":25, "italic":True}}).draw(dis, (dis_width-15, 25+n*40), ("right", "middle"))
                        if coin < ore_upgrade_list[ore_name][1]:
                            dis.blit(ore_upgrade_mask_dis, ore_pm_upgrade_rect[:2])
                        Button.add_or_draw(ore_pm_upgrade_rect, "dis")
            
            # Ore Particle
            for particle in ore_particles[:]:
                particle.update()
                particle.draw()
                if particle.alpha <= 0:
                    ore_particles.remove(particle)
    
    class Upgrade():
        def event():
            global coin, skill_tree, skill_tree_lvl, st_offset_x, st_offset_y, zoom, st_hover, mouse_text, mouse_text_alpha
            dis_center_x, dis_center_y = st_dis.get_width()//2, st_dis.get_height()//2
            scale = 70
            gap = 20
            if mouse_press[0]:
                for row, col in skill_tree:  # Skilltree
                    x, y = dis_center_x+row*(scale+gap)-scale/2, dis_center_y+col*(scale+gap)-scale/2
                    if (x, y, scale, scale) in buttons:
                        data = skill_tree[(row, col)]
                        lvl_data = skill_tree_lvl.get(f"{row}, {col}")
                        if buttons[(x, y, scale, scale)].pos_is_hover(((mouse_surf_pos[0]-st_offset_x)/zoom, (mouse_surf_pos[1]-st_offset_y)/zoom)):
                            if lvl_data["lvl"] < lvl_data["max_lvl"]:
                                if data["coin"] <= coin:
                                    data["command"]()
                                    coin -= data["coin"]
                                    lvl_data["lvl"] += 1
                                    sktr()
                                    sound_buy_upgrade.play()
                                else:
                                    mouse_text = Text({"display":{"text":"Not enough Coin", "color":light_gray}})
                                    mouse_text_alpha = 255*2
                                    sound_careful_text.play()
                            else:
                                mouse_text = Text({"display":{"text":"Already Max level", "color":light_gray}})
                                mouse_text_alpha = 255*2
                                sound_careful_text.play()
            if clicking[2]:
                st_offset_x += mouse_rel[0]
                st_offset_y += mouse_rel[1]
            zoom += mouse_wheel/10
            if 0.5 <= zoom <= 1.5:
                st_offset_x -= dis_center_x*(mouse_wheel/10)
                st_offset_y -= dis_center_y*(mouse_wheel/10)
            else: zoom -= mouse_wheel/10

        def draw():
            global equipped_pickaxe_dis, buttons, skill_tree, st_offset_x, st_offset_y, zoom, st_hover
            dis.fill(turn_brightness(dark_gray, 1.1))

            dis_center_x, dis_center_y = st_dis.get_width()//2, st_dis.get_height()//2
            scale = 70
            gap = 20
            st_dis.fill(pygame.SRCALPHA)
            st_line_dis.fill(pygame.SRCALPHA)
            st_info_dis.fill(pygame.SRCALPHA)
            st_hover = False
            for row, col in skill_tree:  # Skilltree
                data = skill_tree[(row, col)]
                if data["req"] is not None:
                    if skill_tree_lvl[str(data["req"])[1:-1]]["lvl"] == 0:
                        continue
                lvl_data = skill_tree_lvl.get(f"{row}, {col}")
                x, y = dis_center_x+row*(scale+gap)-scale/2, dis_center_y+col*(scale+gap)-scale/2
                if data["req"] is not None:
                    pygame.draw.line(st_line_dis, light_gray, (x+scale/2, y+scale/2), (dis_center_x+data["req"][0]*(scale+gap), dis_center_y+data["req"][1]*(scale+gap)), 5)

                # Skill
                pygame.draw.rect(st_dis, turn_brightness(gray, .8), (x, y, scale, scale), 0, 5)
                pygame.draw.rect(st_dis, turn_brightness(gray, .9), (x, y, scale, scale), 3, 5)
                if data["paint"] is not None:
                    data["paint"] = pygame.transform.scale(data["paint"], (scale-10, scale-10))
                    st_dis.blit(data["paint"], data["paint"].get_rect(center=(x+scale/2, y+scale/2)))

                if (x, y, scale, scale) in buttons:
                    if hitbox: buttons[(x, y, scale, scale)].pos_show(st_dis, ((mouse_surf_pos[0]-st_offset_x)/zoom, (mouse_surf_pos[1]-st_offset_y)/zoom)) 
                    if buttons[(x, y, scale, scale)].pos_is_hover(((mouse_surf_pos[0]-st_offset_x)/zoom, (mouse_surf_pos[1]-st_offset_y)/zoom)):  # Skill Info
                        st_hover = True
                        pygame.draw.rect(st_info_dis, turn_brightness(dark_gray, .9), (0, 0, 250, 250), 0, 5)
                        pygame.draw.rect(st_info_dis, turn_brightness(dark_gray, .8), (0, 0, 250, 250), 2, 5)
                        Text({"display":{"text":data["name"]}, "font":{"size":30}}).draw(st_info_dis, (125, 10), ("center", "top"))
                        st_info_dis.blit(img_coin, img_coin.get_rect(center=(20, 90)))
                        Text({"display":{"text":turn_str_unit(data["coin"]), "color":green if coin >= data["coin"] else red}, "font":{"size":30}}).draw(st_info_dis, (40, 90), ("left", "middle"))
                        Text({"display":{"text":[{"display":{"text":lvl_data["lvl"], "color":green if lvl_data["lvl"] == lvl_data["max_lvl"] else light_gray}}, {"display":{"text":f" / {lvl_data["max_lvl"]}"}}], "color":gray}, "font":{"size":30}}).draw(st_info_dis, (125, 40), ("center", "top"))
                        Text({"display":{"text":data["guide"], "color":light_gray}, "font":{"size":25}}).draw(st_info_dis, (10, 120), ("left", "top"))
                else: buttons[(x, y, scale, scale)] = Button((x, y, scale, scale), surf="dis")
            
            dis.blit(pygame.transform.scale_by(st_line_dis, zoom), (st_offset_x, st_offset_y))
            dis.blit(pygame.transform.scale_by(st_dis, zoom), (st_offset_x, st_offset_y))
    
    class Pickaxe():
        def event():
            global coin, pickaxe_list, equipped_pickaxe, current_pickaxe_tab, mouse_text, mouse_text_alpha
            if mouse_press[0]:
                pickaxe_next_tab_rect = (dis_width//2+260, 220, 50, 60)
                pickaxe_prev_tab_rect = (dis_width//2-310, 220, 50, 60)
                equipped_pickaxe_rect = (dis_width//2-100, 540, 200, 50)
                # Tab Move
                if pickaxe_next_tab_rect in buttons and buttons[pickaxe_next_tab_rect].is_hover and list(pickaxe_list.values())[current_pickaxe_tab][-2] and current_pickaxe_tab != len(pickaxe_list)-1:
                    current_pickaxe_tab += 1
                if pickaxe_prev_tab_rect in buttons and buttons[pickaxe_prev_tab_rect].is_hover and current_pickaxe_tab != 0:
                    current_pickaxe_tab -= 1
                # Pickaxe Craft | Equip
                if equipped_pickaxe_rect in buttons and buttons[equipped_pickaxe_rect].is_hover:
                    current_pickaxe_tab_name = pickaxe_keys[current_pickaxe_tab]
                    if pickaxe_list[current_pickaxe_tab_name][3] != 0 and equipped_pickaxe != current_pickaxe_tab_name:
                        equipped_pickaxe = current_pickaxe_tab_name
                        sound_equip_pick.play()
                    elif pickaxe_list[current_pickaxe_tab_name][0] <= coin and pickaxe_list[current_pickaxe_tab_name][3] == 0:
                        pickaxe_list[current_pickaxe_tab_name][-2] = 1
                        pickaxe_list[current_pickaxe_tab_name][3] = pickaxe_list[current_pickaxe_tab_name][4]
                        coin -= dec(pickaxe_list[current_pickaxe_tab_name][0])
                        equipped_pickaxe = current_pickaxe_tab_name
                        sound_buy_upgrade.play()
                    elif pickaxe_list[current_pickaxe_tab_name][3] == 0:
                        mouse_text = Text({"display":{"text":"Not enough Coin", "color":light_gray}})
                        mouse_text_alpha = 255*2
                        sound_careful_text.play()

        def draw():
            global buttons, equipped_pickaxe_dis
            dis.fill(turn_brightness(dark_gray, 1.1))

            # Pickaxe
            dis_center_x = dis_width//2
            pygame.draw.rect(dis, turn_brightness(dark_gray, .75), (dis_center_x-170, 80, 340, 340), 5)
            for n, pickaxe_name in enumerate(pickaxe_keys):
                pickaxe_prev_name = pickaxe_keys[n-1]
                pickaxe_tab_x = dis_center_x-current_pickaxe_tab*500+n*500
                if pickaxe_list[pickaxe_name][-2] or pickaxe_list[pickaxe_prev_name][-2]:
                    # Pickaxe Dis
                    pickaxe_dis.fill(pygame.SRCALPHA)
                    pickhead_dis.fill(pygame.SRCALPHA)
                    pygame.draw.circle(pickhead_dis, turn_brightness(pickaxe_list[pickaxe_name][-1], .8), (150, 210), 200)
                    pygame.draw.circle(pickhead_dis, pickaxe_list[pickaxe_name][-1], (150, 210), 197)
                    pygame.draw.circle(pickhead_dis, turn_brightness(pickaxe_list[pickaxe_name][-1], .8), (150, 210+50*(math.sqrt(40)-math.sqrt(7))), 353)
                    pygame.draw.circle(pickhead_dis, (0, 0, 0, 0), (150, 210+50*(math.sqrt(40)-math.sqrt(7))), 350)
                    pygame.draw.circle(pickhead_dis, (0, 0, 0, 0), (150, 210), 203, 3)
                    pygame.draw.rect(pickaxe_dis, brown, (140, 0, 20, 300))
                    pygame.draw.rect(pickaxe_dis, turn_brightness(brown, .8), (140, 0, 20, 300), 3)
                    pickaxe_dis.blit(pickhead_dis, (0, 0))
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 2), (140, 10), (160, 50*(math.sqrt(40)-math.sqrt(7))-140), 5)
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 2), (160, 10), (140, 50*(math.sqrt(40)-math.sqrt(7))-140), 5)

                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (140, 220), (160, 220), 3)
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (140, 290), (160, 290), 3)
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (140, 290), (160, 270), 5)
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (140, 260), (160, 240), 5)
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (140, 250), (160, 220), 5)
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (160, 290), (140, 270), 5)
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (160, 270), (140, 250), 5)
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (160, 240), (140, 220), 5)

                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (140, 270), (160, 260), 5)
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (140, 260), (160, 260), 3)
                    pygame.draw.line(pickaxe_dis, turn_brightness(brown, 1.5), (140, 240), (160, 240), 3)
                    if pickaxe_name == equipped_pickaxe: equipped_pickaxe_dis = pickaxe_dis.copy()
                    if not pickaxe_list[pickaxe_name][-2]:
                        pickaxe_paint = pygame.transform.scale_by(get_pickaxe_image(pickaxe_name, pickaxe_dis), 1)
                        pickaxe_paint.fill(dark_gray, special_flags=pygame.BLEND_RGB_MULT)
                    else: pickaxe_paint = pickaxe_dis
                    if current_pickaxe_tab != n:
                        pickaxe_paint = pygame.transform.scale_by(pickaxe_paint, .8)
                        pickaxe_paint.fill(gray, special_flags=pygame.BLEND_RGB_MULT)
                    dis.blit(pickaxe_paint, pickaxe_paint.get_rect(center=(pickaxe_tab_x, 250)))

            # info
            current_pickaxe_tab_name = pickaxe_keys[current_pickaxe_tab]
            Text({"display":{"text":f"{current_pickaxe_tab_name[0].upper()+current_pickaxe_tab_name[1:] if pickaxe_list[current_pickaxe_tab_name][-2] else "???"} Pickaxe", "color":pickaxe_list[current_pickaxe_tab_name][-1]}, "font":{"size":60}}).draw(dis, (dis_center_x, 40), ("center", "middle"))
            pygame.draw.rect(dis, black, (dis_center_x-303, 447, 606, 56))
            pygame.draw.rect(dis, dark_gray, (dis_center_x-300, 450, 600, 50))
            pygame.draw.rect(dis, gray, (dis_center_x-280, 454, 560, 6), 0, 3)
            pygame.draw.rect(dis, white, (dis_center_x-278, 456, 556*(1 if current_pickaxe_tab_name == "wood" else pickaxe_list[current_pickaxe_tab_name][3]/pickaxe_list[current_pickaxe_tab_name][4]), 2), 0, 3)
            Text({"display":{"text":[{"display":{"text":f"{turn_str_unit(pickaxe_list[current_pickaxe_tab_name][3])}/{turn_str_unit(pickaxe_list[current_pickaxe_tab_name][4])}" if current_pickaxe_tab_name != "wood" else "inf", "color":light_gray}}, {"display":{"text":" dura | "}}, {"display":{"text":turn_str_unit(pickaxe_list[current_pickaxe_tab_name][1]), "color":green}}, {"display":{"text":" dmg | "}}, {"display":{"text":f"{pickaxe_list[current_pickaxe_tab_name][2]}%", "color":red}}, {"display":{"text":" crit"}}]}, "font":{"size":40}}).draw(dis, (dis_center_x, 480), ("center", "middle"))
            equipped_pickaxe_rect = (dis_center_x-100, 540, 200, 50)
            if equipped_pickaxe == current_pickaxe_tab_name:
                pygame.draw.rect(dis, turn_brightness(green, .7), equipped_pickaxe_rect, 0, 5)
                Text({"display":{"text":"Equipped"}, "font":{"size":40}}).draw(dis, (dis_center_x, 565), ("center", "middle"))
            elif not pickaxe_list[current_pickaxe_tab_name][-2] or pickaxe_list[current_pickaxe_tab_name][3] == 0:
                pygame.draw.rect(dis, red, equipped_pickaxe_rect, 0, 5)
                Text({"display":{"text":f"Craft {turn_str_unit(pickaxe_list[current_pickaxe_tab_name][0])}"}, "font":{"size":40}}).draw(dis, (dis_center_x, 565), ("center", "middle"))
                if pickaxe_list[current_pickaxe_tab_name][0] > coin:
                    dis.blit(pick_craft_dis, (dis_center_x-100, 540))
            else:
                pygame.draw.rect(dis, gray, equipped_pickaxe_rect, 0, 5)
                Text({"display":{"text":"Equip"}, "font":{"size":40}}).draw(dis, (dis_center_x, 565), ("center", "middle"))
            Button.add_or_draw(equipped_pickaxe_rect, "dis")
            
            pickaxe_next_tab_rect = (dis_center_x+260, 220, 50, 60)
            pickaxe_prev_tab_rect = (dis_center_x-310, 220, 50, 60)
            if list(pickaxe_list.values())[current_pickaxe_tab][-2] and current_pickaxe_tab != len(pickaxe_list)-1:
                pygame.draw.polygon(dis, white, ((dis_center_x+280, 250), (dis_center_x+260, 220), (dis_center_x+290, 220), (dis_center_x+310, 250), (dis_center_x+290, 280), (dis_center_x+260, 280)))
                Button.add_or_draw(pickaxe_next_tab_rect, "dis")
            if current_pickaxe_tab != 0:
                pygame.draw.polygon(dis, white, ((dis_center_x-280, 250), (dis_center_x-260, 220), (dis_center_x-290, 220), (dis_center_x-310, 250), (dis_center_x-290, 280), (dis_center_x-260, 280)))
                Button.add_or_draw(pickaxe_prev_tab_rect, "dis")
    
    class Achievement():
        def event():
            global ach_offset_y

            if clicking[2]: ach_offset_y += mouse_rel[1]

        def draw():
            global buttons, ach_hover
            dis.fill(turn_brightness(dark_gray, 1.1))
            ach_info_dis.fill(pygame.SRCALPHA)

            scale = 100
            gap = 10
            ach_hover = False
            for n, data in enumerate(achieve):
                row, col = n%5, n//5
                x, y = dis_width/5*row, dis_width/5*col+ach_offset_y

                pygame.draw.rect(dis, dark_gray, (x, y, scale, scale), 0, 5)
                pygame.draw.rect(dis, gray, (x, y, scale, scale), 3, 5)

                if data["paint"] is not None:
                    dis.blit(data["paint"], data["paint"].get_rect(center=(x+scale/2, y+scale/2)))

                if (x, y-ach_offset_y, scale, scale) in buttons:
                    if hitbox: buttons[(x, y-ach_offset_y, scale, scale)].pos_show(dis, (x, y))
                    if buttons[x, y-ach_offset_y, scale, scale].pos_is_hover((x, y)):
                        ach_hover = True
                        pygame.draw.rect(ach_info_dis, turn_brightness(dark_gray, .9), (0, 0, 250, 250), 0, 5)
                        pygame.draw.rect(ach_info_dis, turn_brightness(dark_gray, .8), (0, 0, 250, 250), 2, 5)
                        Text({"display":{"text":f""}})
                else: buttons[(x, y-ach_offset_y, scale, scale)] = Button(x, y-ach_offset_y, scale, scale, surf="dis")
    
    class Stats():
        def event():
            pass
        def draw():
            dis.fill(turn_brightness(dark_gray, 1.1))

            Text(
                {
                    "display":{
                        "text":f"\
Play time: {get_format_time(playtime)}\n\
\n\
Coin: {coin:,}\n\
Infinity: {infinity:,}\n\
Pickaxe: {equipped_pickaxe}\n\
\n\
coin addiiton: {ore_add:,}\n\
coin multiple: {ore_multiple:,}\n\
coin square: {ore_square}"
                    }
                }
            ).draw(dis, (10, 10))
    
    class Option():
        def event():
            if mouse_press[0] and current_surface == "dis":
                if buttons[(dis_width-150, dis_height-50, 140, 30)].is_hover:  # Data Reset
                    reset_data()

        def draw():
            global buttons
            dis.fill(turn_brightness(dark_gray, 1.1))

            reset_data_rect = (dis_width-150, dis_height-50, 140, 30)
            if reset_data_rect in buttons:
                if hitbox: buttons[reset_data_rect].show(dis)
                pygame.draw.rect(dis, red, reset_data_rect, 0, 5)
                Text({"display":{"text":"Reset Data", "color":white}, "font":{"size":25}}).draw(dis, (dis_width-80, dis_height-35), ("center", "middle"))
            else: buttons[reset_data_rect] = Button(reset_data_rect, surf="dis")
            fps = min(clock.get_fps(), tps)
            Text({"display":{"text":f"{round(fps, 1)} FPS"}, "font":{"size":50}}).draw(dis, (dis_width/2, dis_height/2), ("center", "middle"))

class SkillTree:
    def __init__(self, value: any = None, ore: any = None) -> None:
        self.value = value
        self.ore = ore
    def unlock_pickaxe(self):
        global menu_list
        menu_list["Pickaxe"][0] = 1
    def unlock_right_mine(self):
        global right_click
        right_click = True
    def unlock_ore(self):
        global ore_list
        ore_list[self.ore][7][1] = 1
    def ore_respawn_cooltime_down(self):
        global ore_respawn_time
        ore_respawn_time -= self.value
    def P_a_upgrade(self):
        global ore_add
        ore_add += self.value
    def P_m_upgrade(self):
        global ore_multiple
        ore_multiple += self.value
    def P_s_upgrade(self):
        global ore_square
        ore_square += self.value
    def ore_multiplier(self):
        global ore_get_multiple_list
        ore_get_multiple_list[self.ore][0] += self.value

class Achieve:
    def mining_stone(self) -> bool: return total_ore_info_list["stone"][0] > 0

def set_ore_prise_add(ore_name: str):
    lvl = ore_upgrade_list[ore_name][-2]-1
    if lvl%2 == 1:
        ore_upgrade_list[ore_name][0] *= 2
    else:
        ore_upgrade_list[ore_name][0] *= 5
    ore_upgrade_list[ore_name][2] += ore_upgrade_list[ore_name][4]
    if lvl%7 == 6:
        ore_upgrade_list[ore_name][2] *= 10
        ore_upgrade_list[ore_name][4] *= 10

def set_ore_prise_mul(ore_name: str):
    lvl = ore_upgrade_list[ore_name][-1]-1
    if lvl%4 == 1:
        ore_upgrade_list[ore_name][1] *= 1.25
    else:
        ore_upgrade_list[ore_name][1] *= 2
    ore_upgrade_list[ore_name][3] += ore_upgrade_list[ore_name][5]
    if lvl%8 == 7:
        ore_upgrade_list[ore_name][3] *= 5
        ore_upgrade_list[ore_name][5] *= 5

def GetRandomOre():
    names = list(ore_list.keys())
    weights = []
    for name in names:
        rarity = ore_list[name][3]
        boost = ore_list[name][4]
        weights.append(0 if rarity == 0 else 1/(rarity+boost))
    
    selected = random.choices(names, weights=dec_from(weights), k=1)[0]
    return selected


# Color
white = (255, 255, 255)
light_gray = (192, 192, 192)
gray = (128, 128, 128)
dark_gray = (64, 64, 64)
black = (0, 0, 0)
red = (255, 0, 0)
orange = (255, 128, 0)
yellow = (255, 255, 0)
lime = (128, 255, 128)
green = (0, 255, 0)
sky = (0, 200, 255)
blue = (0, 0, 255)
purple = (128, 0, 255)
pink = (255, 0, 255)
brown = (90, 70, 20)

# Game
coin = 1.00
infinity = 0
prestige_infable = False
pickaxe_list = {
    # Material  |  0. Prize  1. Damage  2. Crit  3. Durability  4. Max Durability  5. Unlocked  6. Color
    "wood" : [0, 1, 0.1, -1, -1, 1, turn_brightness((128, 100, 50), 1.2)],
    "stone" : [100, 1.5, 0.2, 0, 500, 0, turn_brightness((91, 92, 90), 1.2)],
    "copper" : [1e3, 2, 0.3, 0, 1000, 0, turn_brightness((255, 150, 10), 1.2)],
    "silver" : [1e4, 3, 0.5, 0, 5000, 0, turn_brightness((150, 151, 152), 1.2)],
    "iron" : [1e6, 5, 1, 0, 10000, 0, turn_brightness((220, 220, 220), 1.2)],
    "gold" : [1e9, 10, 1.5, 0, 50000, 0, turn_brightness((240, 190, 50), 1.2)]
}
equipped_pickaxe = "wood"
pickaxe_keys = list(pickaxe_list.keys())
current_pickaxe_tab = pickaxe_keys.index(equipped_pickaxe)

UNIT_LIST = [
    "", "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No",
    "Dc", "UDc", "DDc", "TDc", "QaDc", "QiDc", "SxDc", "SpDc", "ODc", "NDc",
    "Vg", "UVg", "DVg", "TVg", "QaVg", "QiVg", "SxVg", "SpVg", "OVg", "NVg",
    "Tg", "UTg", "DTg", "TTg", "QaTg", "QiTg", "SxTg", "SpTg", "OTg", "NTg",
    "Qd", "UQd", "DQd", "TQd", "QaQd", "QiQd", "SxQd", "SpQd", "OQd", "NQd",
    "Qt", "UQt", "DQt", "TQt", "QaQt", "QiQt", "SxQt", "SpQt", "OQt", "NQt",
    "Se", "USe", "DSe", "TSe", "QaSe", "QiSe", "SxSe", "SpSe", "OSe", "NSe",
    "St", "USt", "DSt", "TSt", "QaSt", "QiSt", "SxSt", "SpSt", "OSt", "NSt",
    "Og", "UOg", "DOg", "TOg", "QaOg", "QiOg", "SxOg", "SpOg", "OOg", "NOg",
    "Nn", "UNn", "DNn", "TNn", "QaNn", "QiNn", "SxNn", "SpNn", "ONn", "NNn"
] # "", "U", "D", "T", "Qa", "Qi", "Sx", "Sp", "O", "N"

mineable = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
]
mine_buyable = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
]
mine_price = [
    [10**240, 10**255,  10**30,  10**45,  10**60],
    [10**225,  10**24,   10**3,   10**6,  10**75],
    [10**210,     500,       1,      50,  10**90],
    [10**195,  10**18,     100,  10**12, 10**105],
    [10**180, 10**165, 10**150, 10**135, 10**120]
]
ore_list = {
    # Ore Name  |  0. Price  1. P'addtion  2. P'multi  3. Appear  4. A'boost  5. Hardness  6. Rare  7. Unlock  8. Color
    "stone" : [1, 0, 1, 1, 0, 5, 1, [1, 1], (91, 92, 90)],
    "relic" : [5, 0, 1, 5, 0, 20, 2, [0, 0], (255, 230, 150)],
    "copper" : [10, 0, 1, 2, 0, 10, 1, [0, 1], (255, 150, 10)],
    "silver" : [50, 0, 1, 5, 0, 40, 1, [0, 1], (150, 151, 152)],
    "iron" : [150, 0, 1, 9, 0, 100, 2, [0, 1], (220, 220, 220)],
    "gold" : [1e3, 0, 1, 15, 0, 700, 2, [0, 1], (240, 190, 50)],
    "amethyst" : [1, 0, 1, 4, 0, 200, 3, [0, 1], (190, 100, 255)],
    "ruby" : [100, 0, 1, 13, 0, 1000, 3, [0, 1], (255, 30, 70)],
    "emerald" : [10e3, 0, 1, 25, 0, 100e3, 3, [0, 1], (0, 255, 150)],
    "diamond" : [1e6, 0, 1, 50, 0, 10e6, 4, [0, 0], (160, 245, 255)]
}
ore_appear = [1, 5, 2, 5, 9, 15, 4, 13, 25, 50]
ore_unlock_list = {
    "stone" : 0,
    "relic" : 3,
    "copper" : 30,
    "silver" : 50,
    "iron" : 500,
    "gold" : 1500,
    "amethyst" : 1e9,
    "ruby" : 100e9,
    "emerald" : 1e12,
    "diamond" : 0
}
total_ore_info_list = {
    # Ore Name  |  0. Break  1. Click  2. Earn Coin
    "stone" : [0, 0, 0],
    "relic" : [0, 0, 0],
    "copper" : [0, 0, 0],
    "silver" : [0, 0, 0],
    "iron" : [0, 0, 0],
    "gold" : [0, 0, 0],
    "amethyst" : [0, 0, 0],
    "ruby" : [0, 0, 0],
    "emerald" : [0, 0, 0],
    "diamond" : [0, 0, 0]
}
ore_upgrade_list = {
    # Ore Name  |  0. P'a$  1. P'm$  2. P'a+  3. P'm+  4. add P'a  5. add P'm  6. Lvl P'a  7. Lvl P'm
    "stone" : [1, 100, 0.1, 0.01, 0.3, 0, 1, 1],
    "relic" : [1, 100, 0.1, 0.01, 0.4, 0.01, 1, 1],
    "copper" : [1, 100, 0.1, 0.01, 0.5, 0.02, 1, 1],
    "silver" : [1, 100, 0.1, 0.01, 0.6, 0.03, 1, 1],
    "iron" : [1, 100, 0.1, 0.01, 0.7, 0.04, 1, 1],
    "gold" : [1, 100, 0.1, 0.01, 0.8, 0.05, 1, 1],
    "amethyst" : [1e6, 1e3, 0.1, 0.01, 1.1, 0.06, 1, 1],
    "ruby" : [1e6, 1e3, 0.1, 0.01, 1.2, 0.07, 1, 1],
    "emerald" : [1e6, 1e3, 0.1, 0.01, 1.3, 0.08, 1, 1],
    "diamond" : [1e12, 1e6, 0.1, 0.01, 1.4, 0.09, 1, 1]
}
ore_get_multiple_list = {
    # Ore Name  |  0. Multiple  1. Probability
    "stone" : [2, 0.1],
    "relic" : [2, 0.1],
    "copper" : [2, 0.1],
    "silver" : [2, 0.1],
    "iron" : [2, 0.1],
    "gold" : [2, 0.1],
    "amethyst" : [2, 0.1],
    "ruby" : [2, 0.1],
    "emerald" : [2, 0.1],
    "diamond" : [2, 0.1]
}
field = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
]
for ore_name in list(ore_list.keys()): ore_list[ore_name][3] = 0
ORE_SIZE = 80
ore_particles = [OreParticle(0, 0, (0, 0, 0))]
ore_particles.clear()
ORE_WAIT_STATE = "respawn"
ore_respawn_time = 5
field = [[[ORE_WAIT_STATE, 0] for row in range(5)] for col in range(5)]
ore_add = 0
ore_multiple = 0
ore_square = 1
relic_value = 1
relic_value_min = 0
relic_value_max = 10
relic_value_change_min = -3
relic_value_change_max = 3
relic_m_value = 1
relic_m_value_min = 0.01
relic_m_value_max = 10
relic_m_value_change_min = -0.1
relic_m_value_change_max = 0.1
relic_s_value = 1
relic_s_value_min = -0.1
relic_s_value_max = 0.1
relic_s_value_change_min = -0.01
relic_s_value_change_max = 0.01
relic_value_change = pygame.USEREVENT+1

draw_pickaxe()
st = SkillTree()
def sktr():
    skill_tree[(0, -1)]["guide"] = f"Increase\nP multipliere of Stone\n{turn_str_unit(ore_get_multiple_list["stone"][0])} -> {turn_str_unit(ore_get_multiple_list["stone"][0]+dec(0.1))}"
    skill_tree[(0, -2)]["guide"] = f"Increase\nP multipliere of Stone\n{turn_str_unit(ore_get_multiple_list["stone"][0])} -> {turn_str_unit(ore_get_multiple_list["stone"][0]+dec(0.1))}"
    skill_tree[(1, -1)]["guide"] = f"Increase\nP multipliere of Relic\n{turn_str_unit(ore_get_multiple_list["relic"][0])} -> {turn_str_unit(ore_get_multiple_list["relic"][0]+dec(0.1))}"
    skill_tree[(1, -2)]["guide"] = f"Increase\nP multipliere of Relic\n{turn_str_unit(ore_get_multiple_list["relic"][0])} -> {turn_str_unit(ore_get_multiple_list["relic"][0]+dec(0.1))}"
    skill_tree[(2, -1)]["guide"] = f"Increase\nP multipliere of Copper\n{turn_str_unit(ore_get_multiple_list["copper"][0])} -> {turn_str_unit(ore_get_multiple_list["copper"][0]+dec(0.1))}"
    skill_tree[(2, -2)]["guide"] = f"Increase\nP multipliere of Copper\n{turn_str_unit(ore_get_multiple_list["copper"][0])} -> {turn_str_unit(ore_get_multiple_list["copper"][0]+dec(0.1))}"

    skill_tree[(1, 0)]["guide"] = f"Add 1 to P'a\nP'a {turn_str_unit(ore_add)} -> {turn_str_unit(ore_add+dec(1))}"
    skill_tree[(2, 0)]["guide"] = f"Add 2 to P'a\nP'a {turn_str_unit(ore_add)} -> {turn_str_unit(ore_add+dec(2))}"
    skill_tree[(3, 0)]["guide"] = f"Add 3 to P'a\nP'a {turn_str_unit(ore_add)} -> {turn_str_unit(ore_add+dec(3))}"
    skill_tree[(1, 1)]["guide"] = f"Add 1 to P'm\nP'm {turn_str_unit(ore_multiple)} -> {turn_str_unit(ore_multiple+dec(1))}"
    skill_tree[(2, 1)]["guide"] = f"Add 1.5 to P'm\nP'm {turn_str_unit(ore_multiple)} -> {turn_str_unit(ore_multiple+dec(1.5))}"
    skill_tree[(3, 1)]["guide"] = f"Add 2 to P'm\nP'm {turn_str_unit(ore_multiple)} -> {turn_str_unit(ore_multiple+dec(2))}"
    skill_tree[(2, 2)]["guide"] = f"Add 0.001 to P'm\nP'm {turn_str_unit(ore_square)} -> {turn_str_unit(ore_square+dec(0.001))}"

    skill_tree[(-1, 0)]["guide"] = "You can use not only\nLeft-Click, but also\nRight-Click when mining"
    skill_tree[(-1, 1)]["guide"] = f"Reduce Ore renewable time\nOre cool {round(ore_respawn_time, 1)} -> {round(ore_respawn_time-0.1, 1)}"
    skill_tree[(-2, 1)]["guide"] = f"Reduce Ore renewable time\nOre cool {round(ore_respawn_time, 1)} -> {round(ore_respawn_time-0.1, 1)}"

pygame.draw.rect(relic_paint, ore_list["relic"][-1], (10, 10, 60, 60))
skill_tree = {
        (0, 0): {"name": "Unlock Pickaxe", "guide": "Unlock the Pickaxe!", "paint": equipped_pickaxe_dis.copy(), "req": None, "coin": 3, "command": st.unlock_pickaxe},
        (0, 1): {"name": "Unlock Relic", "guide": "You can discover Relic!", "paint": relic_paint, "req": (0, 0), "coin": 3, "command": SkillTree(ore="relic").unlock_ore},
        
        (0, -1): {"name": "Stone P Multiplier", "paint": None, "req": (0, 0), "coin": 100, "command": SkillTree(0.1, "stone").ore_multiplier},
        (0, -2): {"name": "Stone P Multiplier", "paint": None, "req": (0, -1), "coin": 100e3, "command": SkillTree(0.1, "stone").ore_multiplier},
        (1, -1): {"name": "Relic P Multiplier", "paint": None, "req": (0, -1), "coin": 100e3, "command": SkillTree(0.1, "relic").ore_multiplier},
        (1, -2): {"name": "Relic P Multiplier", "paint": None, "req": (1, -1), "coin": 10e6, "command": SkillTree(0.1, "relic").ore_multiplier},
        (2, -1): {"name": "Copper P Multiplier", "paint": None, "req": (1, -1), "coin": 10e6, "command": SkillTree(0.1, "copper").ore_multiplier},
        (2, -2): {"name": "Copper P Multiplier", "paint": None, "req": (2, -1), "coin": 1e9, "command": SkillTree(0.1, "copper").ore_multiplier},
        
        (1, 0): {"name": "P'a upgrade", "paint": img_p_a_upgrade, "req": (0, 0), "coin": 50, "command": SkillTree(1).P_a_upgrade},
        (2, 0): {"name": "P'a power UP", "paint": img_p_a_upgrade, "req": (1, 0), "coin": 10e3, "command": SkillTree(2).P_a_upgrade},
        (3, 0): {"name": "P'a +", "paint": img_p_a_upgrade, "req": (2, 0), "coin": 100e6, "command": SkillTree(3).P_a_upgrade},
        (1, 1): {"name": "P'm upgrade", "paint": img_p_m_upgrade, "req": (1, 0), "coin": 500e3, "command": SkillTree(1).P_m_upgrade},
        (2, 1): {"name": "P'm power up", "paint": img_p_m_upgrade, "req": (1, 1), "coin": 5e6, "command": SkillTree(1.5).P_m_upgrade},
        (3, 1): {"name": "P'm +", "paint": img_p_m_upgrade, "req": (2, 1), "coin": 1e9, "command": SkillTree(2).P_m_upgrade},
        (2, 2): {"name": "P's upgrade", "paint": img_p_s_upgrade, "req": (2, 1), "coin": 10e9, "command": SkillTree(0.001).P_s_upgrade},
        
        (-1, 0): {"name": "And Right-Click mine!", "paint": None, "req": (0, 0), "coin": 50, "command": st.unlock_right_mine},
        (-1, 1): {"name": "Ore cool down", "paint": img_cooldown, "req": (-1, 0), "coin": 20e3, "command": SkillTree(0.1).ore_respawn_cooltime_down},
        (-2, 1): {"name": "Ore cool down", "paint": img_cooldown, "req": (-1, 1), "coin": 10e9, "command": SkillTree(0.1).ore_respawn_cooltime_down}
}
skill_tree_lvl = {
    "0, 0": {"lvl": 0, "max_lvl": 1},
    "0, 1": {"lvl": 0, "max_lvl": 1},

    "0, -1": {"lvl": 0, "max_lvl": 10},
    "0, -2": {"lvl": 0, "max_lvl": 10},
    "1, -1": {"lvl": 0, "max_lvl": 10},
    "1, -2": {"lvl": 0, "max_lvl": 10},
    "2, -1": {"lvl": 0, "max_lvl": 10},
    "2, -2": {"lvl": 0, "max_lvl": 10},

    "1, 0": {"lvl": 0, "max_lvl": 20},
    "2, 0": {"lvl": 0, "max_lvl": 10},
    "3, 0": {"lvl": 0, "max_lvl": 10},
    "1, 1": {"lvl": 0, "max_lvl": 20},
    "2, 1": {"lvl": 0, "max_lvl": 10},
    "3, 1": {"lvl": 0, "max_lvl": 10},
    "2, 2": {"lvl": 0, "max_lvl": 20},

    "-1, 0": {"lvl": 0, "max_lvl": 1},
    "-1, 1": {"lvl": 0, "max_lvl": 10},
    "-2, 1": {"lvl": 0, "max_lvl": 10}
}
st_offset_x, st_offset_y = (dis_width-st_dis.get_width())/2, (dis_height-st_dis.get_height())/2
zoom = 1
st_hover = False

ach = Achieve()
achieve = [
    {"name": "Mining Stone", "paint": None, "req": ach.mining_stone}
]
ach_offset_y = 0
ach_hover = False

menu_list = {
    # Menu Name  |  0. Unlocked  1. Font-Size  2. Font-Color
    "Cave" : [1, 60, turn_brightness(ore_list["stone"][-1], 2)],
    "Upgrade" : [0, 38, lime],
    "Pickaxe" : [0, 45, (50, 200, 255)],
    "Achievement" : [0, 25, (255, 255, 100)],
    "Stats" : [0, 55, turn_brightness(green, 0.7)],
    "Option" : [1, 45, light_gray]
}
current_menu = "Cave"

# Program
SURFACE_LIST = {
    "dis" : Button(dis_x, dis_y, dis_width, dis_height, color=gray, surf="dis"),
    "info" : Button(info_x, info_y, info_width, info_height, color=gray, surf="info"),
    "menu" : Button(menu_x, menu_y, menu_width, menu_height, color=gray, surf="menu")
}
current_surface = "dis"
buttons = {(0, 0, 0, 0) : Button(0, 0, 0, 0)}
buttons.clear()
hitbox = 0
GRID_POSITION = tuple(product(range(5), range(5)))
_font_cache = {}
_text_cache = {}
right_click = False
playtime = 0
start_time = 0
clock = pygame.time.Clock()
tps = 60

earn_coin = 0
earn_coin_alpha = 255*2

ore_info_dis_show = False
ore_info_dis_show_keep = None

is_tutorial = True
tuto_stage = 1
tuto_text_alpha = 255

mouse_text_alpha = 255*2
mouse_color = white
mouse_press = [0, 0, 0]
clicking = [0, 0, 0]
pygame.mouse.set_visible(0)

sound_break_ore.set_volume(1)
sound_coin.set_volume(1)
sound_buy_upgrade.set_volume(.3)
sound_move_tab.set_volume(1)
sound_equip_pick.set_volume(1)
sound_break_pick.set_volume(1)
sound_guide_text.set_volume(1)
sound_careful_text.set_volume(1)
sound_cave_main.set_volume(.8)
sound_cave_wind1.set_volume(.5)
sound_cave_jumpsacre1.set_volume(.5)

_sound_cave_wind1 = pygame.USEREVENT+901
_sound_cave_jumpscare1 = pygame.USEREVENT+902
pygame.time.set_timer(_sound_cave_wind1, 1000*random.randint(10, 20))
pygame.time.set_timer(_sound_cave_jumpscare1, 1000*random.randint(20, 30))
sound_cave_main.play(-1)

load_data()
sktr()

draw_pickaxe()


Running = True
while Running:
    # Event - UserEvent
    keys = pygame.key.get_pressed()
    mouse_pos = pygame.mouse.get_pos()
    mouse_rel = pygame.mouse.get_rel()
    mouse_wheel = 0
    mouse_surf_pos = [mouse_pos[0]-SURFACE_LIST[current_surface].rect_value[0], mouse_pos[1]-SURFACE_LIST[current_surface].rect_value[1]]
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            save_data()
            Running = False
        if event.type == pygame.MOUSEWHEEL:
            mouse_wheel = event.y

        if event.type == _sound_cave_wind1:
            sound_cave_wind1.play()
            pygame.time.set_timer(_sound_cave_wind1, 1000*random.randint(10, 20))
        if event.type == _sound_cave_jumpscare1:
            sound_cave_jumpsacre1.play()
            pygame.time.set_timer(_sound_cave_jumpscare1, 1000*random.randint(20, 30))
        if event.type == relic_value_change:  # Relic Value Change
            ore_list["relic"][0] -= relic_value
            ore_list["relic"][2] -= relic_m_value
            relic_value += round(random.uniform(relic_value_change_min, relic_value_change_max), 3)
            relic_value = min(max(relic_value_min, relic_value), relic_value_max)
            relic_m_value += round(random.uniform(relic_m_value_change_min, relic_m_value_change_max), 3)
            relic_m_value = min(max(relic_m_value_min, relic_m_value), relic_m_value_max)
            relic_s_value += round(random.uniform(relic_s_value_change_min, relic_s_value_change_max), 3)
            relic_s_value = min(max(relic_s_value_min, relic_s_value), relic_s_value_max)
            ore_list["relic"][0] += relic_value
            ore_list["relic"][2] += relic_m_value
    
    mouse_current_press = pygame.mouse.get_pressed()
    mouse_press = [0, 0, 0]
    tab_chosen = (mouse_pos[1]-menu_y)//80
    mouse_color = sky if clicking[0] else orange if clicking[2] else purple if clicking[1] else white
    # Mouse Press
    for mouse_button in range(3):
        if clicking[mouse_button] and not mouse_current_press[mouse_button]: clicking[mouse_button] = 0
        if not clicking[mouse_button] and mouse_current_press[mouse_button]:
            mouse_press[mouse_button] = 1
            clicking[mouse_button] = 1
    # Event - Info Menu
    surf_keys = list(SURFACE_LIST.keys())
    for surface_name in surf_keys:
        if SURFACE_LIST[surface_name].on_surface: current_surface = surface_name
    if mouse_press[0]:
        if current_surface == "menu" and 0 <= mouse_surf_pos[0] <= menu_width and 0 <= tab_chosen <= len(menu_list)-1:  # Tab Move
            tab_key = list(menu_list.keys())[tab_chosen]
            if menu_list[tab_key][0]:
                if current_menu != tab_key:
                    current_menu = tab_key
                    sound_move_tab.play()
            else:
                mouse_text = Text({"display":{"text":"Not Unlocked", "color":light_gray}})
                mouse_text_alpha = 255*2
                sound_careful_text.play()
    # Event - Dis
    if current_menu == "Cave": Dis.Cave.event()
    elif current_menu == "Upgrade": Dis.Upgrade.event()
    elif current_menu == "Pickaxe": Dis.Pickaxe.event()
    elif current_menu == "Achievement": Dis.Achievement.event()
    elif current_menu == "Stats": Dis.Stats.event()
    elif current_menu == "Option": Dis.Option.event()

    # Background
    surface.fill(pygame.SRCALPHA)
    surface.fill(dark_gray)


    # Game logic
    # coin
    if coin > dec(1.79e308):
        coin = dec(1.79e308)
        prestige_infable = True
    
    # ore | mine
    ore_name_keys = list(ore_upgrade_list.keys())
    for col, row in GRID_POSITION:
        if coin >= mine_price[col][row]:  # Can buy Field or not
            mine_buyable[col][row] = 1
        else:
            mine_buyable[col][row] = 0
        if not mineable[col][row]:
            continue
        ore_name = field[col][row][0]
        if ore_name == ORE_WAIT_STATE:  # Wait State
            field[col][row][1] -= 1
            if field[col][row][1] <= 0:
                field[col][row] = [GetRandomOre(), 0]
        else:
            if field[col][row][1] >= ore_list[ore_name][5]:  # Earn Coin
                rarity = ore_list[ore_name][6]
                if random.uniform(0, 100) <= ore_get_multiple_list[ore_name][0]:
                    money_multiplier = ore_get_multiple_list[ore_name][1]
                    for _ in range(10): ore_particles.append(OreParticle(dis_x+dis_width//2-200+row*100, dis_y+dis_height//2-200+col*100, (235, 201, 36)))
                else: money_multiplier = 1
                earn_coin = ((ore_list[ore_name][0]+ore_list[ore_name][1]+(ore_add*rarity))*(ore_list[ore_name][2]+(ore_multiple*rarity)))**(ore_square*rarity**dec(1/4)+(relic_s_value if ore_name == "relic" else 0))*money_multiplier
                coin += earn_coin
                total_ore_info_list[ore_name][2] += earn_coin
                total_ore_info_list[ore_name][0] += 1
                earn_coin_alpha = 255*2
                sound_coin.play()
                field[col][row] = [ORE_WAIT_STATE, ore_respawn_time*tps]
    # Ore Unlock
    for ore_name in ore_name_keys:
        if coin >= ore_unlock_list[ore_name] and ore_list[ore_name][7][0] == 0:
            ore_list[ore_name][7][0] = 1
        if 0 not in ore_list[ore_name][7] and ore_list[ore_name][3] == 0:
            ore_list[ore_name][3] = ore_appear[ore_name_keys.index(ore_name)]
            sound_buy_upgrade.play()
            if ore_name == "relic":
                pygame.time.set_timer(relic_value_change, 1000*10)
    
    # is_tutorial
    if not is_tutorial:
        menu_list["Upgrade"][0] = 1
        menu_list["Achievement"][0] = 1
        menu_list["Stats"][0] = 1


    # Surface
    # info
    info.fill(turn_brightness(dark_gray, .6))
    info.blit(img_coin, img_coin.get_rect(center=(25, info_height/2-20)))
    Text({"display":{"text":turn_str_unit(coin)}, "font":{"size":50}}).draw(info, (50, info_height/2-20), ("left", "middle"))
    pygame.draw.line(info, turn_brightness(dark_gray, .5), (270, 0), (270, info_height), 3)
    equipped_pickaxe_dis = pygame.transform.scale(equipped_pickaxe_dis, (70, 70))
    info.blit(equipped_pickaxe_dis, equipped_pickaxe_dis.get_rect(center=(320, 45)))
    pygame.draw.rect(info, black, (280, 87, 80, 3), 0, 4)
    pygame.draw.rect(info, white, (281, 88, 78*(1 if equipped_pickaxe == "wood" else pickaxe_list[equipped_pickaxe][3]/pickaxe_list[equipped_pickaxe][4]), 1), 0, 4)
    pygame.draw.line(info, turn_brightness(dark_gray, .5), (370, 0), (370, info_height), 3)
    ore_info_dis_show = False
    ore_info_x = 380
    for n, ore_name in enumerate(ore_name_keys):  # Ore Info
        ore_prev_name = ore_name_keys[n-1]
        display_ore_name = ore_name[0].upper()+ore_name[1:]
        if n >= 9: continue
        if ore_list[ore_name][3]:  # Unlocked Ore
            rarity = ore_list[ore_name][6]
            prise_coin = ((ore_list[ore_name][0]+ore_list[ore_name][1]+ore_add*rarity)*(ore_list[ore_name][2]+ore_multiple*rarity))**(ore_square*rarity**dec(1/4)+(relic_s_value if ore_name == "relic" else 0))
            Text({"display":{"text":display_ore_name, "color":turn_brightness(ore_list[ore_name][-1], 1.1)}}).draw(info, (ore_info_x+40+n*100, 20), ("center", "middle"))
            Text({"display":{"text":turn_str_unit(prise_coin), "color":(255, 230, 100)}, "font":{"italic":True}}).draw(info, (ore_info_x+40+n*100, 50), ("center", "middle"))
            if ore_list[ore_name][6] == 1: pygame.draw.rect(info, turn_brightness(green, .7), (ore_info_x+5+n*100, 80, 70, 5))
            elif ore_list[ore_name][6] == 2: pygame.draw.rect(info, sky, (ore_info_x+5+n*100, 80, 70, 5))
            elif ore_list[ore_name][6] == 3: pygame.draw.rect(info, red, (ore_info_x+5+n*100, 80, 70, 5))
            elif ore_list[ore_name][6] == 4: pygame.draw.rect(info, purple, (ore_info_x+5+n*100, 80, 70, 5))

            # Info - Ore
            if (ore_info_x+n*100, 10, 80, 80) in buttons:
                if hitbox: buttons[(ore_info_x+n*100, 10, 80, 80)].show(info)
                if buttons[(ore_info_x+n*100, 10, 80, 80)].is_hover or (ore_info_dis_show_keep == ore_name and not ore_info_dis_show):
                    if (mouse_press[0] or mouse_press[2]) and current_surface == "info": ore_info_dis_show_keep = ore_name if ore_info_dis_show_keep != ore_name else None
                    ore_info_dis_show = True
                    ore_info_dis.fill(pygame.SRCALPHA)
                    pygame.draw.rect(ore_info_dis, dark_gray, (0, 0, 200, 150), 0, 5)
                    pygame.draw.rect(ore_info_dis, turn_brightness(dark_gray, .5), (0, 0, 200, 150), 1, 5)
                    if ore_info_dis_show_keep == ore_name:
                        pygame.draw.rect(ore_info_dis, turn_brightness(dark_gray, 1.5), (0, 0, 200, 150), 2, 5)
                    Text({"display":{"text":f"No.{n}", "color":light_gray}, "font":{"size":20, "italic":True}}).draw(ore_info_dis, (10, 10))
                    Text({"display":{"text":display_ore_name}}).draw(ore_info_dis, (50, 10))
                    Text({"display":{"text":"common" if rarity == 1 else "rare" if rarity == 2 else "epic", "color":turn_brightness(green, .7) if rarity == 1 else sky if rarity == 2 else red}, "font":{"size":20, "italic":True}}).draw(ore_info_dis, (195, 5), ("right", "top"))

                    Text({"display":{"text":f"P {turn_str_unit((ore_list[ore_name][0]+ore_list[ore_name][1])*ore_list[ore_name][2])}", "color":(255, 200, 50)}, "font":{"size":20}}).draw(ore_info_dis, (100, 40), ("right", "top"))
                    Text({"display":{"text":"( P' + P'a ) × P'm", "color":gray}, "font":{"size":15}}).draw(ore_info_dis, (5, 53))
                    
                    Text({"display":{"text":f" {turn_str_unit(ore_list[ore_name][0])}\n {turn_str_unit(ore_list[ore_name][1])}\n {turn_str_unit(ore_list[ore_name][2])}", "color":(255, 200, 50)}, "font":{"size":20}}).draw(ore_info_dis, (195, 40), ("right", "top"))
                    Text({"display":{"text":"P'", "color":(255, 200, 50)}, "font":{"size":15}}).draw(ore_info_dis, (195-Text({"display":{"text":f" {turn_str_unit(ore_list[ore_name][0])}\n {turn_str_unit(ore_list[ore_name][1])}\n {turn_str_unit(ore_list[ore_name][2])}", "color":(255, 200, 50)}, "font":{"size":20}}).width, 40), ("right", "top"))
                    Text({"display":{"text":"P'a", "color":(255, 200, 50)}, "font":{"size":15}}).draw(ore_info_dis, (195-Text({"display":{"text":f" {turn_str_unit(ore_list[ore_name][0])}\n {turn_str_unit(ore_list[ore_name][1])}\n {turn_str_unit(ore_list[ore_name][2])}", "color":(255, 200, 50)}, "font":{"size":20}}).width, 53), ("right", "top"))
                    Text({"display":{"text":"P'm", "color":(255, 200, 50)}, "font":{"size":15}}).draw(ore_info_dis, (195-Text({"display":{"text":f" {turn_str_unit(ore_list[ore_name][0])}\n {turn_str_unit(ore_list[ore_name][1])}\n {turn_str_unit(ore_list[ore_name][2])}", "color":(255, 200, 50)}, "font":{"size":20}}).width, 66), ("right", "top"))
                    Text([{"display":{"text":f"Coin from {display_ore_name}: {turn_str_unit(total_ore_info_list[ore_name][2])}\n{display_ore_name} Mined: {turn_str_unit(total_ore_info_list[ore_name][0])}\n{display_ore_name} Struct: {turn_str_unit(total_ore_info_list[ore_name][1])}\n{display_ore_name} Multiple: {turn_str_unit(ore_get_multiple_list[ore_name][0])}\n{display_ore_name} Probability: {round(ore_get_multiple_list[ore_name][1], 2)}%", "color":light_gray}, "font":{"size":15, "italic":True}}]).draw(ore_info_dis, (5, 90))
                    
            else:
                buttons[(ore_info_x+n*100, 10, 80, 80)] = Button((ore_info_x+n*100, 10, 80, 80), color=lime, surf="info")
            
        elif ore_list[ore_prev_name][3] != 0:  # Next Ore to Unlock
            Text({"display":{"text":display_ore_name, "color":ore_list[ore_name][-1]}}).draw(info, (ore_info_x+40+n*100, 20), ("center", "middle"))
            Text({"display":{"text":f"Unlock at {turn_str_unit(ore_unlock_list[ore_name])}", "color":light_gray}, "font":{"size":25, "italic":True}}).draw(info, (ore_info_x+40+n*100, 80), ("center", "middle"))
    pygame.draw.rect(info, black, (0, 0, info_width, info_height), 3)

    # menu
    menu.fill(black)
    pygame.draw.rect(menu, turn_brightness(dark_gray, 1.2), (0, 0, menu_width, len(menu_list.keys())*80))
    pygame.draw.rect(menu, menu_list["Cave"][-1], (20, 20, 40, 40))
    pygame.draw.polygon(menu, menu_list["Upgrade"][-1], ((48, 103), (65, 120), (48, 137), (31, 120)))
    pygame.draw.polygon(menu, turn_brightness(dark_gray, 1.2), ((35, 95), (60, 120), (35, 145), (10, 120)))
    pygame.draw.polygon(menu, menu_list["Upgrade"][-1], ((35, 100), (55, 120), (35, 140), (15, 120)))
    for col, tab in enumerate(menu_list.keys()):
        Text({"display":{"text":tab, "color":menu_list[tab][-1]}, "font":{"size":menu_list[tab][1]}}).draw(menu, (80, col*80+40), ("left", "middle"))
        if tab != current_menu:  # Not Chosen
            menu.blit(menu_mask_dis, (0, col*80))
        if not menu_list[tab][0]:  # Not Unlocked
            pygame.draw.rect(menu, turn_brightness(dark_gray, .5), (0, col*80, menu_width, 80))
            Text({"display":{"text":"Locked", "color":gray}, "font":{"size":40}}).draw(menu, (80, col*80+40), ("left", "middle"))
        pygame.draw.rect(menu, turn_brightness(dark_gray, .6), (0, col*80, menu_width, 80), 2)
    pygame.draw.rect(menu, black, (0, 0, menu_width, menu_height), 3)
    
    # main
    dis.fill(pygame.SRCALPHA)
    if current_menu == "Cave": Dis.Cave.draw()
    elif current_menu == "Upgrade": Dis.Upgrade.draw()
    elif current_menu == "Pickaxe": Dis.Pickaxe.draw()
    elif current_menu == "Achievement": Dis.Achievement.draw()
    elif current_menu == "Stats": Dis.Stats.draw()
    elif current_menu == "Option": Dis.Option.draw()

    surface.blit(info, (info_x, info_y))
    surface.blit(menu, (menu_x, menu_y))
    surface.blit(dis, (dis_x, dis_y))

    # Surface Text
    if is_tutorial:
        tutorial()
    if ore_info_dis_show or ore_info_dis_show_keep is not None:
        ore_info_dis.set_alpha(220)
        draw_on_mouse(ore_info_dis)
    if st_hover:
        st_info_dis.set_alpha(220)
        draw_on_mouse(st_info_dis)
    if ach_hover:
        ach_info_dis.set_alpha(220)
        draw_on_mouse(ach_info_dis)
    if mouse_text is not None:
        mouse_text._full_surface.set_alpha(int(mouse_text_alpha))
        mouse_text_alpha -= 255/tps*4
        mouse_text_alpha = max(0, mouse_text_alpha)
        if mouse_text_alpha > 0:
            draw_text_on_mouse(mouse_text)
        else:
            mouse_text = None
    
    # Mouse
    pygame.draw.rect(surface, mouse_color, (mouse_pos[0]-5, mouse_pos[1]-5, 10, 10), 1)

    pygame.display.update()
    clock.tick(tps)
    playtime = pygame.time.get_ticks()/1000 + start_time

pygame.quit()
quit