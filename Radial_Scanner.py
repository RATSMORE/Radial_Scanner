import serial
import sys
import numpy as np
import matplotlib.pyplot as plt

import os
script_dir = os.path.dirname(os.path.abspath(__file__)) # gets the location of this script on the computer, independent of godot calling it and changing location

if (len(sys.argv) != 5): # The arguments passed to this script are Radial_Scanner.py, output_name, device, theta_res, z_res
    print("Error: Incorrect number of arguments passed")
    sys.exit(1)
else:
    plt.figure(figsize=(4, 4)) # dimensions of the output image in inches
    ax = plt.axes(projection='3d') # creating a new axes with a 3d projection
    
    theta_values = np.linspace(0, 360, int(sys.argv[3]),endpoint=False) # evenly distributed angle values based on theta resolution
    stl_file_buffer = "solid \n"

    pointcloud_data = []
    
    if (sys.argv[1] == "default"): #"default" mode for software demo only. generates points instead of needing to connect to hardware

        default_z_max = 1 # the pointcloud would be made for a cylinder that is 1 cm tall with a radius of 2 cm
        default_r_val = 1

        z_values = np.linspace(0, default_z_max, int(sys.argv[4])) # in this case te z values are preset for the generated shape

                
        for z_elevation in z_values:
            #slice vals will be a 2 row by len(theta_values) column matrix
            slice_vals = np.array((default_r_val * np.cos(np.deg2rad(theta_values)), default_r_val * np.sin(np.deg2rad(theta_values))))
            
            #ax.scatter(slice_vals[0],slice_vals[1],z_elevation, c='b')
            
            pointcloud_data.append(slice_vals)

        pointcloud = np.stack(pointcloud_data)
        #print(pointcloud)
        print(f"The size of the pointcloud is {pointcloud.shape}")


    for current_z_index in range(len(z_values) - 1): #creating the outer faces of the mesh
        for current_theta_index in range(len(theta_values)):
            # we only need 4 points at a given time to create the side walls. Need the coordinates from two points (bottom left and top right)
            point_one = np.array((pointcloud[current_z_index + 1][0][current_theta_index % len(theta_values)], pointcloud[current_z_index + 1][1][current_theta_index % len(theta_values)], z_values[current_z_index + 1]))
            point_two = np.array((pointcloud[current_z_index][0][(current_theta_index + 1) % len(theta_values)], pointcloud[current_z_index][1][(current_theta_index + 1) % len(theta_values)], z_values[current_z_index]))

            # constructing bottom face
            ax.plot_trisurf([point_one[0], point_two[0], 0], [point_one[1], point_two[1], 0], [0,0,0], triangles=[[0,1,2]], color='m', shade=False, linewidth=0.5, edgecolor='w')
            stl_file_buffer += f"facet normal 0 0 0\nouter loop\nvertex {point_two[0]:.6f} {point_two[1]:.6f} 0.000000\nvertex {point_one[0]:.6f} {point_one[1]:.6f} 0.000000\nvertex 0.000000 0.000000 0.000000\nendloop\nendfacet\n"
            
            # constructing side walls
            ax.plot_trisurf([point_one[0], point_one[0], point_two[0]], [point_one[1], point_one[1], point_two[1]], [z_values[current_z_index+1], z_values[current_z_index], z_values[current_z_index]], triangles=[[0,1,2]], color='m', shade=False, linewidth=0.5, edgecolor='w')
            stl_file_buffer += f"facet normal 0 0 0\nouter loop\nvertex {point_one[0]:.6f} {point_one[1]:.6f} {point_one[2]:.6f}\nvertex {point_one[0]:.6f} {point_one[1]:.6f} {point_two[2]:.6f}\nvertex {point_two[0]:.6f} {point_two[1]:.6f} {point_two[2]:.6f}\nendloop\nendfacet\n"
            ax.plot_trisurf([point_one[0], point_two[0], point_two[0]], [point_one[1], point_two[1], point_two[1]], [point_one[2], point_one[2], point_two[2]], triangles=[[0,1,2]], color='m', shade=False, linewidth=0.5, edgecolor='w')
            stl_file_buffer += f"facet normal 0 0 0\nouter loop\nvertex {point_one[0]:.6f} {point_one[1]:.6f} {point_one[2]:.6f}\nvertex {point_two[0]:.6f} {point_two[1]:.6f} {point_two[2]:.6f}\nvertex {point_two[0]:.6f} {point_two[1]:.6f} {point_one[2]:.6f}\nendloop\nendfacet\n"

            # constructing top face (the order of this did matter since the graph tries to show the most recent one in front, so there would be clipping otherwise)
            ax.plot_trisurf([point_one[0], point_two[0], 0], [point_one[1], point_two[1], 0], [default_z_max, default_z_max, default_z_max], triangles=[[0,1,2]], color='m', shade=False, linewidth=0.5, edgecolor='w')
            stl_file_buffer += f"facet normal 0 0 0\nouter loop\nvertex {point_one[0]:.6f} {point_one[1]:.6f} {default_z_max:.6f}\nvertex {point_two[0]:.6f} {point_two[1]:.6f} {default_z_max:.6f}\nvertex 0.000000 0.000000 {default_z_max:.6f}\nendloop\nendfacet\n"
    with open(sys.argv[1] + ".stl", "w") as output_stl_file:
        stl_file_buffer += "endsolid"
        output_stl_file.write(stl_file_buffer)
        output_stl_file.close()



    image_dir = os.path.join(script_dir, f"{sys.argv[1]}.png") # stores the image in the same directory as the script. Might make a dedicated image folder later
    plt.savefig(image_dir)
    
    #if __name__ == "__main__": # Would only occur if this script is being run independently and without the UI
    #    plt.show()
    sys.exit(2)


