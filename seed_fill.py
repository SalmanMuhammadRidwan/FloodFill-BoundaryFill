import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import sys
import itertools

sys.setrecursionlimit(25000)

KOSONG = 0     # Putih 
BATAS = 1      # Hitam 
ISI = 2        # Biru 
RINTANGAN = 3  # Oranye 
BERCAK = 4     # Kuning 

COLOR_MAP = {
    KOSONG: [255, 255, 255],  
    BATAS: [30, 30, 30],      
    ISI: [30, 144, 255],      
    RINTANGAN: [255, 87, 34], 
    BERCAK: [255, 215, 0]     
}

CETAKAN_ARENA = [
    "1111111111111111111111111",
    "1000040000000000003000001",
    "1001111111111111111110001",
    "1010000000000000000001001", 
    "1010033000044000033001001",
    "1010300300400400300301001",
    "1010300300400400300301001",
    "1010033000044000033001001",
    "1010000000000000000001001",
    "1010000000111110000001001", 
    "1010044000100010004401001", 
    "1010400400100010040041001",
    "1010400400100010040041001", 
    "1010044000110110004401001", 
    "1010000000000000000001001",
    "1010000000000000000001001",
    "1010033000044000033001001",
    "1010300300400400300301001",
    "1010300300400400300301001",
    "1010033000044000033001001",
    "1010000000000000000001001", 
    "1001111111111111111110001", 
    "1000030000000000004000001",
    "1111111111111111111111111"
]
start_x, start_y = 12, 11 

def buat_kanvas(pola):
    h, w = len(pola), len(pola[0])
    grid = np.zeros((h, w), dtype=int)
    for y in range(h):
        for x in range(w):
            grid[y, x] = int(pola[y][x])
    return grid

def grid_ke_rgb(grid):
    img = np.zeros((grid.shape[0], grid.shape[1], 3), dtype=np.uint8)
    for y in range(grid.shape[0]):
        for x in range(grid.shape[1]):
            img[y, x] = COLOR_MAP[grid[y, x]]
    return img



def boundary_fill_4_track(x, y, fill_c, bound_c, grid, history):
    if x < 0 or x >= grid.shape[1] or y < 0 or y >= grid.shape[0]: return
    
    if grid[y, x] == bound_c or grid[y, x] == fill_c: 
        return
        
    grid[y, x] = fill_c
    history.append(grid.copy())
    
    boundary_fill_4_track(x + 1, y, fill_c, bound_c, grid, history) # Kanan
    boundary_fill_4_track(x, y + 1, fill_c, bound_c, grid, history) # Bawah
    boundary_fill_4_track(x - 1, y, fill_c, bound_c, grid, history) # Kiri
    boundary_fill_4_track(x, y - 1, fill_c, bound_c, grid, history) # Atas

def flood_fill_4_track(x, y, fill_c, target_c, grid, history):
    if x < 0 or x >= grid.shape[1] or y < 0 or y >= grid.shape[0]: return
    
    if grid[y, x] != target_c: 
        return
        
    grid[y, x] = fill_c
    history.append(grid.copy())
    
    flood_fill_4_track(x + 1, y, fill_c, target_c, grid, history) # Kanan
    flood_fill_4_track(x, y + 1, fill_c, target_c, grid, history) # Bawah
    flood_fill_4_track(x - 1, y, fill_c, target_c, grid, history) # Kiri
    flood_fill_4_track(x, y - 1, fill_c, target_c, grid, history) # Atas

def boundary_fill_8_track(x, y, fill_c, bound_c, grid, history):
    if x < 0 or x >= grid.shape[1] or y < 0 or y >= grid.shape[0]: return
    
    if grid[y, x] == bound_c or grid[y, x] == fill_c: 
        return
        
    grid[y, x] = fill_c
    history.append(grid.copy())
    
    boundary_fill_8_track(x + 1, y, fill_c, bound_c, grid, history) # Kanan
    boundary_fill_8_track(x, y + 1, fill_c, bound_c, grid, history) # Bawah
    boundary_fill_8_track(x - 1, y, fill_c, bound_c, grid, history) # Kiri
    boundary_fill_8_track(x, y - 1, fill_c, bound_c, grid, history) # Atas
    boundary_fill_8_track(x + 1, y + 1, fill_c, bound_c, grid, history) # Kanan Bawah
    boundary_fill_8_track(x - 1, y + 1, fill_c, bound_c, grid, history) # Kiri Bawah
    boundary_fill_8_track(x - 1, y - 1, fill_c, bound_c, grid, history) # Kiri Atas
    boundary_fill_8_track(x + 1, y - 1, fill_c, bound_c, grid, history) # Kanan Atas

