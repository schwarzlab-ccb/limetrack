[![Python 3.10](https://img.shields.io/badge/python-3.10-blue.svg)](https://www.python.org/downloads/release/python-310/) ![version](https://img.shields.io/badge/version-1.0.0-blue)

# LiMeTrack – Lightweight Biosample Management Platform

<p align="center">
  <img src="docs/images/LiMeTrack_logo_no_text.png" alt="Logo" width="120"/>
</p>

**LiMeTrack** is a lightweight, modular biosample management platform designed to streamline centralized research data handling and sample tracking within biomedical research projects. 

Key features include an intuitive, customizable interface for data entry and a real-time dashboard providing clear insight into sample and project status. LiMeTrack simplifies the generation and export of standardized sample sheets, enhancing the efficiency of downstream bioinformatics analyses and overall research workflows.
By integrating robust data management with dynamic monitoring tools, LiMeTrack supports research transparency, promotes reproducibility, and ensures data integrity.
Users can submit data through a web form or by uploading CSV/Excel files. Once accepted, submissions are presented in a searchable, filterable sample table.

**LiMeTrack** was originally developed for the multicenter [SATURN3 consortium](https://saturn3.org). To adapt the platform to other use cases, the code and data model must be customized accordingly. We are actively working on modularizing the data models to facilitate broader adaptability across research projects.

<p align="center">
  <img src="docs/images/LiMeTrack_GraphicalAbstract.png" alt="Overview" width="600" max-width="20"/>
</p>

## Please  cite:

Florian Heyl, Jonas Gassenschmidt, Lukas Heine, Frederik Voigt, Jens Kleesiek, Oliver Stegle, Jens T. Siveke, Melanie Boerries, Roland F. Schwarz, Laura Godfrey [medRxiv 2025](https://doi.org/10.1101/2025.09.01.25334868)

---

## Prerequisites

- [Docker](https://www.docker.com/get-started/)
- Working knowledge of Django and Python

---
## Getting Started

> ⚠️ **Important:** This repository is not intended for production use without thorough review and possibly adaptation to your specific project requirements. See section Customizing LiMeTrack for Your Project for more information.

### Prepare configs
```bash
cp backend/gui/_models.py backend/gui/models.py && cp backend/gui/_config backend/gui/config
```

### Local Development & Debugging

```bash
docker compose -f docker-compose-local.yml -f docker-compose-develop.yml up --remove-orphans
```

Afterwards, create a first user for login:

```
docker exec -it limetrack-saturn3sample-django-1 sh

# now, in the container:
python manage.py createsuperuser
```


---

## Customizing LiMeTrack for Your Project

To use LiMeTrack with your own data model, you’ll need to adjust several components before launching the application the first time.

### 1. Define Model Fields, Permissions, and Validators

# Model
LiMeTrack is built on Django's ORM.
We provide a slim "HistopathologicalSample" model intended to be used as a base model.
You can define your custom data fields or even re-define the model entirely in `backend/gui/model.py`.

At least make sure the variables SAMPLE_CODE_NAME & PATIENT_IDENTIFIER_NAME are set to the name of the 
Python variable of your sample code ande your patient identifier name defined in `backend/gui/model.py`.

# Validators
Custom validators are to be added/modified in `backend/gui/utils/validators.py`

# Sections
In our reference use case, a single model is split into multiple *sections* 
Configure these sections in `backend/gui/config/sections.py -> section_dict`. 
If you don't require sections, declare one section having all the fields.

# Permissions
User's "functional" permissions can be defined for the ability to:
1. **Fill in** empty fields of specified sections
2. **Edit** pre-filled fields of specified sections
3. **Add** new records
4. **Delete** existing records

All permission logic is embedded within the model class itself.
Go to the admin dashboard https://sample_tracker.your_domain:PORT/admin to assign functional & section permissions.

# Example File
Adapt example_sample.py in backend/gui/config/

### 2. Modify the Model Form

The model is rendered as a single unified form in the frontend.
The module `backend/gui/utils/model_to_form.py` transforms the model structure into the appropriate form layout and logic.

We display the full form to all users but restrict interaction based on permissions:
- Fields not permitted for editing are disabled and grayed out.
- Fields defined in `backend/gui/config/sections.py` `hidden_sections` are only visible to users with the relevant permissions.


In `backend/gui/views/download_views.py`, the `example_sample` list provides a mock sample demonstrating what a fully completed entry should look like.
You can find sample upload files in the `csv-files/` directory (CSV and XLSX formats).
These should be updated to reflect changes to your data model.

### 4. Adapt Column Filters in the Samples Table

Column filters are defined in `backend/gui/forms/forms.py`.
These filters allow users to toggle between relevant subsets of data for clarity.

Filtering logic is implemented in `backend/gui/views/samples_view.py`, which references predefined lists of fields that correspond to:
- Model sections
- Logical field groupings relevant to specific workflows

### 6. Additional Information

Refer to inline code documentation throughout the project for further details.

---
### Detailed Information

# -- SECTIONS AND PERMISSION MANAGEMENT ---
In LiMeTrack the django model is split into 'sections' (e.g., Recruiter, Single Cell Lab ...) 
which users can access only if they have the respective permissions.
For the forms in the front-end this means, that form fields
a user has no permissions to edit are greyed out and disabled.
In the back-end, data input is handled in a similar way.
Data is processed only for the sections a user has permissions to access.

2 fields are idependent of these sections and not editable:
id (generated automatically by django)
created (time stamp)

New samples can only be created by users with the permission
to create new records ("gui.add_histopathologicalsample" permission).
Other users utilize the sample code to refer to existing samples in order to edit
the sample's sections they're allowed to change.

Data fields that are already filled with data can only
be changed by users that have the
"gui.change_histopathologicalsample" permission.