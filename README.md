# 🌞 Solar Panel Fault Detection System

A modern, AI-powered GUI application for detecting and analyzing faults in solar panels using computer vision and machine learning.

## ✨ Features

### 🎨 Modern Interface
- **CSS-like styling** with dark theme and modern colors
- **Responsive design** with card-based layout
- **Professional dashboard** with real-time statistics
- **Smooth animations** and progress indicators

### 📁 Batch Processing
- **Upload multiple images** at once
- **Batch analysis** with progress tracking
- **Grid view results** showing all analyzed images
- **Filter and sort** results by fault type

### 🔍 AI-Powered Detection
- **YOLO object detection** for panel identification
- **Automatic fault classification**:
  - 🟤 **Dust** - Surface contamination
  - 🐦 **Bird** - Bird droppings/nesting
  - ❌ **Crack** - Physical damage
  - 🌫️ **Shadow** - Shading issues
  - 🔥 **Hotspot** - Overheating
  - ✅ **Clean** - No issues

### 📊 Analytics Dashboard
- **Real-time statistics** summary
- **Fault distribution** analysis
- **Most common issues** identification
- **Maintenance priority** recommendations

## 🚀 Quick Start

### Option 1: Double-click Launcher
```
Double-click: run_modern_gui.bat
```

### Option 2: Command Line
```powershell
& "C:/Program Files/Python313/python.exe" "f:/solar detection/modern_solar_gui.py"
```

## 📖 How to Use

### 1. Upload Images
- Click **"📂 Select Multiple Images"** for batch processing
- Or **"📄 Select Single Image"** for individual analysis
- Supported formats: JPG, PNG, BMP, TIFF

### 2. Analyze Panels
- Click **"🚀 Analyze All Images"** to start detection
- Watch the progress bar for real-time updates
- Results appear automatically in the grid view

### 3. Review Results
- **Grid View**: See all analyzed images with thumbnails
- **Color Coding**: 
  - 🔴 Red = Fault detected
  - 🟢 Green = Clean panel
- **Filter Options**: All, Faults Only, Clean Only

### 4. Check Summary
- **Total Images**: Number of analyzed images
- **Images with Faults**: Count of problematic panels
- **Clean Panels**: Count of healthy panels
- **Most Common Fault**: Primary issue type

## 🎯 Fault Types & Solutions

| Fault Type | Description | Solution |
|------------|-------------|----------|
| **Dust** | Surface contamination | Regular cleaning with soft brush |
| **Bird** | Droppings/nesting | Install deterrents, immediate cleaning |
| **Crack** | Physical damage | Panel replacement required |
| **Shadow** | Reduced sunlight | Trim vegetation, relocate obstructions |
| **Hotspot** | Overheating cells | Check connections, ensure ventilation |

## 🔧 Technical Requirements

### Dependencies
- Python 3.13+
- OpenCV (`cv2`)
- Ultralytics YOLO
- Pillow (PIL)
- NumPy
- Tkinter (built-in)

### System Requirements
- Windows 10/11
- 4GB+ RAM
- Graphics card (recommended for faster processing)

## 📁 File Structure

```
f:/solar detection/
├── modern_solar_gui.py      # Main modern GUI application
├── solar_panel_gui.py       # Original GUI (single image)
├── solar_detection.py       # Command-line version
├── run_modern_gui.bat       # Modern GUI launcher
├── run_gui.bat             # Original GUI launcher
├── yolov8n.pt              # YOLO model file
├── local_panels/           # Sample images directory
└── README.md               # This file
```

## 🎨 Design Features

### Color Scheme
- **Primary**: Deep Blue (#1e3a8a)
- **Secondary**: Bright Blue (#3b82f6)
- **Accent**: Green (#10b981)
- **Warning**: Orange (#f59e0b)
- **Danger**: Red (#ef4444)
- **Dark**: Background (#0f1419)

### Modern UI Elements
- **Card-based layout** for organized content
- **Gradient backgrounds** and shadows
- **Hover effects** and smooth transitions
- **Professional typography** (Segoe UI)
- **Responsive grid system**

## 🔄 Comparison: Original vs Modern GUI

| Feature | Original GUI | Modern GUI |
|---------|-------------|------------|
| **Design** | Basic tkinter | CSS-styled modern |
| **Images** | Single upload | Batch processing |
| **Results** | Text-based | Visual grid cards |
| **Filtering** | None | All/Faults/Clean |
| **Summary** | Basic | Dashboard analytics |
| **Progress** | Simple bar | Real-time updates |

## 🚨 Troubleshooting

### Common Issues
1. **Model not loading**: Ensure `yolov8n.pt` is in the directory
2. **Import errors**: Install required packages with pip
3. **GUI not opening**: Check Python path in launcher script
4. **Slow analysis**: Reduce image size or use GPU acceleration

### Performance Tips
- **Resize large images** before analysis
- **Close other applications** during batch processing
- **Use SSD storage** for faster file access
- **Enable GPU** if available for YOLO model

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure images are in supported formats
4. Check system requirements

---

**🌞 Enjoy analyzing your solar panels with style!**
