# Phira打击特效生成器

这是一个用于创建Phira游戏资源包中hit_fx.png文件的工具。hit_fx.png是游戏中击打特效的动画精灵表。

## 功能特性

- 设置动画帧的宽度和高度
- 指定动画的总帧数
- 上传单个图像帧
- 预览精灵表效果
- 生成并保存为hit_fx.png文件

## 项目结构

```
PhiHitFxGer/
├── main.py                 # 应用程序入口
├── requirements.txt        # 项目依赖
├── README.md              # 项目说明
└── src/                   # 源代码目录
    ├── ui/                # 用户界面模块
    │   ├── __init__.py
    │   ├── main_window.py # 主窗口类
    │   └── frame_uploader.py # 帧上传器
    ├── image_processing/  # 图像处理模块
    │   ├── __init__.py
    │   └── sprite_generator.py # 精灵表生成器
    └── utils/             # 工具模块
        └── __init__.py
```

## 使用方法

1. 运行 `main.py`
2. 输入每帧的宽度和高度（像素）
3. 输入动画的总帧数
4. 点击"开始生成"开始
5. 为每一帧上传对应的图片
6. 点击"保存hit_fx.png"保存到指定目录

## 依赖项

- Python 3.x
- PyQt6
- Pillow (可选，用于图像处理)

## 安装依赖

```bash
pip install -r requirements.txt
```

## 注意事项

- 所有帧的尺寸必须与设置的宽度和高度匹配
- 确保按正确的顺序上传帧以获得正确的动画效果
- 输出文件将被保存为hit_fx.png

## 许可证

MIT License