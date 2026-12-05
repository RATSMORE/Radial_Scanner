with open("code_written_stl.stl","w") as file:
    example_facet = "facet normal 0 0 0\nouter loop\nvertex 1.000000 1.000000 1.000000\nvertex 1.000000 1.000000 -1.000000\nvertex -1.000000 1.000000 1.000000\nendloop\nendfacet\n"
    stl_file_buffer = "solid \n"
    for i in range(100):
        stl_file_buffer += example_facet
    stl_file_buffer += "endsolid"
    file.write(stl_file_buffer)