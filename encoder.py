import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd

def generate_gray_code(n):
    """Generates a list of gray codes (integer values) for n bits."""
    return [i ^ (i >> 1) for i in range(2**n)]

def generate_encoder_table(num_tracks=8):
    """Generates encoder data table with decimal, angle range, binary, and gray code."""
    num_sectors = 2**num_tracks
    resolution = 360.0 / num_sectors
    
    data = []
    for i in range(num_sectors):
        start_angle = i * resolution
        end_angle = (i + 1) * resolution
        angle_str = f"{start_angle:.2f}-{end_angle:.2f}"
        binary_str = format(i, f'0{num_tracks}b')
        gray_val = (i >> 1) ^ i
        gray_str = format(gray_val, f'0{num_tracks}b')
        
        data.append({
            "Decimal": i,
            "Rotation Range (deg)": angle_str,
            "Natural Binary": binary_str,
            "Gray Code": gray_str
        })
    
    return pd.DataFrame(data)

def draw_styled_encoder(num_tracks=8):
    """Draws an absolute encoder disk with separated tracks, radial lines, and bit labels."""
    num_sectors = 2**num_tracks
    sector_angle = 360.0 / num_sectors
    
    inner_radius_start = 3
    track_width = 1.0
    gap_width = 0.15
    
    max_radius = inner_radius_start + (num_tracks * (track_width + gap_width))
    
    fig, ax = plt.subplots(figsize=(12, 12))
    ax.set_aspect('equal')
    ax.axis('off')
    
    gray_codes = generate_gray_code(num_tracks)
    
    print(f"Drawing {num_tracks} Tracks ({num_sectors} Sectors)... This may take a moment.")

    for t in range(num_tracks):
        bit_index = num_tracks - 1 - t
        
        r_inner = inner_radius_start + t * (track_width + gap_width)
        r_outer = r_inner + track_width
        
        circle_in = plt.Circle((0, 0), r_inner, fill=False, color='black', linewidth=0.5)
        circle_out = plt.Circle((0, 0), r_outer, fill=False, color='black', linewidth=0.5)
        ax.add_artist(circle_in)
        ax.add_artist(circle_out)
        
        for i, code in enumerate(gray_codes):
            is_black = (code >> bit_index) & 1
            
            theta1 = 90 - (i * sector_angle)
            theta2 = 90 - ((i + 1) * sector_angle)
            
            if is_black:
                wedge = patches.Wedge(
                    (0, 0), r_outer, theta2, theta1, width=track_width,
                    facecolor='black', edgecolor='none'
                )
                ax.add_patch(wedge)

        label_r = (r_inner + r_outer) / 2
        label_text = f"$B_{{{bit_index}}}$"
        
        ax.text(0, label_r, label_text, ha='center', va='center', fontsize=10, fontweight='bold',
                bbox=dict(facecolor='white', edgecolor='none', pad=1))

    if num_sectors <= 64:
        step = 1
    elif num_sectors <= 256:
        step = 8
    else:
        step = 16

    for i in range(0, num_sectors, step):
        angle_rad = np.deg2rad(90 - (i * sector_angle))
        
        x1 = inner_radius_start * np.cos(angle_rad)
        y1 = inner_radius_start * np.sin(angle_rad)
        x2 = max_radius * np.cos(angle_rad)
        y2 = max_radius * np.sin(angle_rad)
        
        ax.plot([x1, x2], [y1, y2], color='black', linestyle=':', linewidth=0.5, alpha=0.5)

    limit = max_radius + 1
    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)
    
    plt.title(f"{num_tracks}-Bit Gray Code Absolute Encoder\n({num_sectors} Sectors)", fontsize=14, y=1.02)
    
    filename = f"{num_tracks}tracks.png"
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"Success! Image saved as '{filename}'")

if __name__ == "__main__":
    num_tracks = 8
    
    df = generate_encoder_table(num_tracks)
    excel_filename = f"encoder_table_{num_tracks}bit.xlsx"
    df.to_excel(excel_filename, index=False, engine='openpyxl')
    print(f"Success! Table saved as '{excel_filename}'")
    
    draw_styled_encoder(num_tracks=num_tracks)