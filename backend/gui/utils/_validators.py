"""
Define your own validators here.

If you need a custom validator for your sample code use
check_custom_sample_code.
Don't change its name.

"""

from django.core.exceptions import ValidationError
import re
from ..config.general import PROJECT_NAME
from datetime import datetime


SAMPLE_CODE_REGEX = \
    "^S3[MCP]-[a-zA-Z0-9]{5}-\\d+-[BTMXLNCFR]\\d+-[SVFPYOC]-[DRCWYTMLGHN]\\d+$"


def check_custom_sample_code(string):
    if not re.search(SAMPLE_CODE_REGEX, string):
        raise ValidationError(f"No valid {PROJECT_NAME} Sample Code")


def check_custom_sample_code_alternative(string):
    regex = "^S3[MCP]-[a-zA-Z0-9]{5}-\\d+-[BTMXLNCFR]\\d+-[SVFPYOC]-[N]$"
    if not re.search(regex, string):
        raise ValidationError(f"No valid {PROJECT_NAME} Sample Code")


def validate_patient_identifier(value):
    if len(value) < 5:
        raise ValidationError("Lenght has to be exactly 5 characters")
    validate_alphanumeric(value)
    validate_uppercase(value)


def sclab_pool_validator(pools: str):
    regex = r"^[1-9][0-9]{0,2}(\+[1-9][0-9]{0,2})*$"
    if not re.search(regex, pools):
        raise ValidationError(
            "ScLab Pool(s) input format: "
            "Integer number between 1-200 or multiple such numbers "
            "separated by '+' (12+44+...)")


def validate_alphanumeric(value):
    char: str
    for char in value:
        if not char.isalnum():
            raise ValidationError("Only letters and numbers allowed")


def validate_uppercase(value):
    char: str
    for char in value:
        if char.isalpha() and char.islower():
            raise ValidationError("Only upper case letters allowed")


def zero_to_a_hundred(value):
    if type(value) is not int:
        try:
            int(value)
        except ValueError:
            raise ValidationError("Only integer numbers are allowed")
    if int(value) < 0 or int(value) > 100:
        raise ValidationError("Value between 0 and 100")


def one_to_five(value):
    if type(value) is not int:
        try:
            int(value)
        except ValueError:
            raise ValidationError("Only integer numbers are allowed")
    if int(value) < 1 or int(value) > 5:
        raise ValidationError("Value between 1 and 5")


def check_eleven_figures(number: str):
    if len(number) != 11 and len(number) != 5:
        error_mesage = "Value has to consist of exactly 5 or 11 characters"
        raise ValidationError(error_mesage)


def no_commas_allowed(comment: str):
    if "," in comment:
        raise ValidationError("Commas are not permitted")


def check_date(date: datetime):
    if datetime.today().date() < date:
        raise ValidationError("Input date is in the future")
