# Spatial-Text-Cleaning-Tool
A Python tool for cleaning and standardizing attribute data in GIS datasets.

## Features

- Standardize place names
- Combine English and Arabic names
- Prepare attributes for mapping and analysis

## Example Transformation

Input:


English_Name = Cairo Tower
Arabic_Name = برج القاهرة


Output:


Primary_Place_Name = Cairo Tower - برج القاهرة


## Requirements

- ArcGIS Pro
- Python
- ArcPy

## Usage

Update the input layer and field names:

```python
input_layer = r"path_to_layer"
eng_field = "English_Name"
ar_field = "Arabic_Name"
output_field = "Primary_Place_Name"
