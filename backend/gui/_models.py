from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from .config.sections import verbose_section_names
from .utils import validators
from .config.model_choices import (LOCALISATION_CHOICE, SITE_CHOICES,
                                   SEX_CHOICES,
                                   TISSUE_TYPES, INTERVENTION_TYPES,
                                   CORRESPONDING_ORGANOID_CHOICES,
                                   GRADING,
                                   NGS_STATUS_CHOICES,
                                   SCLAB_SEQUENCING_TYPES,
                                   SCLAB_STATUS_CHOICES,
                                   LB_ANALYTE_TYPES,
                                   LB_STATUS_CHOICES,
                                   SPATIAL_METHOD,
                                   SPATIAL_STATUS,
                                   LB_SEQUENCING_STATUS_CHOICES,
                                   YES_NO_CHOICES,
                                   ENTITIES,
                                   NGS_ANALYSIS_TYPES)

CHARFIELD_MAXLEN = 200

# must be name of the python variable
SAMPLE_CODE_NAME = "sample_code"
PATIENT_IDENTIFIER_NAME = "patient_identifier"


class HistopathologicalSample(models.Model):
    """
    --- IMPORTANT INSTRUCTIONS ---
    When adding fields to the model or
    especially creating a whole new model or multiple models,
    remember to make changes to the dependent code & config accordingly.

    Meaning:
    1) Make sure SAMPLE_CODE_NAME and PATIENT_IDENTIFIER_NAME contain the
    name of your sample code and patient identifier variable.
    2) Adapt example_sample.py, model_choices.py, sample_table_interface.py
    & sections.py in backend/gui/config/
    3)

    --- APPLY YOUR OWN MODEL ---
    If you intend to use your own model and create a new class
    with a new name, note that LiMeTrack's code is build on this
    single django data model.
    Choosing a name different from HistopathologicalSample will result in
    having to make changes everywhere the model explicitly occurs
    in the project.
    """

    class Meta:
        """
        These permissions regulate which 'sections' of the model
        a user or a user group has access to
        naming constraints:
        official group/section name + _fields e.g. recruiter_fields
        """

        permissions = [
            (f"{name}_fields",
             f"{verbose_name} fields permission")
            for name, verbose_name in verbose_section_names.items()]

    # Section: Recruiter - 12 fields ###

    recruiting_site = models.CharField(
        max_length=CHARFIELD_MAXLEN, choices=SITE_CHOICES,
        verbose_name="Recruiting Site")

    patient_identifier = models.CharField(
        max_length=5,
        validators=[validators.validate_patient_identifier],
        verbose_name="Patient Identifier")

    sex = models.CharField(max_length=CHARFIELD_MAXLEN, choices=SEX_CHOICES,
                           verbose_name="Sex")

    died = models.DateField(null=True, blank=True, verbose_name="Died",
                            validators=[validators.check_date])

    sample_code = models.CharField(
        max_length=CHARFIELD_MAXLEN,
        validators=[validators.check_custom_sample_code],
        verbose_name="Sample Code")

    entity = models.CharField(
        max_length=CHARFIELD_MAXLEN,
        choices=ENTITIES,
        verbose_name="Entity"
    )

    note = models.TextField(
        max_length=350,
        verbose_name="Note", blank=True,
        null=True,
        validators=[validators.no_commas_allowed])

    sampling_date = models.DateField(verbose_name="Sampling Date",
                                     validators=[validators.check_date])
    tissue_type = models.CharField(
        max_length=CHARFIELD_MAXLEN,
        choices=TISSUE_TYPES,
        verbose_name="Tissue Type")

    type_of_intervention = models.CharField(
        max_length=CHARFIELD_MAXLEN, choices=INTERVENTION_TYPES,
        verbose_name="Type of Intervention")

    localisation = models.CharField(
        max_length=CHARFIELD_MAXLEN, choices=LOCALISATION_CHOICE,
        verbose_name="Localisation")

    corresponding_organoid = models.BooleanField(
        verbose_name="Corresponding Organoid",
        choices=YES_NO_CHOICES)

    # Section: Pathology ###

    tissue_quality = models.IntegerField(
        blank=True, null=True,
        validators=[MinValueValidator(1, "Value between 1 and 5"),
                    MaxValueValidator(5, "Value between 1 and 5")],
        verbose_name="Tissue Quality"
        )

    tumor_cell_content = models.IntegerField(
        blank=True, null=True,
        validators=[MinValueValidator(0,
                                      "Percentage value between 0 and 100"),
                    MaxValueValidator(100,
                                      "Percentage value between 0 and 100")],
        verbose_name="Tumor Cell Content [%]")

    percent_avital_cells = models.IntegerField(
        blank=True, null=True,
        validators=[MinValueValidator(0,
                                      "Percentage value between 0 and 100"),
                    MaxValueValidator(100,
                                      "Percentage value between 0 and 100")],
        verbose_name="Avital Cells [%]")

    comment_tumor_cell_content = models.TextField(
        blank=True, null=True,
        verbose_name="Comment Tumor Cell Content",
        validators=[validators.no_commas_allowed])

    # Section: NGS ###
    ngs_received = models.DateField(
        null=True, blank=True,
        validators=[validators.check_date],
        verbose_name="NGS Date Received")

    ngs_status = models.CharField(
        max_length=CHARFIELD_MAXLEN,
        blank=True, null=True,
        choices=NGS_STATUS_CHOICES,
        verbose_name="NGS Status")

    ngs_analysis_type = models.CharField(
        max_length=CHARFIELD_MAXLEN,
        blank=True, null=True,
        choices=NGS_ANALYSIS_TYPES,
        verbose_name="NGS Analysis Type")

    ngs_sequencing_started = models.DateField(
        null=True, blank=True,
        validators=[validators.check_date],
        verbose_name="NGS Sequencing Started")

    comment_ngs = models.TextField(
        blank=True, null=True,
        verbose_name="Comment NGS",
        validators=[validators.no_commas_allowed])

    # Section: Data ###
    data_path = models.CharField(
        blank=True,
        null=True,
        verbose_name="Data Path")

    data_alignment_reference = models.CharField(
        blank=True,
        null=True,
        verbose_name="Data Alignment Reference")

    # Timestamp ###

    created = models.DateTimeField(null=True, blank=True, auto_now_add=True,
                                   verbose_name="Created at")
