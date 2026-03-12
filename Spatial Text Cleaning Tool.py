import arcpy


def standardize_place_names(input_layer, eng_field, ar_field, output_field):
    """
    Create a standardized place name combining English and Arabic names.
    """

    with arcpy.da.UpdateCursor(
        input_layer,
        [eng_field, ar_field, output_field],
    ) as cursor:

        for eng, ar, out in cursor:

            eng_val = eng or ""
            ar_val = ar or ""

            if eng_val and ar_val:
                new_name = f"{eng_val} - {ar_val}"

            elif ar_val:
                new_name = ar_val

            else:
                new_name = eng_val

            cursor.updateRow((eng_val, ar_val, new_name))

    print("Place names standardized successfully")


def main():

    input_layer = r"path_to_layer"

    eng_field = "English_Name"
    ar_field = "Arabic_Name"
    output_field = "Primary_Place_Name"

    standardize_place_names(input_layer, eng_field, ar_field, output_field)


if __name__ == "__main__":
    main()
