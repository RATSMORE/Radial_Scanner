extends Control

var imager_path : String = ""

@onready var name_input = $UI_Fullscreen/MarginContainer/Interactable_Image_Split/Interactables_and_Texts/Entire_Menu/Menu_Options/Output_Name/Name_Input
@onready var device_input = $UI_Fullscreen/MarginContainer/Interactable_Image_Split/Interactables_and_Texts/Entire_Menu/Menu_Options/Device_Selection/Device
@onready var z_res_input = $UI_Fullscreen/MarginContainer/Interactable_Image_Split/Interactables_and_Texts/Entire_Menu/Menu_Options/Z_options/Z_Res
@onready var theta_res_input = $UI_Fullscreen/MarginContainer/Interactable_Image_Split/Interactables_and_Texts/Entire_Menu/Menu_Options/Theta_options/Theta_Res

@onready var image = $UI_Fullscreen/MarginContainer/Interactable_Image_Split/Output_Image

var output_name : String = ""
var device : String = ""
var z_res  : String
var theta_res : String

# Called when the node enters the scene tree for the first time.
func _ready() -> void:
	# Setting the default values in case the user doesn't input something
	output_name = name_input.placeholder_text
	device = device_input.placeholder_text
	z_res = z_res_input.placeholder_text
	theta_res = theta_res_input.placeholder_text

func _on_scan_pressed() -> void:
	# paths are different between editor and executable versions, so this handles different paths
	if OS.has_feature("editor"):
		imager_path = ProjectSettings.globalize_path("res://").get_base_dir().get_base_dir().path_join("Radial_Scanner.py")
		print("Editor Mode: Imager path is " + imager_path)
	else: # TODO: Ensure this is proper naming for the executable version
		imager_path = OS.get_executable_path().get_base_dir().path_join("Radial_Scanner.py")
		print("Exported Mode: Imager path is " + imager_path)
	# call the python script to produce trimesh image and STL
	var imager_return_code = OS.execute("python", [imager_path, output_name, device, theta_res, z_res])
	print("Settings:\n\tOutput Name: " + output_name + ".stl\n\tCOM port " + device + "\n\tTheta Resolution: " + theta_res + "\n\tZ Resolution: " + z_res)
	
	
	if (imager_return_code == 2):
		image.texture = ImageTexture.create_from_image(Image.load_from_file(imager_path.get_base_dir().path_join(output_name + ".png"))) #TODO: set path_join to output_name + ".png"
		print("Successfully imported " + output_name + " geometry")
	else:
		print("Error: Imager return code = " + str(imager_return_code))


# Handlers for editing the menu inputs
func _on_name_input_text_changed(new_text: String) -> void:
	output_name = new_text

func _on_device_text_changed(new_text: String) -> void:
	device = new_text

func _on_theta_res_text_changed(new_text: String) -> void:
	theta_res = new_text

func _on_z_res_text_changed(new_text: String) -> void:
	z_res = new_text
