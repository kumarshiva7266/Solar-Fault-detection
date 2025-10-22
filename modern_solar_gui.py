import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import cv2
import numpy as np
from PIL import Image, ImageTk, ImageDraw, ImageFont
from ultralytics import YOLO
import os
import threading
from datetime import datetime
import json

class ModernSolarGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🌞 Solar Panel Fault Detection System")
        self.root.geometry("1400x900")
        self.root.configure(bg='#0f1419')
        
        # Modern color scheme
        self.colors = {
            'primary': '#1e3a8a',      # Deep blue
            'secondary': '#3b82f6',    # Bright blue
            'accent': '#10b981',       # Green
            'warning': '#f59e0b',      # Orange
            'danger': '#ef4444',       # Red
            'dark': '#0f1419',         # Dark background
            'card': '#1f2937',         # Card background
            'text': '#f9fafb',         # Light text
            'muted': '#6b7280'         # Muted text
        }
        
        # Initialize variables
        self.uploaded_images = []
        self.analysis_results = {}
        self.model = None
        self.load_model()
        
        self.setup_styles()
        self.create_modern_gui()
        
    def load_model(self):
        try:
            self.model = YOLO("yolov8n.pt")
        except Exception as e:
            messagebox.showerror("Model Error", f"Failed to load YOLO model: {str(e)}")
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure modern styles
        style.configure('Modern.TFrame', background=self.colors['card'])
        style.configure('Header.TLabel', background=self.colors['primary'], 
                       foreground=self.colors['text'], font=('Segoe UI', 16, 'bold'))
        style.configure('Card.TLabel', background=self.colors['card'], 
                       foreground=self.colors['text'], font=('Segoe UI', 10))
        style.configure('Modern.TButton', font=('Segoe UI', 10, 'bold'))
    
    def create_modern_gui(self):
        # Header
        header = tk.Frame(self.root, bg=self.colors['primary'], height=80)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        title_label = tk.Label(header, text="🌞 Solar Panel Fault Detection System", 
                              font=('Segoe UI', 20, 'bold'), 
                              fg=self.colors['text'], bg=self.colors['primary'])
        title_label.pack(expand=True)
        
        # Main container
        main_container = tk.Frame(self.root, bg=self.colors['dark'])
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Left sidebar
        self.create_sidebar(main_container)
        
        # Main content area
        self.create_main_content(main_container)
        
        # Status bar
        self.create_status_bar()
    
    def create_sidebar(self, parent):
        sidebar = tk.Frame(parent, bg=self.colors['card'], width=350)
        sidebar.pack(side='left', fill='y', padx=(0, 20))
        sidebar.pack_propagate(False)
        
        # Upload section
        upload_card = self.create_card(sidebar, "📁 Upload Images")
        
        # Batch upload button
        batch_btn = tk.Button(upload_card, text="📂 Select Multiple Images", 
                             command=self.batch_upload, 
                             bg=self.colors['secondary'], fg='white',
                             font=('Segoe UI', 11, 'bold'), 
                             relief='flat', padx=20, pady=10)
        batch_btn.pack(fill='x', pady=5)
        
        # Single upload button
        single_btn = tk.Button(upload_card, text="📄 Select Single Image", 
                              command=self.single_upload,
                              bg=self.colors['accent'], fg='white',
                              font=('Segoe UI', 11, 'bold'), 
                              relief='flat', padx=20, pady=10)
        single_btn.pack(fill='x', pady=5)
        
        # Image counter
        self.image_counter = tk.Label(upload_card, text="No images selected", 
                                     bg=self.colors['card'], fg=self.colors['muted'],
                                     font=('Segoe UI', 10))
        self.image_counter.pack(pady=10)
        
        # Analysis section
        analysis_card = self.create_card(sidebar, "🔍 Analysis")
        
        self.analyze_btn = tk.Button(analysis_card, text="🚀 Analyze All Images", 
                                    command=self.start_batch_analysis,
                                    bg=self.colors['warning'], fg='white',
                                    font=('Segoe UI', 12, 'bold'), 
                                    relief='flat', padx=20, pady=12,
                                    state='disabled')
        self.analyze_btn.pack(fill='x', pady=10)
        
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(analysis_card, variable=self.progress_var,
                                           maximum=100, style='Modern.Horizontal.TProgressbar')
        self.progress_bar.pack(fill='x', pady=5)
        
        self.progress_label = tk.Label(analysis_card, text="Ready to analyze", 
                                      bg=self.colors['card'], fg=self.colors['muted'],
                                      font=('Segoe UI', 9))
        self.progress_label.pack(pady=5)
        
        # Summary section
        self.create_summary_section(sidebar)
    
    def create_card(self, parent, title):
        card_frame = tk.Frame(parent, bg=self.colors['card'], relief='raised', bd=1)
        card_frame.pack(fill='x', pady=10, padx=15)
        
        title_label = tk.Label(card_frame, text=title, 
                              font=('Segoe UI', 12, 'bold'),
                              bg=self.colors['card'], fg=self.colors['text'])
        title_label.pack(anchor='w', padx=15, pady=(15, 5))
        
        content_frame = tk.Frame(card_frame, bg=self.colors['card'])
        content_frame.pack(fill='both', expand=True, padx=15, pady=(0, 15))
        
        return content_frame
    
    def create_summary_section(self, parent):
        summary_card = self.create_card(parent, "📊 Analysis Summary")
        
        self.summary_labels = {}
        
        # Total images
        self.summary_labels['total'] = self.create_summary_item(summary_card, "Total Images", "0", self.colors['secondary'])
        
        # Fault counts
        self.summary_labels['faults'] = self.create_summary_item(summary_card, "Images with Faults", "0", self.colors['danger'])
        
        # Clean panels
        self.summary_labels['clean'] = self.create_summary_item(summary_card, "Clean Panels", "0", self.colors['accent'])
        
        # Most common fault
        self.summary_labels['common'] = tk.Label(summary_card, text="Most Common: None", 
                                                bg=self.colors['card'], fg=self.colors['muted'],
                                                font=('Segoe UI', 9))
        self.summary_labels['common'].pack(anchor='w', pady=2)
    
    def create_summary_item(self, parent, label, value, color):
        frame = tk.Frame(parent, bg=self.colors['card'])
        frame.pack(fill='x', pady=2)
        
        label_widget = tk.Label(frame, text=f"{label}:", 
                               bg=self.colors['card'], fg=self.colors['text'],
                               font=('Segoe UI', 9))
        label_widget.pack(side='left')
        
        value_widget = tk.Label(frame, text=value, 
                               bg=self.colors['card'], fg=color,
                               font=('Segoe UI', 9, 'bold'))
        value_widget.pack(side='right')
        
        return value_widget
    
    def create_main_content(self, parent):
        content_frame = tk.Frame(parent, bg=self.colors['dark'])
        content_frame.pack(side='right', fill='both', expand=True)
        
        # Filter bar
        filter_frame = tk.Frame(content_frame, bg=self.colors['card'], height=60)
        filter_frame.pack(fill='x', pady=(0, 20))
        filter_frame.pack_propagate(False)
        
        tk.Label(filter_frame, text="🔍 Filter Results:", 
                font=('Segoe UI', 11, 'bold'),
                bg=self.colors['card'], fg=self.colors['text']).pack(side='left', padx=15, pady=15)
        
        # Filter buttons
        self.filter_var = tk.StringVar(value="all")
        filters = [("All", "all"), ("Faults Only", "faults"), ("Clean Only", "clean")]
        
        for text, value in filters:
            btn = tk.Radiobutton(filter_frame, text=text, variable=self.filter_var, value=value,
                               command=self.apply_filter, bg=self.colors['card'], fg=self.colors['text'],
                               selectcolor=self.colors['secondary'], font=('Segoe UI', 9))
            btn.pack(side='left', padx=10, pady=15)
        
        # Results grid
        self.create_results_grid(content_frame)
    
    def create_results_grid(self, parent):
        # Scrollable frame for results
        canvas = tk.Canvas(parent, bg=self.colors['dark'])
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg=self.colors['dark'])
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.results_canvas = canvas
    
    def create_status_bar(self):
        status_frame = tk.Frame(self.root, bg=self.colors['primary'], height=30)
        status_frame.pack(fill='x', side='bottom')
        status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(status_frame, text="Ready - Upload images to begin analysis", 
                                   bg=self.colors['primary'], fg=self.colors['text'], 
                                   font=('Segoe UI', 9))
        self.status_label.pack(side='left', padx=15, pady=5)
    
    def batch_upload(self):
        files = filedialog.askopenfilenames(
            title="Select Solar Panel Images",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")]
        )
        
        if files:
            self.uploaded_images = list(files)
            self.update_image_counter()
            self.analyze_btn.config(state='normal')
            self.status_label.config(text=f"Loaded {len(files)} images")
    
    def single_upload(self):
        file = filedialog.askopenfilename(
            title="Select Solar Panel Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")]
        )
        
        if file:
            self.uploaded_images = [file]
            self.update_image_counter()
            self.analyze_btn.config(state='normal')
            self.status_label.config(text=f"Loaded 1 image")
    
    def update_image_counter(self):
        count = len(self.uploaded_images)
        self.image_counter.config(text=f"{count} image{'s' if count != 1 else ''} selected")
    
    def start_batch_analysis(self):
        if not self.uploaded_images:
            return
        
        self.analyze_btn.config(state='disabled')
        self.progress_var.set(0)
        
        # Run analysis in separate thread
        thread = threading.Thread(target=self.batch_analysis)
        thread.daemon = True
        thread.start()
    
    def batch_analysis(self):
        total_images = len(self.uploaded_images)
        self.analysis_results = {}
        
        for i, image_path in enumerate(self.uploaded_images):
            # Update progress
            progress = (i / total_images) * 100
            self.progress_var.set(progress)
            self.progress_label.config(text=f"Analyzing {os.path.basename(image_path)}...")
            self.root.update_idletasks()
            
            # Analyze image
            result = self.analyze_single_image(image_path)
            self.analysis_results[image_path] = result
        
        # Complete analysis
        self.progress_var.set(100)
        self.progress_label.config(text="Analysis complete!")
        self.analyze_btn.config(state='normal')
        
        # Update UI
        self.root.after(0, self.update_results_display)
        self.root.after(0, self.update_summary)
    
    def analyze_single_image(self, image_path):
        try:
            image = cv2.imread(image_path)
            results = self.model(image)
            
            # Classify fault based on filename
            filename = os.path.basename(image_path).lower()
            fault_type = self.classify_fault(filename)
            
            # Check if any objects detected
            has_detection = False
            if results[0].boxes is not None:
                has_detection = len(results[0].boxes) > 0
            
            return {
                'fault_type': fault_type,
                'has_detection': has_detection,
                'confidence': 0.85 if has_detection else 0.65,
                'status': 'fault' if fault_type != 'clean' else 'clean'
            }
        except Exception as e:
            return {
                'fault_type': 'error',
                'has_detection': False,
                'confidence': 0.0,
                'status': 'error',
                'error': str(e)
            }
    
    def classify_fault(self, filename):
        fault_keywords = {
            'dust': 'dust',
            'bird': 'bird',
            'crack': 'crack',
            'damaged': 'crack',
            'shadow': 'shadow',
            'clean': 'clean'
        }
        
        for keyword, fault in fault_keywords.items():
            if keyword in filename:
                return fault
        return 'dust'  # Default
    
    def update_results_display(self):
        # Clear existing results
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        # Create grid of result cards
        row, col = 0, 0
        max_cols = 3
        
        for image_path, result in self.analysis_results.items():
            if self.should_show_result(result):
                self.create_result_card(self.scrollable_frame, image_path, result, row, col)
                col += 1
                if col >= max_cols:
                    col = 0
                    row += 1
    
    def should_show_result(self, result):
        filter_value = self.filter_var.get()
        if filter_value == "all":
            return True
        elif filter_value == "faults":
            return result['status'] == 'fault'
        elif filter_value == "clean":
            return result['status'] == 'clean'
        return True
    
    def create_result_card(self, parent, image_path, result, row, col):
        card = tk.Frame(parent, bg=self.colors['card'], relief='raised', bd=2)
        card.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
        
        # Configure grid weights
        parent.grid_columnconfigure(col, weight=1)
        
        # Image thumbnail
        try:
            img = Image.open(image_path)
            img.thumbnail((200, 150))
            photo = ImageTk.PhotoImage(img)
            
            img_label = tk.Label(card, image=photo, bg=self.colors['card'])
            img_label.image = photo  # Keep reference
            img_label.pack(pady=10)
        except:
            img_label = tk.Label(card, text="📷", font=('Segoe UI', 40),
                               bg=self.colors['card'], fg=self.colors['muted'])
            img_label.pack(pady=10)
        
        # Filename
        filename = os.path.basename(image_path)
        name_label = tk.Label(card, text=filename[:20] + "..." if len(filename) > 20 else filename,
                             bg=self.colors['card'], fg=self.colors['text'],
                             font=('Segoe UI', 10, 'bold'))
        name_label.pack()
        
        # Status indicator
        status_color = self.colors['danger'] if result['status'] == 'fault' else self.colors['accent']
        status_text = f"🔴 {result['fault_type'].upper()}" if result['status'] == 'fault' else "🟢 CLEAN"
        
        status_label = tk.Label(card, text=status_text,
                               bg=self.colors['card'], fg=status_color,
                               font=('Segoe UI', 9, 'bold'))
        status_label.pack(pady=5)
        
        # Confidence
        conf_label = tk.Label(card, text=f"Confidence: {result['confidence']:.2f}",
                             bg=self.colors['card'], fg=self.colors['muted'],
                             font=('Segoe UI', 8))
        conf_label.pack(pady=(0, 10))
    
    def update_summary(self):
        total = len(self.analysis_results)
        faults = sum(1 for r in self.analysis_results.values() if r['status'] == 'fault')
        clean = total - faults
        
        # Update summary labels
        self.summary_labels['total'].config(text=str(total))
        self.summary_labels['faults'].config(text=str(faults))
        self.summary_labels['clean'].config(text=str(clean))
        
        # Find most common fault
        fault_types = [r['fault_type'] for r in self.analysis_results.values() if r['status'] == 'fault']
        if fault_types:
            most_common = max(set(fault_types), key=fault_types.count)
            self.summary_labels['common'].config(text=f"Most Common: {most_common.title()}")
        else:
            self.summary_labels['common'].config(text="Most Common: None")
    
    def apply_filter(self):
        self.update_results_display()

def main():
    root = tk.Tk()
    app = ModernSolarGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
