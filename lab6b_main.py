import cellular_grid

# --- SIMULATION PARAMETERS ---
R_CELL = 3.0    # km
GAMMA = 4.0     # Path loss exponent
CLUSTER_I = 2
CLUSTER_J = 1   # Implies N = 7

def main():
    # --- TASK 1: VALIDATION ---
    print("--- Frequency Grid Validation (u, v) -> Frequency ID ---")
    # Print a small grid (u=-2 to 2, v=-2 to 2) to verify your assignment logic
    for u in range(-2, 3):
        row_str = ""
        for v in range(-2, 3):
            fid = cellular_grid.get_frequency_id(u, v, CLUSTER_I, CLUSTER_J)
            row_str += f"({u},{v}):{fid}\t"
        print(row_str)
    print("-" * 40)

    # --- TASK 2: WORST CASE INTERFERENCE CALCULATION ---
    
    # 1. Define MS location (Worst case: Cell Edge)
    # MS is at Cartesian (R, 0) relative to the serving BS at (0,0).
    ms_x = R_CELL
    ms_y = 0.0
    
    # 2. Calculate Signal Power (C)
    # Distance from Serving BS (0,0) to MS is simply R_CELL
    c_watts = cellular_grid.calculate_power_watts(R_CELL, GAMMA)
    print(f"Signal Power (C): {c_watts:.2e} Watts")

    # 3. Find Interferers and Calculate Interference (I)
    i_watts_list = []
    print("\nSearching for Interferers (First Tier)...")
    
    # Search a range of u, v to find the 6 nearest co-channel cells
    # Serving cell has frequency ID 0 (at u=0, v=0).
    # We need to find other cells with ID 0.
    
    interferers = []  # collect (distance, I_k, u, v, bs_x, bs_y)
    for u in range(-5, 6):
        for v in range(-5, 6):
            # Skip the serving cell itself
            if u == 0 and v == 0:
                continue

            fid = cellular_grid.get_frequency_id(u, v, CLUSTER_I, CLUSTER_J)
            if fid == 0:
                # This is an interferer!
                bs_x, bs_y = cellular_grid.get_xy_for_cell(u, v, R_CELL)

                d_k = cellular_grid.get_distance(bs_x, bs_y, ms_x, ms_y)

                i_k = cellular_grid.calculate_power_watts(d_k, GAMMA)

                interferers.append((d_k, i_k, u, v, bs_x, bs_y))
    
    # select 6 nearest interferers
    interferers.sort(key=lambda x: x[0])
    first_tier = interferers[:6]
    for d_k, i_k, u, v, bs_x, bs_y in first_tier:
        i_watts_list.append(i_k)
        print(f"Interferer at (u={u}, v={v}) -> BS({bs_x:.2f}, {bs_y:.2f}), d={d_k:.2f} km, I_k={i_k:.2e} W")

    # 4. Calculate and Print Final C/I
    if len(i_watts_list) > 0:
        ci_db = cellular_grid.calculate_CI_ratio_db(c_watts, i_watts_list)
        print("-" * 40)
        print(f"Total Interference Power (I): {sum(i_watts_list):.2e} Watts")
        print(f"Final C/I Ratio: {ci_db:.2f} dB")
    else:
        print("Error: No interferers found. Check your frequency ID logic.")

if __name__ == "__main__":
    main()