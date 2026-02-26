
def autofit_dress_to_body(dress, body, waist_height):
    dress.location.x = body.location.x
    dress.location.y = body.location.y
    waist_z = body.location.z + body.dimensions.z * 0.45
    dress.location.z = waist_z - waist_height

def autofit_dress_by_locator(dress, locator, waist_height, offset_z=0.0):
    dress.location.x = locator.location.x
    dress.location.y = locator.location.y
    dress.location.z = (locator.location.z + offset_z) - waist_height
