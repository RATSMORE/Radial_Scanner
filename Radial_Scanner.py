import serial
import sys
import numpy as np
import matplotlib.pyplot as plt

import os
script_dir = os.path.dirname(os.path.abspath(__file__))

if (len(sys.argv) != 5): # The arguments passed to this script are Radial_Scanner.py, output_name, device, theta_res, z_res
    print("Error: Incorrect number of arguments passed")
    sys.exit(1)
else:
    plt.figure(figsize=(4, 4))
    ax = plt.axes(projection='3d')

    if (sys.argv[1] == "default"): # rather than connect to actual hardware, a cylinder will be generated through numpy. Meant for software demo only
        default_z_max = 1 # the pointcloud would be made for a cylinder that is 10 cm tall with a radius of 2 cm
        default_r_val = 2
        theta_values = np.linspace(0, 360, int(sys.argv[3]),endpoint=False)
        z_values = np.linspace(0, default_z_max, int(sys.argv[4]))

        for z_elevation in z_values:
            slice_vals = np.array((default_r_val * np.cos(np.deg2rad(theta_values)), default_r_val * np.sin(np.deg2rad(theta_values))))
            ax.scatter(slice_vals[0],slice_vals[1],z_elevation, c='b')

    image_dir = os.path.join(script_dir, f"{sys.argv[1]}.png")
    plt.savefig(image_dir)
    sys.exit(2)
sys.exit(3) # A catchall error code