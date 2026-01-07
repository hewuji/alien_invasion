import sys
import pygame

class Settings:
    def __init__(self):
        """初始化游戏的设置"""
        # 屏幕大小设置和背景颜色
        self.screen_width = 800
        self.screen_height = 800
        self.ai_color = (0,0,50)
        # 飞船的设置
        self.ship_speed_factor = 1.5
        self.ship_limit = 3
        #子弹设置
        self.bullet_speed_factor = 10
        self.bullet_width = 3
        self.bullet_height = 5
        self.bullet_color = 230, 60, 60
        self.bullets_allowed = 5
        # 外星人设置
        self.alien_speed_factor = 1
        self.fleet_drop_speed = 5
        # fleet_direction为1表示向右移，为-1表示向左移
        self.fleet_direction = 1
        # 以什么样的速度加快游戏节奏
        self.speedup_scale = 1.1
        self.initialize_dynamic_settings ()
    def initialize_dynamic_settings(self):
        """初始化随游戏进行而变化的设置"""
        self.ship_speed_factor = 1.5
        self.bullet_speed_factor = 3
        self.alien_speed_factor = 1
        # fleet_direction为1表示向右；为-1表示向左
        self.fleet_direction = 1
        # 记分
        self.alien_points = 50
    def increase_speed ( self ) :
        """提高速度设置"""
        self.ship_speed_factor *= self.speedup_scale
        self.bullet_speed_factor *= self.speedup_scale
        self.alien_speed_factor *= self.speedup_scale