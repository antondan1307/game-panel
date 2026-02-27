import tkinter as tk
from tkinter import ttk
import threading
import time
import math
from dataclasses import dataclass
from typing import List, Optional
import random

@dataclass
class Vector3:
    x: float
    y: float
    z: float

@dataclass
class Entity:
    name: str
    position: Vector3
    health: int
    team: str
    distance: float

class GamePanel:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Game Panel - Educational Demo")
        self.root.geometry("800x600")
        self.root.configure(bg="#1a1a2e")
        
        self.is_running = False
        self.demo_mode = True
        
        # Mock data
        self.my_team = "Blue"
        self.entities = self.generate_mock_entities()
        
        self.setup_ui()
        
    def generate_mock_entities(self) -> List[Entity]:
        """Generate mock entities for demo"""
        names = ["Enemy_A", "Enemy_B", "Enemy_C", "Teammate_1", "Teammate_2"]
        teams = ["Red", "Red", "Red", "Blue", "Blue"]
        entities = []
        
        for i, (name, team) in enumerate(zip(names, teams)):
            entities.append(Entity(
                name=name,
                position=Vector3(
                    x=random.randint(50, 300),
                    y=random.randint(50, 300),
                    z=random.randint(0, 50)
                ),
                health=random.randint(0, 100),
                team=team,
                distance=random.randint(10, 100)
            ))
        return entities
    
    def setup_ui(self):
        # Title
        title = tk.Label(self.root, text="🎮 GAME PANEL", 
                        font=("Arial", 24, "bold"), 
                        bg="#1a1a2e", fg="#00ff88")
        title.pack(pady=10)
        
        # Mode selector
        mode_frame = tk.Frame(self.root, bg="#1a1a2e")
        mode_frame.pack(pady=5)
        
        tk.Label(mode_frame, text="Mode:", bg="#1a1a2e", fg="white").pack(side=tk.LEFT)
        
        self.mode_var = tk.StringVar(value="demo")
        mode_combo = ttk.Combobox(mode_frame, textvariable=self.mode_var, 
                                  values=["demo", "real"], state="readonly", width=10)
        mode_combo.pack(side=tk.LEFT, padx=5)
        
        # Status
        self.status_label = tk.Label(self.root, text="● Demo Mode Active", 
                                     font=("Arial", 12), bg="#1a1a2e", fg="#ffaa00")
        self.status_label.pack(pady=5)
        
        # Main content - Tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill="both", padx=10, pady=10)
        
        # Tab 1: Dashboard
        self.create_dashboard_tab()
        
        # Tab 2: Entities
        self.create_entities_tab()
        
        # Tab 3: Aimbot
        self.create_aimbot_tab()
        
        # Tab 4: Settings
        self.create_settings_tab()
        
        # Control buttons
        btn_frame = tk.Frame(self.root, bg="#1a1a2e")
        btn_frame.pack(pady=10)
        
        self.start_btn = tk.Button(btn_frame, text="▶ Start", command=self.toggle_running,
                                   bg="#00ff88", fg="black", font=("Arial", 12, "bold"),
                                   width=10)
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_frame, text="🔄 Refresh", command=self.refresh_data,
                  bg="#4488ff", fg="white", font=("Arial", 10),
                  width=10).pack(side=tk.LEFT, padx=5)
        
    def create_dashboard_tab(self):
        frame = tk.Frame(self.notebook, bg="#16213e")
        self.notebook.add(frame, text="📊 Dashboard")
        
        # Stats
        stats_frame = tk.Frame(frame, bg="#16213e")
        stats_frame.pack(pady=20)
        
        self.enemies_label = tk.Label(stats_frame, text="Enemies: 0", 
                                      font=("Arial", 16), bg="#16213e", fg="red")
        self.enemies_label.grid(row=0, column=0, padx=20)
        
        self.teammates_label = tk.Label(stats_frame, text="Teammates: 0", 
                                        font=("Arial", 16), bg="#16213e", fg="#00aaff")
        self.teammates_label.grid(row=0, column=1, padx=20)
        
        self.fps_label = tk.Label(stats_frame, text="FPS: 0", 
                                  font=("Arial", 16), bg="#16213e", fg="#00ff88")
        self.fps_label.grid(row=0, column=2, padx=20)
        
        # Log
        log_frame = tk.Frame(frame, bg="#0f0f23")
        log_frame.pack(expand=True, fill="both", padx=20, pady=10)
        
        tk.Label(log_frame, text="Activity Log:", bg="#0f0f23", fg="white").pack(anchor="w")
        
        self.log_text = tk.Text(log_frame, height=15, bg="#0f0f23", fg="#00ff88", 
                                font=("Consolas", 10))
        self.log_text.pack(expand=True, fill="both")
        self.log("Panel initialized in DEMO mode")
        
    def create_entities_tab(self):
        frame = tk.Frame(self.notebook, bg="#16213e")
        self.notebook.add(frame, text="👥 Entities")
        
        # Treeview
        columns = ("Name", "Team", "Health", "Distance", "X", "Y", "Z")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings")
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=80)
        
        self.tree.pack(expand=True, fill="both", padx=10, pady=10)
        
    def create_aimbot_tab(self):
        frame = tk.Frame(self.notebook, bg="#16213e")
        self.notebook.add(frame, text="🎯 Aimbot")
        
        # Settings
        settings_frame = tk.LabelFrame(frame, text="Aimbot Settings", bg="#16213e", fg="white")
        settings_frame.pack(pady=10)
        
        # FOV
        tk.Label(settings_frame, text="FOV:", bg="#16213e", fg="white").grid(row=0, column=0, padx=5, pady=5)
        self.fov_var = tk.IntVar(value=45)
        tk.Entry(settings_frame, textvariable=self.fov_var, width=10).grid(row=0, column=1, padx=5)
        
        # Smoothing
        tk.Label(settings_frame, text="Smoothing:", bg="#16213e", fg="white").grid(row=1, column=0, padx=5, pady=5)
        self.smooth_var = tk.DoubleVar(value=0.15)
        tk.Entry(settings_frame, textvariable=self.smooth_var, width=10).grid(row=1, column=1, padx=5)
        
        # Target info
        self.target_label = tk.Label(frame, text="No target locked", 
                                     font=("Arial", 14), bg="#16213e", fg="gray")
        self.target_label.pack(pady=20)
        
    def create_settings_tab(self):
        frame = tk.Frame(self.notebook, bg="#16213e")
        self.notebook.add(frame, text="⚙️ Settings")
        
        tk.Label(frame, text="Game Process Name:", bg="#16213e", fg="white").pack(pady=5)
        self.process_name = tk.Entry(frame, width=30)
        self.process_name.insert(0, "FreeFire.exe")
        self.process_name.pack(pady=5)
        
        tk.Label(frame, text="(Demo mode - no real connection)", 
                 bg="#16213e", fg="#ffaa00").pack(pady=5)
        
    def log(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        
    def toggle_running(self):
        self.is_running = not self.is_running
        if self.is_running:
            self.start_btn.config(text="⏹ Stop", bg="#ff4444")
            self.log("Panel started")
            self.run_loop()
        else:
            self.start_btn.config(text="▶ Start", bg="#00ff88")
            self.log("Panel stopped")
            
    def refresh_data(self):
        self.entities = self.generate_mock_entities()
        self.update_entities()
        self.log("Data refreshed")
        
    def update_entities(self):
        # Update dashboard
        enemies = [e for e in self.entities if e.team != self.my_team and e.health > 0]
        teammates = [e for e in self.entities if e.team == self.my_team]
        
        self.enemies_label.config(text=f"Enemies: {len(enemies)}")
        self.teammates_label.config(text=f"Teammates: {len(teammates)}")
        
        # Update treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        for entity in self.entities:
            self.tree.insert("", tk.END, values=(
                entity.name,
                entity.team,
                entity.health,
                f"{entity.distance}m",
                f"{entity.position.x:.1f}",
                f"{entity.position.y:.1f}",
                f"{entity.position.z:.1f}"
            ))
            
        # Update aimbot target
        if enemies:
            target = enemies[0]
            self.target_label.config(text=f"🎯 Locked: {target.name} ({target.distance}m)", fg="#00ff88")
        else:
            self.target_label.config(text="No target", fg="gray")
            
    def run_loop(self):
        if not self.is_running:
            return
            
        self.update_entities()
        self.fps_label.config(text=f"FPS: {random.randint(50, 60)}")
        
        # Continue loop
        self.root.after(100, self.run_loop)

def main():
    root = tk.Tk()
    app = GamePanel(root)
    root.mainloop()

if __name__ == "__main__":
    main()
