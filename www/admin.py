from django.contrib import admin

from www.models import *

admin.site.register(Teacher)


class GroupAdmin(admin.ModelAdmin):
    filter_horizontal = ('subjects',)


admin.site.register(Group, GroupAdmin)
admin.site.register(Grade)


class ParentAdmin(admin.ModelAdmin):
    filter_horizontal = ('children',)
    list_display = ('user', 'get_children_count')

    def get_children_count(self, obj):
        return obj.children.count()

    get_children_count.short_description = 'Количество детей'


admin.site.register(Parent, ParentAdmin)
admin.site.register(Schedule)

filter_horizontal = ('children',)
list_display = ('user', 'get_children_count')


def get_children_count(self, obj):
    return obj.children.count()


get_children_count.short_description = 'Количество детей'
