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

### Prepare files and adapt configs
First thing to do after cloning the repo:
```bash
bash init.sh
``` 
Now you can start the configuration.
Configure at least backend/gui/config/general.py according to the needs of your project.
Also check env/development.env for relevant environment variables.
If you need project resources on backend/gui/config/project_resources.py, adapt those.
For most use cases it will probably suffice to declare a *Sample Code Regex* in `backend/gui/utils/validators.py` and adapt the *Patient Identifier Validator*.
Otherwise check section "Customizing LiMeTrack for Your Project" for more detailed information, if you mean to use your own model or apply further adaptions.

## Run LiMeTrack
> Before running docker compose, make sure you have finished configuration.

### Local Development & Debugging

```bash
docker compose -f docker-compose-local.yml -f docker-compose-develop.yml up --remove-orphans
```

### Production
Create a env file env/production.env and configure the variables for your production environment.
--> Also adapt dash_app/config/config.toml
```bash
docker compose -f docker-compose.yml -f docker-compose-develop.yml up --remove-orphans
```

### Test
Run a test instance parallel to a already running deve or prod instance
```bash
docker compose -f docker-compose-develop.yml -f docker-compose-testing.yml -p saturn-ldw-2025 up --force-recreate -d --build
```

### Create Superuser
Afterwards, on first build, create a first user for login:
```
docker exec -it {django-docker-container-name} sh
```
In the container:
python manage.py createsuperuser

---

## Customizing LiMeTrack for Your Project 

To use LiMeTrack with your own data model, you’ll need to adjust several components before launching the application the first time.

### 1. Define Model Fields, Permissions, and Validators

### Model
LiMeTrack is built on Django's ORM.
We provide a slim "HistopathologicalSample" model intended to be used as a base model.
You can define your custom data fields or even re-define the model entirely in `backend/gui/model.py`.

At least make sure the variables SAMPLE_CODE_NAME & PATIENT_IDENTIFIER_NAME are set to the name of the 
Python variable of your sample code ande your patient identifier name defined in `backend/gui/model.py`.
If you add fields, always add a verbose_name.

### Validators
Validators are to be added/modified in `backend/gui/utils/validators.py`

### Sections
In our reference use case, a single model is split into multiple *sections* 
Configure these sections in `backend/gui/config/sections.py -> section_dict`. 
If you don't require sections, declare one section having all the fields.
Each fields except id and created should be in one section.

### Permissions
User's "functional" permissions can be defined for the ability to:
1. **Fill in** empty fields of specified sections
2. **Edit** pre-filled fields of specified sections
3. **Add** new records
4. **Delete** existing records

All permission logic is embedded within the model class itself.
Go to the admin dashboard https://sample_tracker.your_domain:PORT/admin to assign functional & section permissions.

### Example File
Adapt example_sample.py in backend/gui/config/

### 2. Modify the Model Form
The model is rendered as a single unified form in the frontend.
The module `backend/gui/utils/model_to_form.py` transforms the model structure into the appropriate form layout and logic.

We display the full form to all users but restrict interaction based on permissions:
- Fields not permitted for editing are disabled and grayed out.
- Fields defined in `backend/gui/config/sections.py` `hidden_sections` are only visible to users with the relevant permissions.

### 3. Adapt Samples Table Display
Adapt `backend/gui/config/sample_table_interface.py`
You can configure extra column filters for the Sample Table amd customize group filters.

### 4. env file
In env/ you can find development.env.
For production adapt these environment variables.

### 5. Additional Information
Refer to inline code documentation throughout the project for further details on specific configs.

### 6. Advanced Customization
For advanced customization (dashboard, custom sample code fields) check the sections below.

### --- Custom Sample Code Multi Field ---
In the current state of LiMeTrack's code base, it is discouraged to use the Multi Field.
For using a custom sample code fields where you have a form field consisting of multiple fields
and sample code validation refer to 
`backend/gui/templates/gui/custom_sample_info.html` and
`backend/gui/utils/custom_sample_code_fields.py`
And toggle `SAMPLE_CODE_CUSTOM_FIELD = True`

### --- Dashboard ----
We integrated Dash into our django framework utilizing django-plotly-dash https://pypi.org/project/django-plotly-dash/
In case you need more plots than the basic ones we provide here, toggle basic="False" in dash_app/config/config.toml and edit dash_app/ according to your needs.
Adapt config connection_string="postgresql+psycopg2://admin:admin@db:5432/samples"

---

# Detailed Information

## SECTIONS AND PERMISSION MANAGEMENT
In LiMeTrack the django model is split into 'sections' (e.g., Recruiter, Single Cell Lab ...) 
which users can access only if they have the respective permissions.
E.g "gui.recruiter_fields", in admin dashboard: "Recruiter fields permission"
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

Deletion is only possible for users having the gui.delete_histopathologicalsample permission.