from PyQt6.QtGui import QPixmap, QPainter
from PyQt6.QtCore import Qt


class SpriteSheetGenerator:
    def __init__(self):
        pass
    
    def create_sprite_sheet(self, frames, frame_width, frame_height, frame_count):
        """
        创建精灵表 - 将所有帧水平排列
        :param frames: 帧列表
        :param frame_width: 单帧宽度
        :param frame_height: 单帧高度
        :param frame_count: 总帧数
        :return: QPixmap类型的精灵表
        """
        sprite_width = frame_width * frame_count
        sprite_height = frame_height
        
        sprite_sheet = QPixmap(sprite_width, sprite_height)
        sprite_sheet.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(sprite_sheet)
        
        for i, frame in enumerate(frames):
            if frame is not None:
                x = i * frame_width
                painter.drawPixmap(x, 0, frame)
        
        painter.end()
        return sprite_sheet
    
    def create_vertical_sprite_sheet(self, frames, frame_width, frame_height, frames_per_row):
        """
        创建垂直排列的精灵表 - 每行固定帧数
        :param frames: 帧列表
        :param frame_width: 单帧宽度
        :param frame_height: 单帧高度
        :param frames_per_row: 每行帧数
        :return: QPixmap类型的精灵表
        """
        visible_frames = [f for f in frames if f is not None]
        total_frames = len(visible_frames)
        
        rows = (total_frames + frames_per_row - 1) // frames_per_row
        sprite_width = frame_width * min(frames_per_row, total_frames)
        sprite_height = frame_height * rows
        
        sprite_sheet = QPixmap(sprite_width, sprite_height)
        sprite_sheet.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(sprite_sheet)
        
        for i, frame in enumerate(visible_frames):
            row = i // frames_per_row
            col = i % frames_per_row
            x = col * frame_width
            y = row * frame_height
            painter.drawPixmap(x, y, frame)
        
        painter.end()
        return sprite_sheet