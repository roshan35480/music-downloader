import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading

try:
    import yt_dlp  # type: ignore
except ImportError:
    print("yt-dlp is not installed. Please install it using: pip install yt-dlp")
    sys.exit(1)


class YouTubeMusicDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Music Downloader - Roshan")
        self.root.geometry("800x750")
        self.root.resizable(False, False)
        
        # Modern, vibrant color scheme
        self.colors = {
            'bg_primary': '#0a0a0a',
            'bg_secondary': '#121212',
            'bg_card': '#1e1e1e',
            'bg_card_hover': '#252525',
            'bg_input': '#2a2a2a',
            'bg_input_focus': '#333333',
            'bg_button_primary': '#ff0000',
            'bg_button_primary_hover': '#ff1a1a',
            'bg_button_secondary': '#3a3a3a',
            'bg_button_secondary_hover': '#4a4a4a',
            'text_primary': '#ffffff',
            'text_secondary': '#e0e0e0',
            'text_muted': '#a0a0a0',
            'accent': '#ff0000',
            'accent_light': '#ff3333',
            'border': '#333333',
            'border_light': '#404040',
            'success': '#4caf50',
            'error': '#f44336',
            'gradient_start': '#1a1a1a',
            'gradient_end': '#0f0f0f',
        }
        
        # Configure root background
        self.root.configure(bg=self.colors['bg_primary'])
        
        # Owner information
        self.owner_name = "Roshan"
        self.owner_email = "roshanofficial038@gmail.com"
        
        # Default download path
        self.download_path = os.path.join(os.path.expanduser("~"), "Downloads", "YouTube Music")
        os.makedirs(self.download_path, exist_ok=True)
        
        self.setup_ui()
        
    def setup_ui(self):
        # Header with modern design
        header_frame = tk.Frame(self.root, bg=self.colors['bg_secondary'], height=100)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        # Title container with better spacing
        title_container = tk.Frame(header_frame, bg=self.colors['bg_secondary'])
        title_container.pack(expand=True, fill=tk.BOTH, pady=25)
        
        # Icon and title
        icon_title_frame = tk.Frame(title_container, bg=self.colors['bg_secondary'])
        icon_title_frame.pack()
        
        title_label = tk.Label(
            icon_title_frame,
            text="🎵",
            font=("Segoe UI", 28),
            bg=self.colors['bg_secondary'],
            fg=self.colors['accent']
        )
        title_label.pack(side=tk.LEFT, padx=(0, 10))
        
        title_text_frame = tk.Frame(icon_title_frame, bg=self.colors['bg_secondary'])
        title_text_frame.pack(side=tk.LEFT)
        
        main_title = tk.Label(
            title_text_frame,
            text="YouTube Music Downloader",
            font=("Segoe UI", 24, "bold"),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary']
        )
        main_title.pack(anchor=tk.W)
        
        subtitle_label = tk.Label(
            title_text_frame,
            text="Download high-quality music instantly",
            font=("Segoe UI", 10),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_muted']
        )
        subtitle_label.pack(anchor=tk.W, pady=(2, 0))
        
        # Main content frame with padding
        main_frame = tk.Frame(self.root, bg=self.colors['bg_primary'], padx=40, pady=35)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # URL input card
        url_card = tk.Frame(main_frame, bg=self.colors['bg_card'], relief=tk.FLAT, bd=0)
        url_card.pack(fill=tk.X, pady=(0, 20))
        
        # Card padding frame
        url_card_content = tk.Frame(url_card, bg=self.colors['bg_card'], padx=20, pady=20)
        url_card_content.pack(fill=tk.X)
        
        url_label = tk.Label(
            url_card_content,
            text="Video URL",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['bg_card'],
            fg=self.colors['text_primary']
        )
        url_label.pack(anchor=tk.W, pady=(0, 12))
        
        # Input field with modern styling
        url_input_container = tk.Frame(url_card_content, bg=self.colors['bg_input'], relief=tk.FLAT)
        url_input_container.pack(fill=tk.X)
        
        url_input_inner = tk.Frame(url_input_container, bg=self.colors['bg_input'], padx=18, pady=16)
        url_input_inner.pack(fill=tk.X, padx=2, pady=2)
        
        self.url_entry = tk.Entry(
            url_input_inner,
            font=("Segoe UI", 11),
            bg=self.colors['bg_input'],
            fg=self.colors['text_primary'],
            insertbackground=self.colors['accent'],
            relief=tk.FLAT,
            bd=0,
            highlightthickness=0
        )
        self.url_entry.pack(fill=tk.X)
        self.url_entry.insert(0, "https://www.youtube.com/watch?v=...")
        self.url_entry.config(fg=self.colors['text_muted'])
        self.url_entry.bind("<FocusIn>", lambda e: self._on_url_focus_in())
        self.url_entry.bind("<FocusOut>", lambda e: self._on_url_focus_out())
        self.url_entry.bind("<Return>", lambda e: self.download_music())
        
        # Quality and Path card (combined)
        settings_card = tk.Frame(main_frame, bg=self.colors['bg_card'], relief=tk.FLAT, bd=0)
        settings_card.pack(fill=tk.X, pady=(0, 20))
        
        settings_card_content = tk.Frame(settings_card, bg=self.colors['bg_card'], padx=20, pady=20)
        settings_card_content.pack(fill=tk.X)
        
        # Quality selection
        quality_label = tk.Label(
            settings_card_content,
            text="Audio Quality",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['bg_card'],
            fg=self.colors['text_primary']
        )
        quality_label.pack(anchor=tk.W, pady=(0, 12))
        
        quality_container = tk.Frame(settings_card_content, bg=self.colors['bg_input'], relief=tk.FLAT)
        quality_container.pack(fill=tk.X, pady=(0, 20))
        
        quality_inner = tk.Frame(quality_container, bg=self.colors['bg_input'], padx=16, pady=14)
        quality_inner.pack(fill=tk.X, padx=2, pady=2)
        
        self.quality_var = tk.StringVar(value="best")
        quality_options = [
            ("Best", "best", "320 kbps"),
            ("High", "192", "192 kbps"),
            ("Medium", "128", "128 kbps"),
            ("Low", "64", "64 kbps")
        ]
        
        for i, (text, value, bitrate) in enumerate(quality_options):
            quality_option_frame = tk.Frame(quality_inner, bg=self.colors['bg_input'])
            quality_option_frame.pack(side=tk.LEFT, padx=(0, 25))
            
            rb = tk.Radiobutton(
                quality_option_frame,
                text=text,
                variable=self.quality_var,
                value=value,
                font=("Segoe UI", 11, "bold"),
                bg=self.colors['bg_input'],
                fg=self.colors['text_primary'],
                selectcolor=self.colors['accent'],
                activebackground=self.colors['bg_input'],
                activeforeground=self.colors['text_primary'],
                indicatoron=True,
                cursor="hand2"
            )
            rb.pack(side=tk.LEFT)
            
            bitrate_label = tk.Label(
                quality_option_frame,
                text=bitrate,
                font=("Segoe UI", 9),
                bg=self.colors['bg_input'],
                fg=self.colors['text_muted']
            )
            bitrate_label.pack(side=tk.LEFT, padx=(6, 0))
        
        # Download path section
        path_label = tk.Label(
            settings_card_content,
            text="Download Location",
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['bg_card'],
            fg=self.colors['text_primary']
        )
        path_label.pack(anchor=tk.W, pady=(0, 12))
        
        path_input_container = tk.Frame(settings_card_content, bg=self.colors['bg_input'], relief=tk.FLAT)
        path_input_container.pack(fill=tk.X)
        
        path_inner = tk.Frame(path_input_container, bg=self.colors['bg_input'], padx=18, pady=16)
        path_inner.pack(fill=tk.X, padx=2, pady=2)
        
        self.path_entry = tk.Entry(
            path_inner,
            font=("Segoe UI", 10),
            bg=self.colors['bg_input'],
            fg=self.colors['text_primary'],
            insertbackground=self.colors['accent'],
            relief=tk.FLAT,
            bd=0,
            highlightthickness=0
        )
        self.path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.path_entry.insert(0, self.download_path)
        
        browse_btn = tk.Button(
            path_inner,
            text="Browse",
            command=self.browse_folder,
            font=("Segoe UI", 10, "bold"),
            bg=self.colors['bg_button_secondary'],
            fg=self.colors['text_primary'],
            activebackground=self.colors['bg_button_secondary_hover'],
            activeforeground=self.colors['text_primary'],
            relief=tk.FLAT,
            padx=24,
            pady=12,
            cursor="hand2",
            bd=0
        )
        browse_btn.pack(side=tk.RIGHT, padx=(12, 0))
        
        # Download button section
        button_container = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        button_container.pack(pady=(5, 20))
        
        self.download_btn = tk.Button(
            button_container,
            text="Download MP3",
            command=self.download_music,
            font=("Segoe UI", 14, "bold"),
            bg=self.colors['bg_button_primary'],
            fg=self.colors['text_primary'],
            activebackground=self.colors['bg_button_primary_hover'],
            activeforeground=self.colors['text_primary'],
            relief=tk.FLAT,
            padx=50,
            pady=18,
            cursor="hand2",
            bd=0
        )
        self.download_btn.pack()
        
        # Progress section card
        progress_card = tk.Frame(main_frame, bg=self.colors['bg_card'], relief=tk.FLAT, bd=0)
        progress_card.pack(fill=tk.X, pady=(0, 0))
        
        progress_card_content = tk.Frame(progress_card, bg=self.colors['bg_card'], padx=20, pady=18)
        progress_card_content.pack(fill=tk.X)
        
        self.progress_var = tk.StringVar(value="Ready to download")
        progress_label = tk.Label(
            progress_card_content,
            textvariable=self.progress_var,
            font=("Segoe UI", 10),
            bg=self.colors['bg_card'],
            fg=self.colors['text_secondary']
        )
        progress_label.pack(anchor=tk.W, pady=(0, 12))
        
        # Custom styled progress bar container
        progress_bar_container = tk.Frame(progress_card_content, bg=self.colors['bg_input'], relief=tk.FLAT, height=6)
        progress_bar_container.pack(fill=tk.X)
        progress_bar_container.pack_propagate(False)
        
        # Configure progress bar style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Modern.Horizontal.TProgressbar",
                       background=self.colors['accent'],
                       troughcolor=self.colors['bg_input'],
                       borderwidth=0,
                       lightcolor=self.colors['accent'],
                       darkcolor=self.colors['accent'])
        
        self.progress_bar = ttk.Progressbar(
            progress_bar_container,
            mode='indeterminate',
            style="Modern.Horizontal.TProgressbar",
            length=720
        )
        self.progress_bar.pack(fill=tk.X, padx=2, pady=2)
        
        # Footer
        footer_frame = tk.Frame(self.root, bg=self.colors['bg_secondary'], height=45)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        
        footer_text = f"Created by {self.owner_name} • {self.owner_email}"
        footer_label = tk.Label(
            footer_frame,
            text=footer_text,
            font=("Segoe UI", 8),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_muted']
        )
        footer_label.pack(pady=12)
    
    def _on_url_focus_in(self):
        current_text = self.url_entry.get()
        if current_text == "https://www.youtube.com/watch?v=...":
            self.url_entry.delete(0, tk.END)
            self.url_entry.config(fg=self.colors['text_primary'])
    
    def _on_url_focus_out(self):
        if not self.url_entry.get():
            self.url_entry.insert(0, "https://www.youtube.com/watch?v=...")
            self.url_entry.config(fg=self.colors['text_muted'])
        
    def browse_folder(self):
        folder = filedialog.askdirectory(initialdir=self.download_path)
        if folder:
            self.download_path = folder
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, folder)
    
    def download_music(self):
        url = self.url_entry.get().strip()
        
        # Remove placeholder text if present
        if url == "https://www.youtube.com/watch?v=...":
            url = ""
        
        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL")
            return
        
        if "youtube.com" not in url and "youtu.be" not in url:
            messagebox.showerror("Error", "Please enter a valid YouTube URL")
            return
        
        # Disable download button
        self.download_btn.config(state=tk.DISABLED, text="Downloading...")
        self.progress_bar.start()
        self.progress_var.set("Initializing download...")
        
        # Run download in separate thread
        thread = threading.Thread(target=self._download_thread, args=(url,))
        thread.daemon = True
        thread.start()
    
    def _download_thread(self, url):
        try:
            quality = self.quality_var.get()
            download_path = self.path_entry.get().strip()
            
            # Validate download path
            if not download_path:
                error_msg = "Please specify a download folder"
                self.root.after(0, lambda: self._download_complete(False, error_msg))
                return
            
            if not os.path.exists(download_path):
                try:
                    os.makedirs(download_path, exist_ok=True)
                except Exception as e:
                    error_msg = f"Cannot create download folder: {str(e)}"
                    self.root.after(0, lambda: self._download_complete(False, error_msg))
                    return
            
            # Progress hook for real-time updates
            def progress_hook(d):
                if d['status'] == 'downloading':
                    downloaded = d.get('downloaded_bytes', 0)
                    total = d.get('total_bytes') or d.get('total_bytes_estimate', 0)
                    if total and total > 0:
                        percent = (downloaded / total) * 100
                        speed = d.get('speed', 0)
                        if speed:
                            speed_mb = speed / (1024 * 1024)
                            self.root.after(0, lambda p=percent, s=speed_mb: self.progress_var.set(
                                f"Downloading... {p:.1f}% ({s:.2f} MB/s)"
                            ))
                        else:
                            self.root.after(0, lambda p=percent: self.progress_var.set(
                                f"Downloading... {p:.1f}%"
                            ))
                elif d['status'] == 'finished':
                    self.root.after(0, lambda: self.progress_var.set("Converting to MP3..."))
            
            # Configure yt-dlp options for MP3 - optimized for speed
            ydl_opts = {
                'format': 'bestaudio[ext=m4a]/bestaudio/best',  # Prefer m4a (faster, no conversion needed sometimes)
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': quality if quality != 'best' else '192',
                }],
                'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
                'quiet': True,  # Reduce output for faster processing
                'no_warnings': True,
                'noplaylist': True,  # Skip playlist processing
                'extract_flat': False,
                'writeinfojson': False,  # Skip metadata file creation
                'writethumbnail': False,  # Skip thumbnail download
                'writesubtitles': False,  # Skip subtitle download
                'writeautomaticsub': False,  # Skip auto subtitle download
                'ignoreerrors': False,
                'no_check_certificate': True,  # Skip SSL verification for speed (less secure but faster)
                'prefer_ffmpeg': True,  # Use ffmpeg for faster processing
                'progress_hooks': [progress_hook],  # Real-time progress updates
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Get video info (faster with minimal info)
                self.root.after(0, lambda: self.progress_var.set("Fetching video information..."))
                info = ydl.extract_info(url, download=False)
                title = info.get('title', 'Unknown')
                
                # Download with progress updates
                self.root.after(0, lambda: self.progress_var.set("Downloading and converting to MP3..."))
                
                # Use extract_info with download=True for faster processing
                ydl.download([url])
            
            # Success message
            self.root.after(0, lambda t=title: self._download_complete(True, t))
            
        except yt_dlp.utils.DownloadError as e:
            error_msg = str(e)
            if 'ffmpeg' in error_msg.lower() or 'ffprobe' in error_msg.lower():
                error_msg = (
                    "FFmpeg is required for MP3 conversion.\n\n"
                    "Please install FFmpeg:\n"
                    "1. Download from: https://ffmpeg.org/download.html\n"
                    "2. Or use: winget install ffmpeg\n"
                    "3. Or use: choco install ffmpeg\n\n"
                    "After installation, restart the application."
                )
            elif 'Private video' in error_msg or 'unavailable' in error_msg.lower():
                error_msg = "This video is unavailable or private. Please check the URL."
            elif 'Sign in' in error_msg or 'age-restricted' in error_msg.lower():
                error_msg = "This video is age-restricted or requires sign-in. Cannot download."
            self.root.after(0, lambda msg=error_msg: self._download_complete(False, msg))
        except Exception as e:
            error_msg = str(e)
            if 'ffmpeg' in error_msg.lower() or 'ffprobe' in error_msg.lower():
                error_msg = (
                    "FFmpeg is required for MP3 conversion.\n\n"
                    "Please install FFmpeg and add it to your system PATH."
                )
            self.root.after(0, lambda msg=error_msg: self._download_complete(False, msg))
    
    def _download_complete(self, success, message):
        self.progress_bar.stop()
        self.download_btn.config(state=tk.NORMAL, text="Download MP3")
        
        if success:
            self.progress_var.set(f"Successfully downloaded: {message}")
            messagebox.showinfo("Success", f"Music downloaded successfully!\n\n{message}")
            self.url_entry.delete(0, tk.END)
            self.url_entry.insert(0, "https://www.youtube.com/watch?v=...")
            self.url_entry.config(fg=self.colors['text_muted'])
        else:
            self.progress_var.set("Download failed")
            messagebox.showerror("Error", f"Download failed:\n\n{message}")


def main():
    root = tk.Tk()
    app = YouTubeMusicDownloader(root)
    root.mainloop()


if __name__ == "__main__":
    main()
