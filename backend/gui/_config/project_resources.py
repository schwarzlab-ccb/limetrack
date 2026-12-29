from general import PROJECT_NAME

DEFAULT_INFOTEXT = (
       "This is the LiMeTrack homepage. This platform is used for data integration, as well "
       f"as tracking samples collected within the {PROJECT_NAME} project. Here you can find the "
       "Sample Tracking Tool, the dashboard and FAQs answering various questions "
       "around sample collection."
   )

# Project resources & meetings are collections of
# URLs provided on the home page
# Define them here
#
# The resources seen here are mock examples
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
           "id": "redcap",
           "title": "RedCap",
           "url": "https://zks-redcap.domain.de/",
           "image": "gui/img/redcap_logo_small.png",
           "infotext": "Platform to collect clinical metadata of patients and samples. Hosted by University Hospital Freiburg.",
       },
       {
           "id": "bioinfo",
           "title": "Bioinfo Analyses Docs",
           "url": "https://docs.google.com/",
           "icon": "bi-file-earmark-spreadsheet",
           "infotext": "Google Docs for documentation of ongoing data analyses.",
       },
   ]

MEETINGS = [
       {
           "meeting_link_display": "Meeting",
           "meeting_link": "https://us06web.zoom.us/",
           "date": "Every second Thursday of a month, 4-5 PM",
           "protocol": "Keyways",
           "protocol_link": "https://intranet.company.com/",
           "organizer_name": "Person Personson",
           "organizer_mail": "mailto:p.personson@site.com",
           "target_group": "A specific group of people",
       },
   ]