def flood_fill_8_track(x, y, fill_c, target_c, grid, history):
    if x < 0 or x >= grid.shape[1] or y < 0 or y >= grid.shape[0]: return
    
    if grid[y, x] != target_c: 
        return
        
    grid[y, x] = fill_c
    history.append(grid.copy())
    
    flood_fill_8_track(x + 1, y, fill_c, target_c, grid, history)
    flood_fill_8_track(x, y + 1, fill_c, target_c, grid, history)
    flood_fill_8_track(x - 1, y, fill_c, target_c, grid, history)
    flood_fill_8_track(x, y - 1, fill_c, target_c, grid, history)
    flood_fill_8_track(x + 1, y + 1, fill_c, target_c, grid, history)
    flood_fill_8_track(x - 1, y + 1, fill_c, target_c, grid, history)
    flood_fill_8_track(x - 1, y - 1, fill_c, target_c, grid, history)
    flood_fill_8_track(x + 1, y - 1, fill_c, target_c, grid, history)


k_f4, k_f8 = buat_kanvas(CETAKAN_ARENA), buat_kanvas(CETAKAN_ARENA)
k_b4, k_b8 = buat_kanvas(CETAKAN_ARENA), buat_kanvas(CETAKAN_ARENA)

h_f4, h_f8 = [k_f4.copy()], [k_f8.copy()]
h_b4, h_b8 = [k_b4.copy()], [k_b8.copy()]

flood_fill_4_track(start_x, start_y, ISI, KOSONG, k_f4, h_f4) 
flood_fill_8_track(start_x, start_y, ISI, KOSONG, k_f8, h_f8)  
boundary_fill_4_track(start_x, start_y, ISI, BATAS, k_b4, h_b4) 
boundary_fill_8_track(start_x, start_y, ISI, BATAS, k_b8, h_b8)  

max_frames = max(len(h_f4), len(h_f8), len(h_b4), len(h_b8))


fig, axs = plt.subplots(2, 2, figsize=(12, 10))

titles = [
    ("Flood Fill (4-Arah)\nBerkelok menghindari objek & Terkurung", h_f4, axs[0,0]),
    ("Flood Fill (8-Arah)\nMenghindari objek & Bocor ke lorong!", h_f8, axs[0,1]),
    ("Boundary Fill (4-Arah)\nMelibas semua objek & Terkurung", h_b4, axs[1,0]),
    ("Boundary Fill (8-Arah)\nMelibas semua objek & Bocor ke lorong!", h_b8, axs[1,1])
]

ims = []
for title, hist, ax in titles:
    im = ax.imshow(grid_ke_rgb(hist[0]))
    ax.set_title(title, fontsize=11, pad=10)
    ax.axis('off')
    ims.append((im, hist))


SPEED_LEVELS = [0.1, 0.5, 1, 3, 10, 30] 
speed_idx = 3 
current_frame = 0
tick_accumulator = 0.0
is_paused = False

def update_title():
    status = "PAUSED" if is_paused else "PLAYING"
    speed_str = SPEED_LEVELS[speed_idx]
    fig.suptitle(f"Simulasi DFS Algoritma Fill\n[{status}]  |  Kecepatan: x{speed_str}\n(Spasi: Pause/Play  |  R: Restart  |  + / - : Atur Kecepatan)", 
                 fontsize=14, fontweight='bold')
    fig.canvas.draw_idle()

update_title()

def on_key(event):
    global current_frame, is_paused, speed_idx, tick_accumulator
    key = event.key.lower() if event.key else ''
    
    if key == 'r': # Restart
        current_frame = 0
        tick_accumulator = 0.0
    elif key == ' ': # Pause/Play
        is_paused = not is_paused
        update_title()
    elif key == '=' or key == '+': # Mempercepat
        speed_idx = min(len(SPEED_LEVELS) - 1, speed_idx + 1)
        update_title()
    elif key == '-' or key == '_': # Memperlambat
        speed_idx = max(0, speed_idx - 1)
        update_title()

fig.canvas.mpl_connect('key_press_event', on_key)

def update(frame_dummy):
    global current_frame, tick_accumulator, is_paused
    
    if not is_paused:
        tick_accumulator += SPEED_LEVELS[speed_idx]
        
        frames_to_advance = int(tick_accumulator)
        if frames_to_advance > 0:
            current_frame += frames_to_advance
            tick_accumulator -= frames_to_advance 

        if current_frame > max_frames + 40: 
            current_frame = 0
            tick_accumulator = 0.0
            
    for im, hist in ims:
        idx = min(current_frame, len(hist) - 1)
        im.set_data(grid_ke_rgb(hist[idx]))
        
    return [im for im, _ in ims]

ani = animation.FuncAnimation(fig, update, frames=itertools.count(), interval=20, blit=False)

plt.tight_layout()
plt.subplots_adjust(top=0.85) 
plt.show()