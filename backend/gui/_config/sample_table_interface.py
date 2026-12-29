# dont show these fields in the sample table
exclude_from_ui = ["id", "created"]


# Here you can see some examples of what could make sense
# for expanding the sample table column filtering

# Lists of model fields for the column filters that are not filtering model
# sections but custom views of the table.
# these are just examples of specific possible filters

column_filters_no_group = {}
# EXAMPLE:
# column_filters_no_group = {
#     "dates_only": ["died",
#                    "sampling_date",
#                    "ngs_received", "ngs_sequencing_started"],

#     "notes": ["note", "comment_tumor_cell_content",
#               "comment_ngs"],
# }

# display names for custom column filters
column_filters_verbose_names = {}
# EXAMPLE:
# column_filters_verbose_names = {
#     "dates_only": "Dates Only",
#     "notes": "Notes",
# }


# Custom group filters
# If groups want to have fields displayed in the table,
# that don't belong to this group these fields can be added here.
group_filter_extra_fields = {}
# EXAMPLE:
# group_filter_extra_fields = {
#     "data": ["localisation"]
# }
