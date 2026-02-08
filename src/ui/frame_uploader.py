from PyQt6.QtWidgets import QFileDialog, QMessageBox
from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt


class FrameUploader(QObject):
    # 自定义信号，当帧更新时发出
    frame_updated = pyqtSignal()
    
    def __init__(self, frame_width, frame_height, frame_count):
        super().__init__()
        self.frame_width = frame_width
        self.frame_height = frame_height
        self.frame_count = frame_count
        self.frames = [None] * frame_count
    
    def select_frame(self, frame_index):
        file_path, _ = QFileDialog.getOpenFileName(
            None, 
            f"选择第{frame_index + 1}帧", 
            "", 
            "图像文件 (*.png *.jpg *.jpeg *.bmp)"
        )
        
        if file_path:
            # 加载并调整图像大小以匹配指定尺寸
            pixmap = QPixmap(file_path)
            if pixmap.width() != self.frame_width or pixmap.height() != self.frame_height:
                pixmap = pixmap.scaled(
                    self.frame_width, 
                    self.frame_height, 
                    Qt.AspectRatioMode.IgnoreAspectRatio, 
                    Qt.TransformationMode.SmoothTransformation
                )
            
            self.frames[frame_index] = pixmap
            self.frame_updated.emit()  # 发出信号通知帧已更新
    
    def get_frames(self):
        """获取所有帧的副本"""
        return self.frames.copy()
    
    def get_frame(self, index):
        """获取特定索引的帧"""
        if 0 <= index < len(self.frames):
            return self.frames[index]
        return None
    
    def set_frame(self, index, pixmap):
        """设置特定索引的帧"""
        if 0 <= index < len(self.frames):
            self.frames[index] = pixmap
            self.frame_updated.emit()