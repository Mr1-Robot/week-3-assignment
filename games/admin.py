from django.contrib import admin

from .models import Game


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ("title", "genre", "platform", "release_date", "rating")
    list_filter = ("genre", "platform")
    search_fields = ("title", "genre", "platform")

# Register your models here.
