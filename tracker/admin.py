from django.contrib import admin
from .models import Bug, Comment


@admin.register(Bug)
class BugAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'priority',
        'status',
        'reporter',
        'assigned_to',
        'created_at'
    )

    list_filter = (
        'priority',
        'status'
    )

    search_fields = (
        'title',
        'description'
    )


admin.site.register(Comment)