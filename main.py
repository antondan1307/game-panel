import tkinter as tk
from tkinter import ttk
import threading
import time
import math
import random
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Vector3:
    x: float
    y: float
    z: float

@dataclass
class Entity:
    entity_id: int
    name: str
    position: Vector3
    health: int
    team: str
    distance: float
    is_aiming: bool = False

class GameHackingPanel:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 PRO GAME PANEL v2.0")
        self.root.geometry("900x700")
        self.root.configure(bg="#0d0d1a")
        
        self.is_running = False
        self.aimbot_enabled = False
        self.esp_enabled = False
        self.wallhack_enabled = False
        
        self.my_team = "Blue"
        self.entities = self.generate_mock_entities()
        self.target = None
        
        self.setup_styles()
        self.setup_ui()
        self.log("Panel initialized - DEMO MODE")
        
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure("TNotebook", background="#0d0d1a")
        style.configure("TNotebook.Tab", background="#1a1a2e", foreground="white", padding=[10, 5])
        style.map("TNotebook.Tab", background=[("selected", "#00ff88")])
        
    def generate_mock_entities(self) -> List[Entity]:
        names = ["Enemy_001", "Enemy_002", "Enemy_003", "Enemy_004", "Enemy_005",
                 "Teammate_1", "Teammate_2", "Teammate_3"]
        teams = ["Red"] * 5 + ["Blue"] * 3
        
        entities = []
        for i, (name, team) in enumerate(zip(names, teams)):
            entities.append(Entity(
                entity_id=i,
                name=name,
                position=Vector3(
                    x=random.randint(20, 350),
                    y=random.randint(20, 200),
                    z=random.randint(0, 30)
                ),
                health=random.randint(0, 100),
                team=team,
                distance=random.randint(5, 150),
                is_aiming=random.choice([True, False])
            ))
        return entities
    
    def setup_ui(self):
        # Header
        header = tk.Frame(self.root, bg="#00ff88", height=50)
        header.pack(fill=tk.X)
        
        tk.Label(header, text="🎮 PRO GAME PANEL v2.0", font=("Consolas", 18, "bold"),
                bg="#00ff88", fg="black").pack(pady=10)
        
        # Status bar
        self.status_bar = tk.Frame(self.root, bg="#1a1a2e", height=30)
        self.status_bar.pack(fill=tk.X)
        
        self.status_label = tk.Label(self.status_bar, text="● DEMO MODE", 
                                     font=("Consolas", 10), bg="#1a1a2e", fg="#ffaa00")
        self.status_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        self.fps_label = tk.Label(self.status_bar, text="FPS: 60", 
                                 font=("Consolas", 10), bg="#1a1a2e", fg="#00ff88")
        self.fps_label.pack(side=tk.RIGHT, padx=10, pady=5)
        
        # Main container
        main = tk.Frame(self.root, bg="#0d0d1a")
        main.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
        
        # Left panel - Controls
        left_panel = tk.Frame(main, bg="#0d0d1a", width=250)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        self.create_control_panel(left_panel)
        
        # Right panel - Tabs
        right_panel = tk.Frame(main, bg="#0d0d1a")
        right_panel.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)
        
        self.notebook = ttk.Notebook(right_panel)
        self.notebook.pack(expand=True, fill=tk.BOTH)
        
        self.create_dashboard_tab()
        self.create_entities_tab()
        self.create_aimbot_tab()
        self.create_memory_tab()
        
    def create_control_panel(self, parent):
        tk.Label(parent, text="CONTROLS", font=("Consolas", 14, "bold"),
                bg="#0d0d1a", fg="#00ff88").pack(pady=(0, 10))
        
        # Start/Stop
        self.start_btn = tk.Button(parent, text="▶ START PANEL", command=self.toggle_running,
                                   bg="#00ff88", fg="black", font=("Consolas", 12, "bold"),
                                   width=20, height=2)
        self.start_btn.pack(pady=5)
        
        # Toggles
        self.create_toggle_btn(parent, "🎯 AIMBOT", "aimbot_enabled", "#ff4444")
        self.create_toggle_btn(parent, "👁️ ESP", "esp_enabled", "#4488ff")
        self.create_toggle_btn(parent, "💀 WALLHACK", "wallhack_enabled", "#ff44ff")
        
        tk.Label(parent, text="SETTINGS", font=("Consolas", 12, "bold"),
                bg="#0d0d1a", fg="#ffffff").pack(pady=(20, 10))
        
        # Settings
        tk.Label(parent, text="FOV:", bg="#0d0d1a", fg="white").pack(anchor="w")
        self.fov_scale = tk.Scale(parent, from_=10, to=180, orient=tk.HORIZONTAL,
                                  bg="#0d0d1a", fg="white", highlightthickness=0)
        self.fov_scale.set(90)
        self.fov_scale.pack(fill=tk.X, padx=5)
        
        tk.Label(parent, text="Smoothing:", bg="#0d0d1a", fg="white").pack(anchor="w", pady=(10, 0))
        self.smooth_scale = tk.Scale(parent, from_=1, to=100, orient=tk.HORIZONTAL,
                                     bg="#0d0d1a", fg="white", highlightthickness=0)
        self.smooth_scale.set(15)
        self.smooth_scale.pack(fill=tk.X, padx=5)
        
    def create_toggle_btn(self, parent, text, var_name, color):
        btn = tk.Button(parent, text=f"⬜ {text}", 
                        command=lambda: self.toggle_feature(var_name, btn),
                        bg="#2a2a3e", fg="white", font=("Consolas", 11),
                        width=20, height=1)
        btn.pack(pady=3)
        setattr(self, f"{var_name}_btn", btn)
        
    def toggle_feature(self, var_name, btn):
        current = getattr(self, var_name)
        setattr(self, var_name, not current)
        
        if not current:
            btn.config(text=f"✅ {btn.cget('text')[2:]}", bg="#00ff88", fg="black")
        else:
            btn.config(text=f"⬜ {btn.cget('text')[2:]}", bg="#2a2a3e", fg="white")
            
        self.log(f"{var_name}: {'ON' if not current else 'OFF'}")
        
    def create_dashboard_tab(self):
        frame = tk.Frame(self.notebook, bg="#0d0d1a")
        self.notebook.add(frame, text="📊 DASHBOARD")
        
        # Stats grid
        stats_container = tk.Frame(frame, bg="#0d0d1a")
        stats_container.pack(pady=20)
        
        self.stats = {}
        stats_data = [
            ("enemies", "Enemies", "red"),
            ("teammates", "Teammates", "#00aaff"),
            ("weapons", "Weapons", "#ffaa00"),
            ("grenades", "Grenades", "#44ff44")
        ]
        
        for i, (key, label, color) in enumerate(stats_data):
            f = tk.Frame(stats_container, bg="#1a1a2e", bd=1, relief=tk.SOLID)
            f.grid(row=i//2, column=i%2, padx=10, pady=10, sticky="nsew")
            
            tk.Label(f, text=label, font=("Consolas", 10), bg="#1a1a2e", fg="gray").pack(pady=(10, 0))
            lbl = tk.Label(f, text="0", font=("Consolas", 24, "bold"), bg="#1a1a2e", fg=color)
            lbl.pack(pady=5)
            self.stats[key] = lbl
        
        # Console
        console_frame = tk.Frame(frame, bg="#0a0a15")
        console_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=10)
        
        tk.Label(console_frame, text="📟 CONSOLE", bg="#0a0a15", fg="#00ff88", 
                font=("Consolas", 10)).pack(anchor="w")
        
        self.console = tk.Text(console_frame, height=12, bg="#0a0a15", fg="#00ff88",
                              font=("Consolas", 9), state=tk.DISABLED)
        self.console.pack(expand=True, fill=tk.BOTH)
        
    def create_entities_tab(self):
        frame = tk.Frame(self.notebook, bg="#0d0d1a")
        self.notebook.add(frame, text="👥 ENTITIES")
        
        columns = ("ID", "Name", "Team", "Health", "Distance", "X", "Y", "Z", "Status")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings", style="Treeview")
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=70)
        
        self.tree.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
        
    def create_aimbot_tab(self):
        frame = tk.Frame(self.notebook, bg="#0d0d1a")
        self.notebook.add(frame, text="🎯 AIMBOT")
        
        # Target display
        target_frame = tk.LabelFrame(frame, text="TARGET LOCK", bg="#0d0d1a", fg="#00ff88",
                                     font=("Consolas", 12, "bold"))
        target_frame.pack(pady=20, padx=20, fill=tk.X)
        
        self.target_name = tk.Label(target_frame, text="NO TARGET", 
                                   font=("Consolas", 24, "bold"), bg="#0d0d1a", fg="gray")
        self.target_name.pack(pady=20)
        
        # Target info
        info_frame = tk.Frame(target_frame, bg="#0d0d1a")
        info_frame.pack(pady=10)
        
        self.target_distance = tk.Label(info_frame, text="Distance: --", 
                                        font=("Consolas", 12), bg="#0d0d1a", fg="white")
        self.target_distance.pack()
        
        self.target_angle = tk.Label(info_frame, text="Angle: --", 
                                     font=("Consolas", 12), bg="#0d0d1a", fg="white")
        self.target_angle.pack()
        
        # Aimbot visualization
        vis_frame = tk.LabelFrame(frame, text="AIM VISUALIZATION", bg="#0d0d1a", fg="#00ff88")
        vis_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=10)
        
        self.aim_canvas = tk.Canvas(vis_frame, bg="#0a0a15", highlightthickness=0)
        self.aim_canvas.pack(expand=True, fill=tk.BOTH, padx=5, pady=5)
        
    def create_memory_tab(self):
        frame = tk.Frame(self.notebook, bg="#0d0d1a")
        self.notebook.add(frame, text="💾 MEMORY")
        
        # Process info
        proc_frame = tk.LabelFrame(frame, text="PROCESS INFO", bg="#0d0d1a", fg="#00ff88")
        proc_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(proc_frame, text="Process: FreeFire.exe", bg="#0d0d1a", fg="white").pack(anchor="w", padx=10, pady=5)
        tk.Label(proc_frame, text="PID: 00000", bg="#0d0d1a", fg="gray").pack(anchor="w", padx=10, pady=2)
        tk.Label(proc_frame, text="Status: DEMO MODE", bg="#0d0d1a", fg="#ffaa00").pack(anchor="w", padx=10, pady=2)
        
        # Memory offsets (fake)
        offset_frame = tk.LabelFrame(frame, text="COMMON OFFSETS (DEMO)", bg="#0d0d1a", fg="#00ff88")
        offset_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        offsets = [
            ("LocalPlayer", "0x01A2B3C4"),
            ("EntityList", "0x02B3C4D5"),
            ("ViewMatrix", "0x03C4D5E6"),
            ("Health", "0x04D5E6F7"),
            ("Position", "0x05E6F7A8"),
        ]
        
        for name, addr in offsets:
            tk.Label(offset_frame, text=f"{name:15} | {addr}", bg="#0d0d1a", fg="#44ff44",
                    font=("Consolas", 10)).pack(anchor="w", padx=20, pady=2)
            
    def log(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.console.config(state=tk.NORMAL)
        self.console.insert(tk.END, f"[{timestamp}] {message}\n")
        self.console.see(tk.END)
        self.console.config(state=tk.DISABLED)
        
    def toggle_running(self):
        self.is_running = not self.is_running
        if self.is_running:
            self.start_btn.config(text="⏹ STOP PANEL", bg="#ff4444", fg="white")
            self.status_label.config(text="● ACTIVE", fg="#00ff88")
            self.log("Panel started")
            self.run_loop()
        else:
            self.start_btn.config(text="▶ START PANEL", bg="#00ff88", fg="black")
            self.status_label.config(text="● DEMO MODE", fg="#ffaa00")
            self.log("Panel stopped")
            
    def refresh_data(self):
        self.entities = self.generate_mock_entities()
        
    def update_all(self):
        # Update entities
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        enemies = [e for e in self.entities if e.team != self.my_team and e.health > 0]
        teammates = [e for e in self.entities if e.team == self.my_team]
        
        self.stats["enemies"].config(text=str(len(enemies)))
        self.stats["teammates"].config(text=str(len(teammates)))
        
        for entity in self.entities:
            status = "AIMING" if entity.is_aiming else "NORMAL"
            self.tree.insert("", tk.END, values=(
                entity.entity_id,
                entity.name,
                entity.team,
                entity.health,
                f"{entity.distance}m",
                f"{entity.position.x:.1f}",
                f"{entity.position.y:.1f}",
                f"{entity.position.z:.1f}",
                status
            ))
            
        # Update aimbot
        if enemies and self.aimbot_enabled:
            target = min(enemies, key=lambda e: e.distance)
            self.target = target
            self.target_name.config(text=f"🎯 {target.name}", fg="#00ff88")
            self.target_distance.config(text=f"Distance: {target.distance}m")
            angle = random.randint(0, 45)
            self.target_angle.config(text=f"Angle: {angle}°")
            self.draw_aim_crosshair()
        else:
            self.target = None
            self.target_name.config(text="NO TARGET", fg="gray")
            self.target_distance.config(text="Distance: --")
            self.target_angle.config(text="Angle: --")
            
        # FPS
        self.fps_label.config(text=f"FPS: {random.randint(55, 65)}")
        
    def draw_aim_crosshair(self):
        self.aim_canvas.delete("all")
        w, h = 300, 300
        cx, cy = w//2, h//2
        
        # FOV circle
        fov = self.fov_scale.get()
        radius = int(fov * 1.5)
        self.aim_canvas.create_oval(cx-radius, cy-radius, cx+radius, cy+radius,
                                    outline="#00ff88", width=2)
        
        # Crosshair
        self.aim_canvas.create_line(cx-20, cy, cx+20, cy, fill="#00ff88", width=2)
        self.aim_canvas.create_line(cx, cy-20, cx, cy+20, fill="#00ff88", width=2)
        
        # Target dot
        if self.target:
            tx = cx + random.randint(-30, 30)
            ty = cy + random.randint(-30, 30)
            self.aim_canvas.create_oval(tx-5, ty-5, tx+5, ty+5, fill="red")
            
    def run_loop(self):
        if not self.is_running:
            return
        self.update_all()
        self.root.after(50, self.run_loop)

def main():
    root = tk.Tk()
    app = GameHackingPanel(root)
    root.mainloop()

if __name__ == "__main__":
    main()
