from django.contrib import admin

from .models import Trainer, Address, Club, Athlete, Section, Competition, Discipline, Participant
from .validators import name_validator

admin.site.register(Address)
admin.site.register(Club)
admin.site.register(Trainer)
admin.site.register(Athlete)
admin.site.register(Section)
admin.site.register(Competition)
admin.site.register(Discipline)
admin.site.register(Participant)