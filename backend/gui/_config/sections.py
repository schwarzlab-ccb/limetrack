# dictionary for splitting the model into sections
# keys: sections
# values: list of fields that belong to this section
#         make sure the values are equal to the models.py variable names
section_dict = {
    "recruiter": [
        "recruiting_site",
        "patient_identifier",
        "sex",
        "died",
        "sample_code",
        "entity",
        "note",
        "sampling_date",
        "tissue_type",
        "type_of_intervention",
        "localisation",
        "corresponding_organoid"],

    "pathology": [
        "tissue_quality",
        "tumor_cell_content",
        "percent_avital_cells",
        "comment_tumor_cell_content"],

    "ngs": [
        "ngs_received",
        "ngs_status",
        "ngs_analysis_type",
        "ngs_sequencing_started",
        "comment_ngs"
        ],

    "data": [
        "data_path",
        "data_alignment_reference"
        ],
}

# which data is patient specific and independent of sample data
# important for patient search in form view.
patient_data_fields = ["recruting_site", "patient_identifier", "sex", "died"]

# display section names in UI
verbose_section_names = {
    "recruiter": "Recruiter",
    "pathology": "Pathology",
    "ngs": "NGS",
    "data": "Data"
    }

# hide sections' fields instead of disabling
# them in the sample tracking form for unauthorized users
hidden_sections = []
