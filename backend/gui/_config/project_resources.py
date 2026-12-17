DEFAULT_INFOTEXT = (
       "This is the SATURN3 homepage. This platform is used for data integration, as well "
       "as tracking samples collected within the SATURN3 project. Here you can find the "
       "Sample Tracking Tool, the official dashboard and FAQs answering various questions "
       "around sample collection."
   )

# Project resources & meetings are collections of
# URLs provided on the home page
# Define them here
PROJECT_RESOURCES = [
       {
           "id": "saturn3",
           "title": "SATURN3 Project Homepage",
           "url": "https://saturn3.org/",
           "image": "gui/img/SATURN3_Logo_white_square.png",
           "image_width": "80%",
           "infotext": "Official SATURN3 website.",
       },
       {
           "id": "intranet",
           "title": "Concentris Intranet",
           "url": "https://intranet.concentris.de/",
           "image": "gui/img/keyways_logo_white.png",
           "image_width": "40%",
           "infotext": "Link to the official SATURN3 intranet. Hosted by Concentris. "
                        "Here you can find official project documents - such as SOPs.",
       },
       {
           "id": "odcf",
           "title": "DKTK ODCF",
           "url": "https://odcf.dkfz.de/",
           "image": "gui/img/odcf_white.png",
           "infotext": "ODCF (Omics IT and Data Management Core Facility) Homepage. Hosted by the DKFZ.",
       },
       {
           "id": "ghga",
           "title": "German Human Genome Archive",
           "url": "https://www.ghga.de/",
           "image": "gui/img/ghga_logo_white.png",
           "infotext": "Link to the German Human Genome Archive. Hosted and provided by the DKFZ.",
       },
       {
           "id": "redcap",
           "title": "Freiburg RedCap",
           "url": "https://zks-redcap.uniklinik-freiburg.de/",
           "image": "gui/img/redcap_logo_small.png",
           "infotext": "Platform to collect clinical metadata of patients and samples. Hosted by University Hospital Freiburg.",
       },
       {
           "id": "ecip",
           "title": "Essen Central Imaging Platform",
           "url": "https://ecip-django.saturn3.ikim.nrw/",
           "image": "gui/img/logo_ume_uke.png",
           "infotext": "Essen Central Imaging Platform. Central storage of HE slides and PET/MRI images if available.",
       },
       {
           "id": "bioinfo",
           "title": "Bioinfo Analyses Docs",
           "url": "https://docs.google.com/spreadsheets/d/18K7ieTwHjgPgdKz5Al1ZDFSAR4GcVJJ_9GwcsJfxIjg",
           "icon": "bi-file-earmark-spreadsheet",
           "infotext": "Google Docs for documentation of ongoing data analyses.",
       },
       {
           "id": "data-management",
           "title": "Data Management Docs",
           "url": "https://docs.google.com/document/d/1gZgJdXAoyJJO4qzAGiG6UjaLAXk5iyUU9DS-JTzCjw4/edit?tab=t.0#heading=h.c3ugf59g0kki",
           "icon": "bi-hdd-network",
           "infotext": "Google Docs for SATURN3 data management.",
       },
       {
           "id": "sample-tracking",
           "title": "Sample Tracking Tool",
           "url": "/sample_tracking/",
           "icon": "bi-geo-alt-fill",
           "infotext": "SATURN3 Sample Tracking Tool. Adapted from the Sample Tracking Excel-Table provided by the DKFZ.",
       },
   ]

MEETINGS = [
       {
           "meeting_link_display": "ASSWG",
           "meeting_link": "https://us06web.zoom.us/j/82040863592?pwd=Nmh0enRyd01YcC9oRzlTelVNL3d6QT09",
           "date": "Every second Thursday of a month, 4-5 PM",
           "protocol": "Keyways",
           "protocol_link": "https://intranet.concentris.de/",
           "organizer_name": "Ursula Weber",
           "organizer_mail": "mailto:u.weber@dkfz.de",
           "target_group": "ASSWG members as defined in the SATURN3 grant proposal",
       },
       {
           "meeting_link_display": "Bioinfo JF",
           "meeting_link": "https://us02web.zoom.us/j/87542018537?pwd=THBGQzIyUFhtWnNtVkVRUFFtaE5Ndz09",
           "date": "Every second Thursday, 4-5 PM; adaption are made when in conflict with ASSWG",
           "protocol": "Google Docs",
           "protocol_link": "https://docs.google.com/document/d/1hxO3JxKN9wb9NGuMQ3gpGs7-w9m1O1wzRPJjAXfQ6jQ/edit",
           "organizer_name": "Laura Godfrey",
           "organizer_mail": "mailto:laura.godfrey@uk-essen.de",
           "target_group": "Every SATURN3 member interested in discussing the overall bioinformatic pipelines and ideas",
       },
       {
           "meeting_link_display": "CRC Analysis JF",
           "meeting_link": "https://us02web.zoom.us/j/82725636962?pwd=SlFWV2psUVNPVjFyVFpqc3ZDbHdzQT09",
           "date": "Every Thursday, 5-6 PM",
           "protocol": "Unknown",
           "protocol_link": "",
           "organizer_name": "Florian Heyl",
           "organizer_mail": "mailto:florian.heyl@dkfz.de",
           "target_group": "Every SATURN3 member interested in work in progress data analysis of CRC samples",
       },
       {
           "meeting_link_display": "SP3 JF",
           "meeting_link": "",
           "date": "tbd",
           "protocol": "tbd",
           "protocol_link": "",
           "organizer_name": "Vivien Ullrich",
           "organizer_mail": "mailto:vivien.ullrich@uk-essen.de",
           "target_group": "Every SATURN3 SP3 member",
       },
   ]