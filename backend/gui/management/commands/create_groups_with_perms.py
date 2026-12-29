from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand
from backend.gui.config.sections import verbose_section_names
from django.contrib.auth.models import Group, Permission
# Code to add permission to group ???

# Now what - Say I want to add 'Can add project' permission to new_group?


class Command(BaseCommand):
    help = "Create groups defined in backend/gui/config/sections.py"

    def handle(self, *args, **options):
        for group_name, verbose_group_name in verbose_section_names.items():
            group, created = \
                  Group.objects.get_or_create(name=verbose_group_name)
            permission = Permission.objects.get(codename=f"{group_name}_fields")
            group.permissions.add(permission)

        self.stdout.write(self.style.SUCCESS("Default user groups ready."))
