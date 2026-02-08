import sys
import os
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QPushButton, QFileDialog, QMessageBox,
                             QGroupBox, QGridLayout)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QIcon, QPainter


class HitFXGenerator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Phira打击特效生成器")
        self.setGeometry(100, 100, 600, 500)
        
        # Variables to store user inputs
        self.frame_width = 0
        self.frame_height = 0
        self.frame_count = 0
        self.frames = []
        self.output_directory = ""
        
        self.init_ui()
    
    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout(central_widget)
        
        # Title
        title_label = QLabel("Phira打击特效生成器")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px;")
        layout.addWidget(title_label)
        
        # Input group
        input_group = QGroupBox("配置参数")
        input_layout = QGridLayout(input_group)
        
        # Frame width input
        width_label = QLabel("帧宽度:")
        self.width_input = QLineEdit()
        self.width_input.setPlaceholderText("输入帧的宽度（像素）")
        input_layout.addWidget(width_label, 0, 0)
        input_layout.addWidget(self.width_input, 0, 1)
        
        # Frame height input
        height_label = QLabel("帧高度:")
        self.height_input = QLineEdit()
        self.height_input.setPlaceholderText("输入帧的高度（像素）")
        input_layout.addWidget(height_label, 1, 0)
        input_layout.addWidget(self.height_input, 1, 1)
        
        # Frame count input
        count_label = QLabel("帧数量:")
        self.count_input = QLineEdit()
        self.count_input.setPlaceholderText("输入动画总帧数")
        input_layout.addWidget(count_label, 2, 0)
        input_layout.addWidget(self.count_input, 2, 1)
        
        layout.addWidget(input_group)
        
        # Generate button
        self.generate_btn = QPushButton("开始生成")
        self.generate_btn.clicked.connect(self.start_generation)
        layout.addWidget(self.generate_btn)
        
        # Frame upload section
        self.upload_section = QGroupBox("上传帧图片")
        self.upload_layout = QVBoxLayout(self.upload_section)
        self.upload_section.setVisible(False)
        layout.addWidget(self.upload_section)
        
        # Preview area
        self.preview_area = QGroupBox("预览")
        preview_layout = QVBoxLayout(self.preview_area)
        
        self.preview_label = QLabel("上传帧后在此处查看预览")
        self.preview_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview_label.setMinimumHeight(200)
        self.preview_label.setStyleSheet("border: 1px solid gray; background-color: lightgray;")
        preview_layout.addWidget(self.preview_label)
        
        layout.addWidget(self.preview_area)
        self.preview_area.setVisible(False)
        
        # Save button
        self.save_btn = QPushButton("保存hit_fx.png")
        self.save_btn.clicked.connect(self.save_hit_fx)
        self.save_btn.setVisible(False)
        layout.addWidget(self.save_btn)
    
    def start_generation(self):
        # Get user inputs
        try:
            self.frame_width = int(self.width_input.text())
            self.frame_height = int(self.height_input.text())
            self.frame_count = int(self.count_input.text())
            
            if self.frame_width <= 0 or self.frame_height <= 0 or self.frame_count <= 0:
                raise ValueError("值必须为正整数")
                
        except ValueError as e:
            QMessageBox.warning(self, "输入错误", f"请输入有效的正整数: {str(e)}")
            return
        
        # Initialize frames list
        self.frames = [None] * self.frame_count
        
        # Show upload section
        self.create_upload_widgets()
        self.upload_section.setVisible(True)
        self.preview_area.setVisible(True)
        self.save_btn.setVisible(True)
        
        # Disable config inputs
        self.width_input.setEnabled(False)
        self.height_input.setEnabled(False)
        self.count_input.setEnabled(False)
        self.generate_btn.setEnabled(False)
    
    def create_upload_widgets(self):
        # Clear previous widgets
        for i in reversed(range(self.upload_layout.count())):
            self.upload_layout.itemAt(i).widget().setParent(None)
        
        # Create upload buttons for each frame
        for i in range(self.frame_count):
            frame_layout = QHBoxLayout()
            
            label = QLabel(f"第{i+1}帧:")
            frame_layout.addWidget(label)
            
            btn = QPushButton("选择图片")
            btn.setObjectName(f"frame_{i}")
            btn.clicked.connect(lambda _, idx=i: self.select_frame(idx))
            frame_layout.addWidget(btn)
            
            self.upload_layout.addLayout(frame_layout)
    
    def select_frame(self, frame_index):
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            f"选择第{frame_index + 1}帧", 
            "", 
            "图像文件 (*.png *.jpg *.jpeg *.bmp)"
        )
        
        if file_path:
            # Load and resize the image to match the specified dimensions
            pixmap = QPixmap(file_path)
            if pixmap.width() != self.frame_width or pixmap.height() != self.frame_height:
                pixmap = pixmap.scaled(
                    self.frame_width, 
                    self.frame_height, 
                    Qt.AspectRatioMode.IgnoreAspectRatio, 
                    Qt.TransformationMode.SmoothTransformation
                )
            
            self.frames[frame_index] = pixmap
            self.update_preview()
    
    def update_preview(self):
        # Display a preview of the current frames
        if not any(self.frames):
            self.preview_label.setText("Upload frames to see preview here")
            return
        
        # Create a temporary preview showing all uploaded frames
        total_width = min(500, self.frame_width * self.frame_count)
        max_frames_per_row = total_width // self.frame_width
        rows_needed = (sum(1 for f in self.frames if f is not None) + max_frames_per_row - 1) // max_frames_per_row
        
        preview_height = min(200, self.frame_height * rows_needed)
        preview_pixmap = QPixmap(total_width, preview_height)
        preview_pixmap.fill(Qt.GlobalColor.lightGray)
        
        painter = QPainter(preview_pixmap)
        row = 0
        col = 0
        
        for i, frame in enumerate(self.frames):
            if frame is not None:
                x = col * self.frame_width
                y = row * self.frame_height
                
                if x + self.frame_width > total_width:
                    col = 0
                    row += 1
                    x = 0
                    y = row * self.frame_height
                
                if y + self.frame_height <= preview_height:
                    painter.drawPixmap(x, y, frame)
                    col += 1
        
        painter.end()
        self.preview_label.setPixmap(preview_pixmap)
    
    def save_hit_fx(self):
        if not all(self.frames):
            missing_frames = [i+1 for i, frame in enumerate(self.frames) if frame is None]
            QMessageBox.warning(self, "缺少帧", 
                              f"请上传所有帧。缺少的帧: {missing_frames}")
            return
        
        # Ask for output directory
        directory = QFileDialog.getExistingDirectory(self, "选择输出目录")
        if not directory:
            return
        
        self.output_directory = directory
        
        # Combine frames into a single sprite sheet
        self.combine_frames()
    
    def combine_frames(self):
        # Create the sprite sheet - arrange frames horizontally
        sprite_width = self.frame_width * self.frame_count
        sprite_height = self.frame_height
        
        sprite_sheet = QPixmap(sprite_width, sprite_height)
        sprite_sheet.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(sprite_sheet)
        
        for i, frame in enumerate(self.frames):
            x = i * self.frame_width
            painter.drawPixmap(x, 0, frame)
        
        painter.end()
        
        # Save the sprite sheet as hit_fx.png
        output_path = os.path.join(self.output_directory, "hit_fx.png")
        if sprite_sheet.save(output_path, "PNG"):
            QMessageBox.information(self, "成功", f"hit_fx.png 已成功保存至:\n{output_path}")
        else:
            QMessageBox.critical(self, "错误", "保存 hit_fx.png 失败")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HitFXGenerator()
    window.show()
    sys.exit(app.exec())